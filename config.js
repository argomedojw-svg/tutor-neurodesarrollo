// Conexión con Supabase para las cuentas de usuario.
// Pega aquí la "Project URL" y la clave "anon public" (Supabase → Project Settings → API).
// La clave anon es pública por diseño: la seguridad la dan las reglas de supabase/schema.sql.
// NUNCA pongas aquí la clave "service_role".
// Si se dejan vacías, el tutor funciona como antes: el progreso se guarda solo en el navegador.
window.TUTOR_CFG = {
  supabaseUrl: 'https://cmcikrzlsjjairwckdif.supabase.co',
  supabaseAnonKey: 'sb_publishable_oiHNCOPaC8qKOkfNvqH3BA_YoR-EyMy'
};
