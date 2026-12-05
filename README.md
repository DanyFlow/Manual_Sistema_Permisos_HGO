# Manual de uso — Sistema Digital de Permisos HGO (app Streamlit)

Manual interactivo del sistema de permisos del Hospital General de
Occidente (Zoquipan, Jalisco). Pestañas por tema, filtro por rol
(13 roles + "Todos los roles"), buscador y capturas reales del sistema
(diciembre 2026).

Proyecto aparte del Django: solo archivos locales. No toca el proyecto
`django-permisos-hgo` ni el manual web actual (Space), que queda como está.

## Archivos

- `app.py` — la app completa (una sola app Streamlit).
- `assets/` — 44 capturas reales del sistema (se omiten 3 duplicados
  byte a byte de la toma original: 07=06, 17=11, 18=01).
- `requirements.txt` — Streamlit con versión fijada.

## Probarlo en local

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/streamlit run app.py
```

Abre http://localhost:8501. Para probar el filtro por rol desde URL
(como lo hace el menú del sistema): http://localhost:8501/?rol=jefe
(claves: administrador, jefe, subjefe, subdirector_medico,
subdirector_administrativo, director_general, asistente_jefe,
sindicato, control_asistencia, encargado_control_asistencia,
jefe_rh, empleado, secretaria_departamento).

## Publicarlo en GitHub + Streamlit Community Cloud

1. Crear un repositorio en GitHub y subir esta carpeta (`app.py`,
   `requirements.txt`, `assets/`). Rama principal `main`.
2. Entrar a https://share.streamlit.io (Streamlit Community Cloud),
   "New app", elegir el repositorio, rama `main` y archivo `app.py`.
3. Deploy. La URL queda como `https://<nombre>.streamlit.app`.
4. En el Django, el administrador pega esa URL en
   **Administración → Configuración, clave `url_manual_usuario`**.
   El menú "Manual de usuario" abre el manual ya filtrado al rol
   (`?rol=<rol>`).

## Advertencias reales del plan gratis de Community Cloud

- **La app se duerme tras días sin visitas** y tarda unos segundos
  en despertar cuando alguien la abre. Es el comportamiento del plan
  gratuito, no un error.
- **Lo privado es limitado en el plan gratis**: los repositorios
  privados tienen límite de apps. Si el manual debe ser privado,
  revisar el límite vigente antes de publicar; si no, el repositorio
  es público (las capturas son de cuentas de prueba, sin datos reales
  de personal).
- El plan gratis tiene límites de recursos (1 GB de RAM aprox.).
  Esta app solo sirve texto e imágenes, va sobrada.

## Contenido

50 secciones en 8 pestañas: Acceso y registro, Solicitar permiso,
Suplencias, Aprobaciones, Captura, Administración, Consultas y
auditoría, Firma y datos. Textos verificados contra las notas de los
ítems 1–52 y `FASE4-NOTAS.md`. Tono: claro y profesional, sin
sobreexplicar; se asume personal del hospital competente.

## Pendiente (sin captura, a propósito)

- **Primer acceso**: solo texto, sin captura. Ninguna cuenta de
  prueba estaba en ese estado y capturarla exigiría alterar una cuenta.
- **Suplencia real por aceptar**: la captura del suplente (67890) está
  vacía — no tenía suplencias pendientes. No existe captura de una
  suplencia en paso 0 con los botones Aceptar/Rechazar; crearla
  exigiría crear un permiso.
