-- v27 (app 4.50): sang quý mới, FC "quý sau" đã duyệt trước khi quý bắt đầu tự chuyển về chờ duyệt
-- (user chốt 06/12/2026). Không ghi submit_log (không tính là nộp FC tuần), giữ người / giờ submit cũ.
create or replace function public.stamp_submission() returns trigger
  language plpgsql security definer set search_path = public as $$
begin
  if current_setting('app.requeue', true) = '1' then
    new.submitted_at := old.submitted_at; new.submitted_by := old.submitted_by;
    new.reviewed_by := null; new.reviewed_at := null;
    return new;
  end if;
  if new.status = 'submitted' then
    new.submitted_at := now(); new.submitted_by := my_email();
    new.reviewed_by := null; new.reviewed_at := null; new.review_note := null;
  else
    new.reviewed_by := my_email(); new.reviewed_at := now();
    if tg_op = 'UPDATE' then new.submitted_at := old.submitted_at; new.submitted_by := old.submitted_by; end if;
  end if;
  return new;
end $$;

create or replace function public.log_submission() returns trigger
  language plpgsql security definer set search_path = public as $$
begin
  if current_setting('app.requeue', true) = '1' then return null; end if;
  if tg_op = 'UPDATE' and new.status is not distinct from old.status and new.submitted_at is not distinct from old.submitted_at then return null; end if;
  insert into submit_log (period, rep_name, status, at, by_email)
  values (new.period, new.rep_name, new.status,
          case when new.status = 'submitted' then new.submitted_at else coalesce(new.reviewed_at, now()) end,
          case when new.status = 'submitted' then new.submitted_by else new.reviewed_by end);
  return null;
end $$;

create or replace function public.fc_requeue_approved(p_period text) returns int
  language plpgsql security definer set search_path = public as $$
declare n int;
begin
  if not is_admin() then raise exception 'Chỉ admin'; end if;
  perform set_config('app.requeue', '1', true);
  update submissions set status = 'submitted',
         review_note = 'Sang quý mới: FC quý sau đã duyệt trước đó chuyển về chờ duyệt lại'
   where period = p_period and status = 'approved';
  get diagnostics n = row_count;
  perform set_config('app.requeue', '', true);
  return n;
end $$;
revoke all on function public.fc_requeue_approved(text) from public, anon;
grant execute on function public.fc_requeue_approved(text) to authenticated;

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 27 $$;

notify pgrst, 'reload schema';
select public.app_db_version() as db_version;
