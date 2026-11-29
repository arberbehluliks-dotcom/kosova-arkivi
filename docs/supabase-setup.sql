-- Monitori i Planit: statistika anonime e pyetësorëve (vetëm numëratorë, pa të dhëna individuale)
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

create or replace function inc_prio(p jsonb) returns void language plpgsql security definer set search_path = public as $$
declare x jsonb;
begin
  if jsonb_typeof(p) <> 'array' or jsonb_array_length(p) > 12 then raise exception 'invalid'; end if;
  for x in select * from jsonb_array_elements(p) loop
    insert into pr_counts(fusha, w, n) values (left(x->>'f', 12), (x->>'w')::smallint, 1)
    on conflict (fusha, w) do update set n = pr_counts.n + 1;
  end loop;
end $$;

create or replace function inc_km(p jsonb) returns void language plpgsql security definer set search_path = public as $$
declare x jsonb;
begin
  if jsonb_typeof(p) <> 'array' or jsonb_array_length(p) > 30 then raise exception 'invalid'; end if;
  for x in select * from jsonb_array_elements(p) loop
    insert into km_counts(ceshtja, pergjigjja, n) values (left(x->>'c', 24), x->>'a', 1)
    on conflict (ceshtja, pergjigjja) do update set n = km_counts.n + 1;
  end loop;
end $$;

create or replace function get_prio() returns table(fusha text, w smallint, n bigint) language sql security definer set search_path = public as $$
  select fusha, w, n from pr_counts $$;
create or replace function get_km() returns table(ceshtja text, pergjigjja text, n bigint) language sql security definer set search_path = public as $$
  select ceshtja, pergjigjja, n from km_counts $$;

revoke all on function inc_prio(jsonb), inc_km(jsonb), get_prio(), get_km() from public;
grant execute on function inc_prio(jsonb), inc_km(jsonb), get_prio(), get_km() to anon;
