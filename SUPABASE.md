# Activar las cuentas de usuario (Supabase)

El código ya está listo. Solo falta crear la base de datos en Supabase y pegar dos datos en `config.js`.
Tiempo estimado: 10 minutos. Los nombres de los botones pueden variar un poco porque Supabase cambia su panel a menudo.

## 1. Crear la organización y el proyecto
1. En **Your organizations**, pulsa **New organization**. Nombre: `Tutor neurodesarrollo`. Tipo: *Personal*. Plan: **Free**. Crear.
2. Pulsa **New project**.
   - Nombre: `tutor-neurodesarrollo`.
   - **Database password:** pulsa *Generate a password* y guárdala en tu gestor de contraseñas. No la necesitas para el tutor y no me la envíes.
   - Región: la más cercana a tus usuarios. Desde Perú, **South America (São Paulo)**.
3. Espera 1 o 2 minutos mientras se crea.

## 2. Crear la tabla y las reglas de seguridad
1. Menú lateral → **SQL Editor** → **New query**.
2. Copia **todo** el contenido de `supabase/schema.sql` de este repositorio, pégalo y pulsa **Run**.
3. Debe decir *Success. No rows returned*.

Esto crea la tabla `progreso` (una fila por usuario) con seguridad por fila: cada persona solo puede leer y modificar su propio avance. También crea la función que permite a cada usuario borrar su cuenta.

## 3. Configurar el inicio de sesión
En **Authentication**:
1. **Sign In / Providers → Email**: debe estar activado.
2. **Confirm email:** recomiendo **desactivarlo mientras pruebas con tus testers**. El servicio de correo incluido en el plan gratuito permite muy pocos correos por hora, y los registros fallarían. Si lo dejas activado, cada persona debe abrir el enlace del correo antes de iniciar sesión.
3. **URL Configuration:**
   - **Site URL:** la dirección de tu sitio en Vercel (la de producción).
   - **Redirect URLs:** agrega esa misma dirección y también las vistas previas. Las de tu proyecto suelen tener la forma `https://tutor-neurodesarrollo-git-…-brunoargomedo.vercel.app`, así que puedes usar el comodín `https://tutor-neurodesarrollo-*-brunoargomedo.vercel.app/**`. Sin esto, los enlaces de «Olvidé mi contraseña» no vuelven a tu sitio.

## 4. Copiar los dos datos para el tutor
**Project Settings → API** (en algunas versiones, *Data API* y *API Keys*):
- **Project URL**: algo como `https://abcdefgh.supabase.co`
- **Clave pública:** se llama **anon public** o **publishable** (`sb_publishable_…`). Es pública por diseño.

Pégalos en `config.js` o envíamelos y lo hago yo.

> ⚠️ **Nunca** copies ni compartas la clave **service_role** o **secret** (`sb_secret_…`). Esa clave salta todas las reglas de seguridad.

## Opcional
- **Registro solo por invitación:** en *Sign In / Providers*, desactiva *Allow new users to sign up* e invita a cada persona desde *Authentication → Users → Invite user*.
- **Ver el avance de tus testers:** *Table Editor → progreso*. Como dueño del proyecto ves las filas de todos (en formato JSON). Úsalo con el consentimiento de tus testers.
- **Pausa por inactividad:** los proyectos gratuitos se pausan tras una semana sin uso. Se reactivan desde el panel con un clic.

## Cómo funciona en el tutor
- El botón de la esquina superior derecha abre **Tu cuenta**: crear cuenta, iniciar sesión, recuperar la contraseña, cerrar sesión y borrar la cuenta.
- Al iniciar sesión por primera vez, el avance que ya había en ese navegador se suma a la cuenta.
- Al cerrar sesión se borra la copia local, para que en un computador compartido la siguiente persona empiece limpia.
- Si `config.js` está vacío, el tutor funciona como antes: guarda solo en el navegador.
