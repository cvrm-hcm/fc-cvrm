-- DB 34 (app 4.90): box theo ngày trong sales_agg, để trừ quota thầu theo raw
alter table public.sales_agg add column if not exists days jsonb;
create or replace function public.app_db_version() returns integer language sql immutable set search_path to '' as $$ select 34 $$;
