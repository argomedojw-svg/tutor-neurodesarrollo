-- Tutor de neurodesarrollo: cuentas de usuario y progreso en la nube.
-- Pega todo este archivo en Supabase → SQL Editor → New query → Run. Se puede ejecutar más de una vez.

-- 1. Una fila por usuario con todo su avance (tarjetas, test, respuestas, exámenes, resaltados, posición).
create table if not exists public.progreso (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  st         jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now(),
  constraint progreso_tamano check (octet_length(st::text) < 2000000)
);

-- 2. Permisos de la API: solo usuarios con sesión iniciada; los visitantes anónimos no tocan la tabla.
--    (Explícito porque los proyectos nuevos pueden no dar acceso automático a las tablas nuevas.)
revoke all on table public.progreso from anon;
grant select, insert, update, delete on table public.progreso to authenticated;

-- 3. Seguridad por fila: cada persona solo puede ver y cambiar SU propio avance.
alter table public.progreso enable row level security;

drop policy if exists "leer mi progreso"       on public.progreso;
drop policy if exists "crear mi progreso"      on public.progreso;
drop policy if exists "actualizar mi progreso" on public.progreso;
drop policy if exists "borrar mi progreso"     on public.progreso;

create policy "leer mi progreso" on public.progreso
  for select to authenticated using ((select auth.uid()) = user_id);
create policy "crear mi progreso" on public.progreso
  for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "actualizar mi progreso" on public.progreso
  for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "borrar mi progreso" on public.progreso
  for delete to authenticated using ((select auth.uid()) = user_id);

-- 4. Derecho a borrar: cada usuario puede eliminar su cuenta (y, en cascada, su progreso) desde el tutor.
create or replace function public.borrar_mi_cuenta()
returns void
language sql
security definer
set search_path = ''
as $$
  delete from auth.users where id = (select auth.uid());
$$;
revoke execute on function public.borrar_mi_cuenta() from public, anon;
grant execute on function public.borrar_mi_cuenta() to authenticated;
