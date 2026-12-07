# Base de datos compartida

El proyecto Supabase ya está creado y conectado al sitio publicado. La base tiene PostgreSQL, autenticación, cuatro tablas con RLS, operaciones de pedidos protegidas y 15 productos iniciales. Para que el profesor explore los perfiles sin crear una cuenta, comparte [`demostracion.html`](../demostracion.html); esa página guarda los datos solo en su navegador y no modifica Supabase.

- Sitio: https://lukasjaque91.github.io/evaluacion-3-gestion-pedidos/
- Proyecto Supabase: https://supabase.com/dashboard/project/tgiggxvvjmrpdwiuwnwe
- Región: South America (São Paulo)

## Primer inicio de sesión

1. La **Site URL** y la **Redirect URL** de GitHub Pages ya están configuradas en Supabase. Si cambia el dominio del sitio, actualiza ambas en **Authentication → URL Configuration**.
2. En **Authentication → Providers → Email**, deja habilitado el proveedor Email. Si se mantiene la confirmación de correo, cada persona debe abrir el mensaje recibido antes de iniciar sesión.
3. En el sitio, escribe el correo y contraseña del local y pulsa **Crear cuenta de local**. La cuenta queda con perfil `user` y ve sus propios pedidos.
4. Crea y confirma la cuenta que usarán como administradora. Después, en **SQL Editor**, ejecuta el siguiente comando reemplazando el correo:

```sql
update public.profiles p
set role = 'admin'
from auth.users u
where p.id = u.id
  and u.email = 'correo-admin@ejemplo.cl';
```

5. Cierra sesión y vuelve a iniciar para cargar el perfil administrador. No compartas contraseñas; cada integrante debe usar su propia cuenta.

## Seguridad y datos

- La aplicación usa la URL del proyecto y una clave `sb_publishable_...` en `js/db-config.js`. Esa clave es pública y está limitada por las políticas RLS.
- Nunca publiques una clave `sb_secret_...`, `service_role` ni una contraseña en GitHub.
- Las cuentas nuevas no pueden asignarse el rol administrador a sí mismas. La promoción se hace desde SQL Editor.
- Cada local solo ve sus pedidos. Administración puede ver todos, procesar pedidos y gestionar productos.
- Al aprobar un pedido, la base vuelve a comprobar el stock y lo descuenta dentro de la operación.
- Los pedidos que estaban guardados únicamente en el navegador antes de activar Supabase no se migran automáticamente.

## Esquema

El esquema aplicado está en [`schema.sql`](schema.sql). La configuración del sitio se encuentra en [`../js/db-config.js`](../js/db-config.js).
