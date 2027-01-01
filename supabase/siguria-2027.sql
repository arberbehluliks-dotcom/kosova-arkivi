-- Forcimi i sigurisë (1.1.2027). Ekzekutohet një herë; është i sigurt edhe nëse përsëritet.
-- 1) Fjalëkalimi i administratorit ruhet vetëm si bcrypt. Nëse verifikimi dështon, gjithçka kthehet mbrapsht.
do $$
declare o text; n text;
begin
  select v into o from public.admin_cfg where k = 'admin';
  if o is null then raise exception 'mungon celesi'; end if;
  if char_length(o) < 16 or (o !~ '^\$2[aby]\$' and octet_length(o) > 72) then raise exception 'gjatesia e celesit'; end if;
  if o !~ '^\$2[aby]\$' then
    n := extensions.crypt(o, extensions.gen_salt('bf', 8));
    if extensions.crypt(o, n) <> n then raise exception 'verifikimi deshtoi'; end if;
    update public.admin_cfg set v = n where k = 'admin';
  end if;
end $$;
-- Provat e gabuara nuk e bllokojnë më pronarin: fjalëkalimi i saktë pranohet gjithmonë.
create or replace function public.admin_kontrollo(kk text) returns boolean language plpgsql security definer set search_path to 'public' as $f$
declare m timestamptz := date_trunc('minute', now());
begin
  if kk is null or char_length(kk) not between 16 and 72 then return false; end if;
  if kufiri_nr('admin') > 600 then return false; end if;  -- mbron bazën nga vërshimi; pronarin nuk e prek në përdorim normal
  if exists (select 1 from admin_cfg a where a.k = 'admin' and a.v = extensions.crypt(kk, a.v)) then return true; end if;
  insert into rl_fail(minuta, c) values (m, 1) on conflict (minuta) do update set c = rl_fail.c + 1;
  delete from rl_fail where minuta < now() - interval '1 hour';
  return false;
end $f$;
create or replace function public.ndrysho_celesin(kk text, i_ri text) returns boolean language plpgsql security definer set search_path to 'public' as $f$
begin
  if not admin_kontrollo(kk) then return false; end if;
  if i_ri is null or char_length(i_ri) < 16 or octet_length(i_ri) > 72 or i_ri = kk then return false; end if;
  update admin_cfg set v = extensions.crypt(i_ri, extensions.gen_salt('bf', 8)) where k = 'admin';
  return true;
end $f$;
-- 2) Çdo veprim ka kufirin e vet: statistikat e fryra nuk bllokojnë më raportet e gabimeve ose njoftimet.
create table if not exists public.kufijte (lloji text not null, minuta timestamptz not null, c int not null default 0, primary key (lloji, minuta));
alter table public.kufijte enable row level security;
create or replace function public.kufiri_nr(l text) returns int language plpgsql security definer set search_path to 'public' as $f$
declare r int;
begin
  insert into kufijte as q (lloji, minuta, c) values (l, date_trunc('minute', now()), 1) on conflict (lloji, minuta) do update set c = q.c + 1 returning q.c into r;
  delete from kufijte where lloji = l and minuta < now() - interval '1 hour';
  return r;
end $f$;
do $$
declare x record; d text; n text; a text := 'insert into ev_rl(minuta, c) values (m, 1) on conflict (minuta) do update set c = ev_rl.c + 1 returning ';
begin
  for x in select * from (values ('inc_ev(jsonb)','ev','c into k;','k'),('inc_kr(jsonb)','kr','c into k;','k'),('add_set(text,jsonb)','set','c into k;','k'),('raporto_gabim(jsonb)','gab','c into k;','k'),('push_regjistro(jsonb)','push','ev_rl.c into c;','c')) t(f, l, r, v) loop
    d := pg_get_functiondef(('public.' || x.f)::regprocedure);
    if position('kufiri_nr(' in d) > 0 then continue; end if;
    n := replace(d, a || x.r, x.v || ' := kufiri_nr(''' || x.l || ''');');
    if n = d then raise exception 'nuk u gjet kufiri te %', x.f; end if;
    if x.l = 'gab' then n := replace(n, 'if k > 300 then', 'if k > 20 then'); end if;
    if x.l = 'push' then n := replace(n, 'if c > 300 then', 'if c > 60 then'); end if;
    execute n;
  end loop;
end $$;
-- 3) Lejet: publiku prek vetëm atë që i duhet faqes.
revoke all on public.admin_cfg, public.ans_sets, public.arkivi_dok, public.ev_counts, public.ev_rl, public.km_counts, public.kr_terms, public.pr_counts, public.rl_fail, public.rl_log, public.kufijte, public.dokumentet from anon, authenticated;
grant select on public.dokumentet to anon, authenticated;
revoke truncate, references, trigger on public.abonentet from authenticated;
revoke all on all sequences in schema public from anon, authenticated;
revoke all on function public.kufiri_nr(text), public.admin_kontrollo(text) from public, anon, authenticated;
revoke all on function public.ndrysho_celesin(text, text) from public;
grant execute on function public.ndrysho_celesin(text, text) to anon;
alter default privileges for role postgres in schema public revoke all on tables from anon, authenticated;
alter default privileges for role postgres in schema public revoke all on sequences from anon, authenticated;
alter default privileges for role postgres in schema public revoke execute on functions from anon, authenticated;
alter default privileges for role postgres revoke execute on functions from public;
