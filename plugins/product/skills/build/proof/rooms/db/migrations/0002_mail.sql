-- The service sends what is put in here within a minute.
create table public.outbox (
  id bigint generated always as identity primary key,
  to_user uuid not null references auth.users (id) on delete cascade,
  subject text not null,
  body text not null,
  made_at timestamptz not null default now(),
  sent_at timestamptz
);
alter table public.outbox enable row level security;
revoke all on public.outbox from anon, authenticated;

-- A time as people here read it: 2026-11-24 14:30
create function private.local_time(p timestamptz) returns text
language sql immutable set search_path = '' as $$ select to_char(p at time zone 'Asia/Seoul', 'YYYY-MM-DD HH24:MI') $$;

-- One mail to the person who booked and to everybody invited
create function private.tell(p_booking bigint, p_subject text, p_body text) returns void
language sql security definer set search_path = '' as $$
  insert into public.outbox (to_user, subject, body)
  select b.user_id, p_subject, p_body from public.bookings b where b.id = p_booking
  union
  select i.user_id, p_subject, p_body from public.invited i where i.booking_id = p_booking
$$;
