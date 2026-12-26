-- What the office sees: also the cancelled ones, and who to call.
create function public.office_bookings(p_from timestamptz default now() - interval '30 days') returns setof jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not private.is_admin() then raise exception 'This page is for the office'; end if;
  return query
    select to_jsonb(b) || jsonb_build_object('room', r.name, 'who', m.name, 'phone', m.phone)
    from public.bookings b join public.rooms r on r.id = b.room_id join public.members m on m.user_id = b.user_id
    where b.starts_at > p_from order by b.starts_at desc;
end $$;
revoke execute on function public.office_bookings(timestamptz) from public, anon;
