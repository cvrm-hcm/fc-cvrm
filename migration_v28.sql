-- v28 (app 4.53, user chốt 06/12/2026): bỏ duyệt / trả lại FC. RFFM chỉ theo dõi nộp FC tuần đúng giờ (theo giờ submit).
-- 1) Trạng thái approved / returned cũ về submitted, KHÔNG ghi thêm lượt nộp vào submit_log (cờ app.requeue của v27), giữ giờ submit cũ.
-- 2) rep_approved / mapping_rep_approved luôn false: không còn khoá MR vì "đã duyệt" (khoá kỳ của admin vẫn giữ).
do $$ begin
  perform set_config('app.requeue', '1', true);
  update public.submissions set status = 'submitted', review_note = null where status in ('approved', 'returned');
  perform set_config('app.requeue', '', true);
end $$;

create or replace function public.rep_approved(p text) returns boolean
  language sql stable security definer set search_path = public as $$ select false $$;
create or replace function public.mapping_rep_approved(mid bigint, p text) returns boolean
  language sql stable security definer set search_path = public as $$ select false $$;

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 28 $$;

notify pgrst, 'reload schema';
select public.app_db_version() as db_version;
