# Activar la base de datos compartida

La página se publica como sitio estático en GitHub Pages. Supabase aporta PostgreSQL y autenticación; el navegador usa solo la clave **publicable** y las tablas quedan protegidas con RLS. No existe un proyecto Supabase conectado todavía.

## 1. Crear el proyecto

1. Crea un proyecto Supabase desde la cuenta del equipo y guarda sus credenciales en un lugar privado.
2. En **SQL Editor**, abre y ejecuta completo [`schema.sql`](schema.sql). Esto crea perfiles, catálogo, pedidos, líneas de pedido, políticas de acceso y operaciones transaccionales. También carga los 15 productos de demostración.
3. En **Authentication → URL Configuration**, agrega como URL permitida `https://lukasjaque91.github.io/evaluacion-3-gestion-pedidos/`.
4. En **Authentication → Providers**, habilita Email. Se recomienda mantener confirmación de correo para cuentas nuevas.

## 2. Crear los perfiles

Después de activar la conexión en el sitio, pulsa **Crear cuenta de local** con un correo y contraseña. El sistema crea el perfil con rol `user`. Repite el proceso para la cuenta administradora.

Promueve solo la cuenta administradora en **SQL Editor**, reemplazando el correo:

```sql
update public.profiles p
set role = 'admin'
from auth.users u
where p.id = u.id
  and u.email = 'correo-admin@ejemplo.cl';
```

Los usuarios normales solo pueden consultar sus pedidos. El rol administrador puede consultar todos, gestionar productos y procesar pedidos. La aprobación descuenta stock dentro de una transacción y vuelve a comprobar el inventario.

## 3. Conectar la página

En Supabase, copia la URL del proyecto y la clave `sb_publishable_...` (o la clave pública `anon` en proyectos antiguos). Completa estos dos campos en `js/db-config.js`:

```js
window.APP_DB_CONFIG = Object.freeze({
  url: 'https://TU-PROYECTO.supabase.co',
  publishableKey: 'sb_publishable_...'
});
```

La clave publicable puede estar en el código del navegador porque RLS controla cada operación. **Nunca copies una clave `sb_secret_...` ni `service_role` en el sitio o en GitHub.** Después de guardar la configuración, publica los archivos actualizados de la rama `main`.

## Mientras no se configure

Con los dos campos vacíos, la página usa el modo local de demostración existente; los pedidos no se comparten entre navegadores. Al configurar Supabase, se inicia sesión con correo y contraseña, no con las cuentas locales `admin` y `user`. Los pedidos guardados en `localStorage` no se migran automáticamente.
