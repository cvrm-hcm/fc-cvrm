-- Bản 31 (22/12/2026): địa bàn / ratio riêng từng quý
-- mapping.rq = {"2027Q1": 0.5}: ratio áp dụng từ quý đó trở đi. Không có khoá nào ≤ quý đang xem thì dùng cột ratio.
-- Dòng chỉ có từ quý sau: ratio = 0, rq = {"2027Q1": 1}. Dòng nghỉ từ quý sau: rq = {"2027Q1": 0}.
alter table public.mapping add column if not exists rq jsonb;
create or replace function public.eff_ratio(r numeric, rq jsonb, pk text) returns numeric language sql immutable parallel safe set search_path to '' as $$
  select coalesce((select (e.value #>> '{}')::numeric from jsonb_each(rq) e where e.key <= pk order by e.key desc limit 1), r, 0) $$;
do $do$ declare s text; i int; n int; r text[][];
begin
  -- Tra cứu: người phụ trách quý này, người mới từ quý sau (nx), người chỉ tới hết quý này (lv)
  s := pg_get_functiondef('public.find_account(text)'::regprocedure);
  r := array[
    ['declare t text :=', 'declare pk0 text := public.current_period(); pk1 text := public.next_period(); t text :='],
    ['''prop'', r.prop, ''direct'', r.direct,', '''prop'', r.prop, ''direct'', r.direct, ''nx'', r.nx, ''lv'', r.lv,'],
    ['bool_or(m.cust_code = h.cust_code) as direct,', 'bool_or(m.cust_code = h.cust_code) as direct, bool_and(public.eff_ratio(m.ratio, m.rq, pk0) = 0) as nx, bool_and(public.eff_ratio(m.ratio, m.rq, pk1) = 0) as lv,'],
    ['and (m.ratio > 0 or m.status = ''proposed'')', 'and (public.eff_ratio(m.ratio, m.rq, pk0) > 0 or public.eff_ratio(m.ratio, m.rq, pk1) > 0 or m.status = ''proposed'')']];
  for i in 1..array_length(r, 1) loop n := (length(s) - length(replace(s, r[i][1], ''))) / length(r[i][1]); if n <> 1 then raise exception 'find_account % n=%', i, n; end if; s := replace(s, r[i][1], r[i][2]); end loop;
  execute s;
  s := pg_get_functiondef('public.recent_orders(text)'::regprocedure);
  n := (length(s) - length(replace(s, '(mp.ratio > 0 or mp.status', ''))) / length('(mp.ratio > 0 or mp.status'); if n <> 1 then raise exception 'recent_orders n=%', n; end if;
  execute replace(s, '(mp.ratio > 0 or mp.status', '(public.eff_ratio(mp.ratio, mp.rq, public.current_period()) > 0 or public.eff_ratio(mp.ratio, mp.rq, public.next_period()) > 0 or mp.status');
end $do$;
create or replace function public.app_db_version() returns integer language sql immutable set search_path to '' as $$ select 31 $$;
