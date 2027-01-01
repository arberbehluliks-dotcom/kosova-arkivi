-- KUJDES: ky skedar është historik (skema e parë). Pas tij ekzekutohet supabase/siguria-2027.sql, që e kodon fjalëkalimin.
-- Pasqyra e Kosovës: statistika anonime e pyetësorëve (vetëm numëratorë, pa të dhëna individuale)
-- Ekzekutoje te Supabase > SQL Editor. Pastaj kopjo "Project URL" dhe "anon public key" te site/index.html (MPCLOUD).
create table if not exists pr_counts (
  fusha text not null check (char_length(fusha) <= 12),
  w smallint not null check (w in (0,1,2)),   -- 0 = pa rëndësi, 1 = pak e rëndësishme, 2 = shumë e rëndësishme
  n bigint not null default 0,
  primary key (fusha, w)
);
create table if not exists km_counts (
  ceshtja text not null check (char_length(ceshtja) <= 24),
  pergjigjja text not null check (pergjigjja in ('Pajtohem','Neutral','Nuk pajtohem')),
  n bigint not null default 0,
  primary key (ceshtja, pergjigjja)
);
alter table pr_counts enable row level security;   -- pa politika: askush nuk i lexon/shkruan drejtpërdrejt
alter table km_counts enable row level security;

-- Çelësat e lejuar plotësohen paraprakisht; funksionet VETËM rrisin rreshta ekzistues (askush nuk shton çelësa të rremë).
insert into pr_counts(fusha,w,n) select f,w,0 from unnest(array['mapl','mashti','mbpzhr','md','me','mfpt','mkrs','mmphi','mpb','msh']) f, unnest(array[0,1,2]::smallint[]) w on conflict do nothing;
insert into km_counts(ceshtja,pergjigjja,n) select c,a,0 from unnest(array['pagat','pensione','tatim','tvsh-en','gaz','kosovaa','shendet','femije','serbi','asoc','mbrojtje','bujqesi','diaspora','bursa','klasa','vetting','banesa','rinia']) c, unnest(array['Pajtohem','Neutral','Nuk pajtohem']) a on conflict do nothing;

create or replace function inc_prio(p jsonb) returns void language plpgsql security definer set search_path = public as $$
declare x jsonb;
begin
  if jsonb_typeof(p) <> 'array' or jsonb_array_length(p) > 12 then raise exception 'invalid'; end if;
  for x in select * from jsonb_array_elements(p) loop
    update pr_counts set n = n + 1 where fusha = left(x->>'f', 12) and w = (x->>'w')::smallint;
  end loop;
end $$;

create or replace function inc_km(p jsonb) returns void language plpgsql security definer set search_path = public as $$
declare x jsonb;
begin
  if jsonb_typeof(p) <> 'array' or jsonb_array_length(p) > 30 then raise exception 'invalid'; end if;
  for x in select * from jsonb_array_elements(p) loop
    update km_counts set n = n + 1 where ceshtja = left(x->>'c', 24) and pergjigjja = x->>'a';
  end loop;
end $$;

-- Leximi i numëratorëve është vetëm për administratorin (çelës i fshehtë).
create table if not exists admin_cfg (k text primary key, v text not null);
alter table admin_cfg enable row level security;
-- NDRYSHO "ZGJIDH-NJE-FJALEKALIM-TE-GJATE" para ekzekutimit, dhe mbaje fshehtë:
insert into admin_cfg(k, v) values ('admin', 'ZGJIDH-NJE-FJALEKALIM-TE-GJATE') on conflict (k) do nothing;

create or replace function get_prio(kk text) returns table(fusha text, w smallint, n bigint) language plpgsql security definer set search_path = public as $$
begin
  if not admin_kontrollo(kk) then return; end if;
  return query select c.fusha, c.w, c.n from pr_counts c;
end $$;
create or replace function get_km(kk text) returns table(ceshtja text, pergjigjja text, n bigint) language plpgsql security definer set search_path = public as $$
begin
  if not admin_kontrollo(kk) then return; end if;
  return query select c.ceshtja, c.pergjigjja, c.n from km_counts c;
end $$;

revoke all on function inc_prio(jsonb), inc_km(jsonb), get_prio(text), get_km(text) from public;
grant execute on function inc_prio(jsonb), inc_km(jsonb), get_prio(text), get_km(text) to anon;

-- MBROJTJA (shtuar 01.12.2026): kufizim kërkesash dhe provash të gabuara. Shih migrimet kufizim_kerkesash, kufizim_provash_admin, admin_provat_kthe_bosh.
-- rl_kontrollo(): maksimumi 120 numërime në minutë për të gjithë faqen. admin_kontrollo(kk): pas 10 provash të gabuara në minutë, get_prio/get_km kthejnë bosh.

-- MATJA E NDËRVEPRIMIT (shtuar 02.12.2026, migrimi matja_ndervepimit): vetëm për administratorin.
-- ev_counts(dita, ngjarja, n): numëratorë ditorë sipas emrit të ngjarjes; pa IP, pa cookies, pa identifikues vizitori, pa tekst kërkimi.
-- inc_ev(p jsonb): pranon deri 40 emra ngjarjesh që përputhen me listën e lejuar (vizita, vizita-app, instalim, kerkim, burim,
--   kopjo-lidhjen, shkarko, mode:*, sektor:*, komuna:*); kufi 300 thirrje/minutë dhe 300 emra të ndryshëm në ditë.
-- get_ev(kk, ditet): lexim vetëm me çelësin e administratorit (përmes admin_kontrollo). Pasqyra: site/admin.html.
-- Vizitat e administratorit përjashtohen me butonin "Mos i numëro vizitat e mia" (localStorage mp-pa-matje = 1).

-- FJALËT E KËRKIMIT (shtuar 02.12.2026, migrimi fjalet_e_kerkimit): kr_terms(dita, termi, zero, n).
-- inc_kr(p): deri 10 fjalë; refuzon numrat me 5+ shifra dhe çdo karakter jashtë shkronjave/numrave/hapësirës/vizës (pra edhe emailat).
-- zero = kërkimi nuk dha rezultat. Fshihen vetë pas 180 ditësh. get_kr(kk, ditet): vetëm me çelësin e administratorit.

-- PAKETAT E PLOTA ME PËLQIM (shtuar 02.12.2026, migrimi paketat_anonime_me_pelqim): ans_sets(id, muaji, lloji, p).
-- Dërgohen VETËM kur qytetari shtyp "Ndihmo platformën" në fund të pyetësorit. Pa IP, pa identifikues, pa orë: vetëm muaji.
-- add_set(t, p): pranon vetëm çelësat/përgjigjet ekzistuese të pr_counts/km_counts; fshin paketat më të vjetra se 12 muaj.
-- get_sets(kk): vetëm me çelësin e administratorit; site/admin.html i shkarkon si CSV.

-- Llogaritë me email (2026-12): abonentët për raportin e detajuar. RLS: secili sheh vetëm rreshtin e vet.
create table if not exists public.abonentet (
  uid uuid primary key references auth.users(id) on delete cascade,
  email text not null default (auth.jwt() ->> 'email'),
  komuna text check (komuna is null or length(komuna) <= 40),
  temat text[] not null default '{}' check (cardinality(temat) <= 12),
  tremujor boolean not null default true,
  njoftime boolean not null default false,
  kerkesa text check (kerkesa is null or length(kerkesa) <= 500),
  krijuar timestamptz not null default now(),
  perditesuar timestamptz not null default now()
);
alter table public.abonentet enable row level security;
create policy abonentet_lexo on public.abonentet for select to authenticated using ((select auth.uid()) = uid);
create policy abonentet_shto on public.abonentet for insert to authenticated with check ((select auth.uid()) = uid);
create policy abonentet_ndrysho on public.abonentet for update to authenticated using ((select auth.uid()) = uid) with check ((select auth.uid()) = uid);
create policy abonentet_fshi on public.abonentet for delete to authenticated using ((select auth.uid()) = uid);
revoke all on public.abonentet from anon;
create or replace function public.fshi_llogarine() returns void language sql security definer set search_path = '' as $$
  delete from auth.users where id = (select auth.uid());
$$;
revoke all on function public.fshi_llogarine() from public, anon;
grant execute on function public.fshi_llogarine() to authenticated;
create or replace function public.abonentet_email() returns trigger language plpgsql set search_path = '' as $$
begin new.email := auth.jwt() ->> 'email'; new.uid := (select auth.uid()); new.perditesuar := now(); return new; end $$;
create trigger abonentet_email_trg before insert or update on public.abonentet for each row execute function public.abonentet_email();
revoke all on function public.abonentet_email() from public, anon, authenticated;
