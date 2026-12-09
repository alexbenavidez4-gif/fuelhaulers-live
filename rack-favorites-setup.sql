-- fuelhaulers.live: "My racks" favorites, saved per driver.
-- Private: each driver can only see, add, or remove their own favorites.
create table if not exists public.rack_favs (
  user_id uuid not null default auth.uid() references public.profiles(id) on delete cascade,
  terminal_id text not null,
  created_at timestamptz not null default now(),
  primary key (user_id, terminal_id)
);
alter table public.rack_favs enable row level security;
create policy "see own favorite racks" on public.rack_favs for select to authenticated using (user_id = auth.uid());
create policy "add own favorite racks" on public.rack_favs for insert to authenticated with check (user_id = auth.uid());
create policy "change own favorite racks" on public.rack_favs for update to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());
create policy "remove own favorite racks" on public.rack_favs for delete to authenticated using (user_id = auth.uid());
