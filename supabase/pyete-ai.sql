-- «Pyete Kosovën» me AI mbi dokumentet: indeksi i pasazheve + kufiri ditor. Ekzekutohet një herë nga pronari (Supabase → SQL).
-- Asgjë personale nuk ruhet: pyetjet e qytetarëve NUK regjistrohen; ruhet vetëm numëruesi ditor.
create table if not exists public.pasazhet (
  id text primary key,
  dok_url text not null,
  titulli text not null,
  grupi text not null default '',
  faqja int not null,
  teksti text not null,
  norm text not null,
  tsv tsvector generated always as (to_tsvector('simple', norm)) stored
);
create index if not exists pasazhet_tsv on public.pasazhet using gin (tsv);
alter table public.pasazhet enable row level security;   -- pa politika: vetëm funksioni i serverit (service role) e lexon

create table if not exists public.ai_perdorimi (dita date primary key, numri int not null default 0);
alter table public.ai_perdorimi enable row level security;

-- Kërkim: fjalët vijnë të normalizuara (pa ë/ç) nga funksioni; filtrohen sërish këtu.
create or replace function public.kerko_pasazhe(fjalet text[], n int default 6)
returns table (id text, dok_url text, titulli text, faqja int, teksti text, rendi real)
language sql stable security definer set search_path = public as $$
  with q as (
    select to_tsquery('simple', string_agg(w, ' | ')) as tq
    from (select distinct regexp_replace(lower(x), '[^a-z0-9]', '', 'g') as w from unnest(fjalet) x limit 10) s
    where length(w) >= 3
  )
  select p.id, p.dok_url, p.titulli, p.faqja, p.teksti, ts_rank_cd(p.tsv, q.tq) as rendi
  from public.pasazhet p, q
  where q.tq is not null and p.tsv @@ q.tq
  order by rendi desc
  limit least(coalesce(n, 6), 10);
$$;

-- Kufiri ditor i thirrjeve AI (mbron koston): rrit numëruesin nëse nuk e ka kaluar kufirin.
create or replace function public.rrit_perdorimin(kufi int)
returns boolean language plpgsql security definer set search_path = public as $$
declare k int;
begin
  insert into public.ai_perdorimi(dita, numri) values (current_date, 0) on conflict (dita) do nothing;
  update public.ai_perdorimi set numri = numri + 1 where dita = current_date and numri < kufi returning numri into k;
  return k is not null;
end $$;

revoke all on function public.kerko_pasazhe(text[], int) from public, anon, authenticated;
revoke all on function public.rrit_perdorimin(int) from public, anon, authenticated;
grant execute on function public.kerko_pasazhe(text[], int) to service_role;
grant execute on function public.rrit_perdorimin(int) to service_role;
