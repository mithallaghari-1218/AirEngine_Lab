-- AirEngine Lab persistent visitor analytics.
-- Run this whole script once in the Supabase SQL Editor (it is safe to re-run).
-- Protection included: UUID-format check and a 2-second per-session throttle.
-- Note: these do NOT stop a determined abuser from inventing many session IDs;
-- treat the counters as approximate.

create table if not exists public.airengine_analytics (
    id bigint generated always as identity primary key,
    visitor_session text not null,
    page_loads bigint not null default 0,
    first_seen timestamptz not null default now(),
    last_seen timestamptz not null default now(),
    constraint airengine_analytics_visitor_session_key unique (visitor_session)
);

alter table public.airengine_analytics enable row level security;

-- Browser clients cannot read or modify the table directly.
revoke all on table public.airengine_analytics from anon, authenticated;

-- The parameter is named p_session so it can never clash with the column name.
drop function if exists public.record_airengine_visit(text);

create or replace function public.record_airengine_visit(p_session text)
returns void
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
    if p_session is null
       or p_session !~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$' then
        raise exception 'Invalid visitor session identifier';
    end if;

    insert into public.airengine_analytics as a (visitor_session, page_loads)
    values (p_session, 1)
    on conflict (visitor_session)
    do update set
        page_loads = a.page_loads + 1,
        last_seen = now()
    where a.last_seen < now() - interval '2 seconds';
end;
$$;

create or replace function public.get_airengine_analytics()
returns table(total_page_loads bigint, unique_sessions bigint)
language sql
security definer
set search_path = public, pg_temp
as $$
    select coalesce(sum(page_loads), 0)::bigint,
           count(*)::bigint
    from public.airengine_analytics;
$$;

revoke all on function public.record_airengine_visit(text) from public;
revoke all on function public.get_airengine_analytics() from public;

grant execute on function public.record_airengine_visit(text) to anon, authenticated;
grant execute on function public.get_airengine_analytics() to anon, authenticated;
