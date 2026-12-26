create schema if not exists private;

create table public.members (
  user_id uuid primary key references auth.users (id) on delete cascade,
  name text not null,
  phone text,
  is_admin boolean not null default false
);
alter table public.members enable row level security;
revoke all on public.members from anon, authenticated;

create table public.rooms (
  id int primary key,
  name text not null,
  state text not null default 'open' check (state in ('open', 'closed')),
  opens_at time not null default '08:00',
  closes_at time not null default '20:00'
);
alter table public.rooms enable row level security;
revoke all on public.rooms from anon, authenticated;

create table public.bookings (
  id bigint generated always as identity primary key,
  number text not null unique,
  room_id int not null references public.rooms (id),
  user_id uuid not null references public.members (user_id) on delete cascade,
  title text not null check (length(title) between 1 and 80),
  starts_at timestamptz not null,
  ends_at timestamptz not null,
  created_at timestamptz not null default now(),
  cancelled_at timestamptz,
  check (ends_at > starts_at)
);
create index bookings_by_room on public.bookings (room_id, starts_at);
alter table public.bookings enable row level security;
revoke all on public.bookings from anon, authenticated;

create table public.invited (
  booking_id bigint not null references public.bookings (id) on delete cascade,
  user_id uuid not null references public.members (user_id) on delete cascade,
  primary key (booking_id, user_id)
);
alter table public.invited enable row level security;
revoke all on public.invited from anon, authenticated;
