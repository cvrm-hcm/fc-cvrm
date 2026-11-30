-- Bản 25 (app 4.45): đồng bộ FC tức thì — đẩy thay đổi fc_entries qua Supabase Realtime.
-- Realtime vẫn theo quyền đọc (RLS): MR chỉ nhận dòng của mình + dòng địa bàn chung; RFFM / admin nhận cả team.
do $$ begin
  if not exists (select 1 from pg_publication_tables where pubname = 'supabase_realtime' and schemaname = 'public' and tablename = 'fc_entries') then
    alter publication supabase_realtime add table public.fc_entries;
  end if;
end $$;

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 25 $$;

notify pgrst, 'reload schema';
select public.app_db_version() as db_version;
