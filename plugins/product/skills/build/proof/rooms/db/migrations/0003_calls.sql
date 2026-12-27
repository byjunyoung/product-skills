create function private.is_admin() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((select m.is_admin from public.members m where m.user_id = auth.uid()), false)
$$;

-- The coming bookings, for the page and for the screens beside the doors. Without signing in.
create function public.list_bookings(p_from timestamptz default now(), p_to timestamptz default null) returns setof jsonb
language sql stable security definer set search_path = '' as $$
  select to_jsonb(b) - 'user_id' || jsonb_build_object('room', r.name, 'who', m.name, 'mine', b.user_id = auth.uid())
  from public.bookings b
  join public.rooms r on r.id = b.room_id
  join public.members m on m.user_id = b.user_id
  where b.cancelled_at is null and b.ends_at > p_from and (p_to is null or b.starts_at < p_to)
  order by b.starts_at, b.id
$$;

create function public.list_rooms() returns setof jsonb
language sql stable security definer set search_path = '' as $$
  select to_jsonb(r) from public.rooms r order by r.id
$$;

create function public.book(p_room int, p_starts timestamptz, p_ends timestamptz, p_title text, p_invited uuid[] default '{}') returns jsonb
language plpgsql security definer set search_path = '' as $$
declare r public.rooms; b public.bookings;
begin
  if not exists (select 1 from public.members where user_id = auth.uid()) then raise exception 'Please sign in first'; end if;
  select * into r from public.rooms where id = p_room;
  if r.id is null then raise exception 'There is no such room'; end if;
  if r.state <> 'open' then raise exception '% is closed at the moment', r.name; end if;
  if p_starts < now() then raise exception 'That time is already over'; end if;
  if p_ends <= p_starts then raise exception 'The end has to be after the start'; end if;
  if (p_starts at time zone 'Asia/Seoul')::date <> (p_ends at time zone 'Asia/Seoul')::date
     or (p_starts at time zone 'Asia/Seoul')::time < r.opens_at or (p_ends at time zone 'Asia/Seoul')::time > r.closes_at then
    raise exception '% is open from % to %', r.name, to_char(r.opens_at, 'HH24:MI'), to_char(r.closes_at, 'HH24:MI');
  end if;
  if exists (select 1 from public.bookings x where x.room_id = p_room and x.cancelled_at is null and x.starts_at < p_ends and x.ends_at > p_starts) then
    raise exception 'Somebody has booked that time already';
  end if;
  insert into public.bookings (number, room_id, user_id, title, starts_at, ends_at)
  values ('B-' || (select coalesce(max(substr(number, 3)::int), 1000) + 1 from public.bookings), p_room, auth.uid(), p_title, p_starts, p_ends)
  returning * into b;
  insert into public.invited (booking_id, user_id) select b.id, u from unnest(p_invited) u on conflict do nothing;
  perform private.tell(b.id, 'Booked: ' || b.title || ' (' || b.number || ')', r.name || ', ' || private.local_time(b.starts_at) || ' to ' || private.local_time(b.ends_at));
  return jsonb_build_object('id', b.id, 'number', b.number);
end $$;

create function public.cancel_booking(p_id bigint) returns void
language plpgsql security definer set search_path = '' as $$
declare b public.bookings;
begin
  select * into b from public.bookings where id = p_id;
  if b.id is null or not (b.user_id = auth.uid() or private.is_admin()) then raise exception 'You can only cancel your own bookings'; end if;
  if b.cancelled_at is not null then return; end if;
  update public.bookings set cancelled_at = now() where id = p_id;
  perform private.tell(b.id, 'Cancelled: ' || b.title || ' (' || b.number || ')', private.local_time(b.starts_at));
end $$;

revoke execute on function public.book(int, timestamptz, timestamptz, text, uuid[]), public.cancel_booking(bigint) from public, anon;
