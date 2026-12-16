# MotoRace POS México

Piloto local con Odoo Community 19.0 (94c53016956eb69154f922a9b87e63ae83be687d) y [OCA México](https://github.com/OCA/l10n-mexico/tree/5899656415819f2bd8dbea65f287211dade0f874). El módulo motorace_mx añade accesos a facturación en el menú de Punto de venta. Los módulos CFDI de OCA son beta.

## Uso en el equipo preparado

Con Docker Desktop activo, desde la raíz ejecuta `docker compose -f mx/compose.yaml up -d`. Abre [Odoo](http://127.0.0.1:8079/odoo). Las cuentas y contraseñas de prueba están en `.pilot/accesos.txt`. Usa supervisión para la configuración fiscal. Para detener el servicio ejecuta `docker compose -f mx/compose.yaml stop`.

1. Abre MotoRace MX en Punto de venta. Añade un filtro de aire y un servicio de taller. Los importes de prueba son 100 y 200 MXN antes de impuestos. Se esperan 348 MXN con IVA.
2. Selecciona un cliente ficticio, solicita factura y registra el pago simulado. Revisa la factura en Punto de venta → Facturación México → Facturas de clientes. La pestaña CFDI permite revisar los datos fiscales. El timbrado automático está desactivado.
3. En Configuración del PAC, completa el perfil Facturama en sandbox con las credenciales de pruebas. En Emisores y certificados, configura el emisor, RFC, régimen, domicilio y CSD de pruebas según el proveedor. Revisa las series, los datos del receptor, uso, forma y método de pago antes de generar el CFDI.
4. Para la global, selecciona facturas elegibles en la lista de facturas y abre la acción de CFDI al público en general. El asistente trabaja sobre facturas contables. Queda por validar la consolidación de tickets sin factura, el timbrado, XML/PDF, notas de crédito y cancelaciones con el PAC.

## Entorno

La base PostgreSQL motorace-pos-mx utiliza un usuario dedicado y conexión de sesión TLS. Los archivos adjuntos residen en el volumen Docker motorace-mx-data. Conserva ambos al respaldar. El programador de tareas está desactivado durante las pruebas. Esta instalación funciona de manera independiente de MotoRace Web.

Para reconstruir la imagen, desde la raíz en PowerShell con OCA en el directorio hermano motorace-pos-mx-oca y en el commit indicado, ejecuta en un directorio de trabajo limpio:

```powershell
New-Item -ItemType Directory -Force .pilot/build
git archive -o .pilot/build/core.tar HEAD odoo addons odoo-bin
git -C ../motorace-pos-mx-oca archive -o ../motorace-pos-mx/.pilot/build/oca.tar HEAD l10n_mx_catalogs l10n_mx_cfdi l10n_mx_cfdi_account
docker build -t motorace-odoo:19 -f mx/Dockerfile .pilot/build
```

Compose presupone la base inicializada, el volumen externo existente, el certificado raíz en `.pilot/supabase-ca.crt` y `.pilot/odoo.conf` con la conexión, dbfilter y las rutas de addons /opt/src/addons,/opt/oca,/mx/addons. Los scripts country.py y seed.py son para una instalación nueva en odoo shell con /pilot/local.json privado (admin y cashier). El primero se ejecuta tras instalar base con es_MX y el segundo después de instalar motorace_mx sin datos de demostración.
