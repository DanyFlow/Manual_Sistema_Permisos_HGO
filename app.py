# Manual de uso — Sistema Digital de Permisos HGO
# Hospital General de Occidente (Zoquipan, Jalisco)
# App Streamlit: manual interactivo con filtro por rol, pestañas por tema y buscador.
# Contenido verificado contra el sistema (capturas reales, dic 2026) y las notas
# de los ítems 1-52. No inventar funciones ni textos normativos: lo que no está
# verificado, no se pone.

import streamlit as st

st.set_page_config(
    page_title="Manual de uso — Permisos HGO",
    page_icon="🏥",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Estilo: salud pública, verde institucional + azul. Usa las variables del tema
# de Streamlit para verse bien también en modo oscuro.
# ---------------------------------------------------------------------------
CSS = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&display=swap');

  :root {
    --verde: #1b6b4a;
    --verde-oscuro: #14532d;
    --azul: #1e5a8a;
    --borde: rgba(128, 128, 128, 0.28);
    --suave: rgba(27, 107, 74, 0.09);
  }

  .stApp, .stMarkdown, p, li, h1, h2, h3, h4, label, summary,
  button, input, textarea, [data-baseweb="tab"] {
    font-family: 'Atkinson Hyperlegible', 'Source Sans Pro', system-ui, sans-serif;
  }
  /* Los íconos de Streamlit son una fuente especial: no tocarla. */
  [data-testid="stIconMaterial"], .material-icons, .material-symbols-rounded,
  span[class*="material"] {
    font-family: 'Material Symbols Rounded', 'Material Icons' !important;
  }
  .block-container { max-width: 1100px; padding-top: 2rem; padding-bottom: 3rem; }

  /* Encabezado */
  .hero {
    background: linear-gradient(120deg, #14532d 0%, #1b6b4a 55%, #1e5a8a 100%);
    color: #ffffff; border-radius: 16px; padding: 28px 32px; margin-bottom: 18px;
  }
  .hero .hero-lugar { font-size: 0.95rem; opacity: 0.85; margin: 0 0 6px 0; }
  .hero h1 { color: #ffffff !important; font-size: 2rem; line-height: 1.2; margin: 0 0 10px 0; padding: 0; }
  .hero p { margin: 0 0 16px 0; max-width: 62ch; line-height: 1.55; opacity: 0.95; }
  .hero .datos { display: flex; flex-wrap: wrap; gap: 10px; }
  .hero .dato {
    background: rgba(255, 255, 255, 0.16); border: 1px solid rgba(255, 255, 255, 0.28);
    border-radius: 999px; padding: 4px 14px; font-size: 0.9rem;
  }
  .hero .dato b { font-size: 1.05rem; margin-right: 4px; }

  /* Pestañas */
  .stTabs [data-baseweb="tab-list"] { gap: 6px; flex-wrap: wrap; border-bottom: 2px solid var(--borde); }
  .stTabs [data-baseweb="tab"] {
    background-color: var(--suave); border-radius: 10px 10px 0 0;
    padding: 8px 16px; height: auto;
  }
  .stTabs [data-baseweb="tab"] p { font-weight: 700; }
  .stTabs [aria-selected="true"] { background-color: var(--verde); }
  .stTabs [aria-selected="true"] p { color: #ffffff; }
  .stTabs [data-baseweb="tab-highlight"] { background-color: var(--verde-oscuro); }

  /* Secciones (expanders) como fichas */
  [data-testid="stExpander"] {
    border: 1px solid var(--borde); border-left: 5px solid var(--verde);
    border-radius: 10px; margin-bottom: 10px; overflow: hidden;
  }
  [data-testid="stExpander"] summary { padding: 12px 16px; }
  [data-testid="stExpander"] summary p { font-weight: 700; font-size: 1.05rem; }
  [data-testid="stExpander"] summary:hover { background: var(--suave); }
  [data-testid="stExpander"] [data-testid="stExpanderDetails"] { padding: 4px 18px 16px 18px; }
  [data-testid="stExpander"] li { line-height: 1.6; margin-bottom: 6px; }

  /* Etiquetas de rol */
  .roles { margin: 2px 0 12px 0; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
  .roles .roles-titulo { font-size: 0.85rem; opacity: 0.7; margin-right: 2px; }
  .rol-tag {
    font-size: 0.82rem; color: #ffffff; background: var(--azul);
    border-radius: 999px; padding: 2px 10px; display: inline-block;
  }
  .rol-tag.todos { background: var(--verde); }
  .tema-tag {
    font-size: 0.82rem; border: 1px solid var(--borde); border-radius: 999px;
    padding: 2px 10px; display: inline-block;
  }

  /* Capturas */
  [data-testid="stImage"] img {
    border: 1px solid var(--borde); border-radius: 10px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.12);
  }
  [data-testid="stImageCaption"], figcaption {
    font-size: 0.9rem; opacity: 0.8; text-align: left; margin-top: 6px;
  }

  /* Barra lateral */
  [data-testid="stSidebar"] .conteo {
    background: var(--suave); border-radius: 10px; padding: 8px 12px; font-size: 0.92rem;
  }

  .pie-figura { font-size: 0.9em; margin: 2px 0 14px 0; }
  .nota { background: #fff8e6; color: #3d3320; border-left: 4px solid #d9a441;
          padding: 8px 12px; border-radius: 4px; }

  @media (max-width: 640px) {
    .hero { padding: 20px 18px; }
    .hero h1 { font-size: 1.5rem; }
  }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

ROLES = [
    "Administrador",
    "Jefe de servicio",
    "Subjefe",
    "Subdirector Médico",
    "Subdirector Administrativo",
    "Director General",
    "Asistente del jefe",
    "Sindicato",
    "Control de Asistencia",
    "Encargado de Control de Asistencia",
    "Jefe de RH",
    "Empleado",
    "Secretaria de departamento",
]

# ?rol=<clave> (lo pasa el menú "Manual de usuario" del sistema) preselecciona el rol.
ROL_POR_CLAVE = {
    "administrador": "Administrador",
    "jefe": "Jefe de servicio",
    "subjefe": "Subjefe",
    "subdirector_medico": "Subdirector Médico",
    "subdirector_administrativo": "Subdirector Administrativo",
    "director_general": "Director General",
    "asistente_jefe": "Asistente del jefe",
    "sindicato": "Sindicato",
    "control_asistencia": "Control de Asistencia",
    "encargado_control_asistencia": "Encargado de Control de Asistencia",
    "jefe_rh": "Jefe de RH",
    "empleado": "Empleado",
    "secretaria_departamento": "Secretaria de departamento",
}

TABS = [
    "Acceso y registro",
    "Solicitar permiso",
    "Suplencias",
    "Aprobaciones",
    "Captura",
    "Administración",
    "Consultas y auditoría",
    "Firma y datos",
]

TODOS = "todos"

# ---------------------------------------------------------------------------
# Contenido. Cada sección: pestaña, título, roles a los que aplica,
# texto y figuras (archivo en assets/, pie).
# ---------------------------------------------------------------------------
SECCIONES = [
    {
        "tab": "Acceso y registro",
        "titulo": "Bienvenida",
        "roles": [TODOS],
        "cuerpo": """
- Antes los permisos eran en papel; ahora todo es en computadora. El flujo: el empleado pide, su jefe autoriza o rechaza, Control de Asistencia lo registra en Inspector y queda una **réplica** (copia en pantalla igual a la de papel).
- Cada quien tiene su propia cuenta. El **folio** (ej. P-2027-0001) es el comprobante del permiso: anotarlo.
- Nada se borra: queda registrado quién pidió, quién autorizó y cuándo.
""",
        "figs": [],
    },
    {
        "tab": "Acceso y registro",
        "titulo": "Acceso al sistema",
        "roles": [TODOS],
        "cuerpo": """
- Entrada única para todos los roles: **/acceso/**. Usuario: número de tarjeta. Contraseña: la asignada.
- **5 intentos fallidos bloquean el acceso 30 minutos**, por usuario o por IP. El mensaje de bloqueo es genérico, sin decir qué falló.
- En el pie del acceso están los enlaces al aviso de privacidad y a los términos y condiciones. El administrador configura esas URLs; si una está vacía, ese enlace no se muestra.
""",
        "figs": [("assets/cap-01-login.png", "Acceso: usuario (número de tarjeta) y contraseña.")],
    },
    {
        "tab": "Acceso y registro",
        "titulo": "Registro de cuenta nueva",
        "roles": [TODOS],
        "cuerpo": """
- Página pública **/registro/** ("¿No tienes cuenta? Regístrate" desde el acceso).
- Datos: tarjeta, últimos 4 del RFC, últimos 4 de la CURP (deben coincidir con el padrón), correo, contraseña nueva (mínimo 8, con confirmación), firma (subir o dibujar) y aceptación de términos.
- El área y el turno vienen del padrón; el empleado no los elige.
- Si los datos no coinciden, la tarjeta no existe o la cuenta ya está activa, el mensaje es el mismo genérico, sin revelar cuál fue el problema. Límite: 5 intentos fallidos por tarjeta o IP en 30 minutos.
- Las cuentas que crea la carga del padrón nacen **inactivas** (pendientes de validación), sin contraseña inicial: nadie entra con ellas hasta registrarse. El administrador puede activarlas manualmente desde Usuarios; entonces entran por primer acceso con la contraseña de fórmula.
""",
        "figs": [("assets/cap-43-registro.png", "Registro de empleado: tarjeta, últimos 4 de RFC y CURP, correo, contraseña nueva, firma y aceptación de términos.")],
    },
    {
        "tab": "Acceso y registro",
        "titulo": "Primer acceso",
        "roles": [TODOS],
        "cuerpo": """
- Al primer ingreso hay que completar cuatro cosas: **cambiar la contraseña** (mínimo 8), **registrar un correo**, **subir o dibujar la firma** (obligatoria) y **aceptar los términos** con la casilla "Leí el aviso de privacidad y acepto los términos y condiciones".
- Primera contraseña (cuentas creadas por el administrador): últimos 4 del RFC + últimos 4 de la CURP, 8 caracteres (ej. RFC …7890 + CURP …1234 = 78901234). Las cuentas del padrón que se registran solas no tienen contraseña de fórmula: el empleado pone la suya al registrarse.
- Hasta completarlo no se puede solicitar permisos: el acceso redirige aquí.
- La aceptación de términos queda registrada con fecha y hora.
- *Sin captura: ninguna cuenta de prueba estaba en estado de primer acceso al tomar las capturas.*
""",
        "figs": [],
    },
    {
        "tab": "Acceso y registro",
        "titulo": "Olvidé mi contraseña",
        "roles": [TODOS],
        "cuerpo": """
- Desde el acceso: "Olvidé mi contraseña". Llega un enlace de un solo uso que **expira en 1 hora**.
- Si el usuario no existe, el mensaje es el mismo genérico.
- Si el correo del sistema aún no está configurado, el restablecimiento lo hace el administrador desde Usuarios: genera una contraseña temporal de 10 caracteres y la muestra **una sola vez**.
""",
        "figs": [("assets/cap-44-olvide-clave.png", "Olvidé mi contraseña: campo de usuario o correo y botón para enviar el enlace.")],
    },
    {
        "tab": "Acceso y registro",
        "titulo": "Avisos: la campanita",
        "roles": [TODOS],
        "cuerpo": """
- En el encabezado, con el número de pendientes **nuevos**. Se actualiza cada 30 segundos. Sin sonido.
- Al abrirla se ven las últimas 5 notificaciones, con scroll para ver más. El contador se reinicia al hacer scroll dentro del desplegable, no al abrirlo. Cada renglón lleva al permiso al hacer clic.
- Qué cuenta por rol: jefes, permisos pendientes de aprobación (incluidos pasos de suplencia que pueden resolver); suplentes, suplencias por aceptar; Control de Asistencia, aprobados listos para capturar y aclaraciones respondidas; Encargado, lo mismo más escalamientos y correcciones de datos; Jefe de RH, suplencias en paso 5 y permisos a revisión; Sindicato, suplencias en paso 4; empleado, aclaraciones pendientes de respuesta y suplencias por aceptar.
- Al abrir el panel, los avisos se marcan como vistos.
""",
        "figs": [("assets/cap-45-campanita-abierta.png", "Campanita abierta como subjefe: aviso de una solicitud nueva, con tipo, folio y fecha.")],
    },
    {
        "tab": "Acceso y registro",
        "titulo": "Avisos del administrador",
        "roles": [TODOS],
        "cuerpo": """
- A veces al entrar aparece un aviso en pantalla, enviado por el administrador para todos o solo para algunos roles (fecha importante, cambio de forma de trabajar, mantenimiento).
- Leerlo completo hasta el final y cerrarlo; el sistema guarda que ya se leyó.
""",
        "figs": [],
    },
    {
        "tab": "Acceso y registro",
        "titulo": "Preguntas frecuentes",
        "roles": [TODOS],
        "cuerpo": """
- **No puedo entrar: dice que mi acceso está bloqueado.** 5 intentos fallidos seguidos bloquean 30 minutos. Esperar, o pedir una contraseña temporal al administrador.
- **¿Cuál es mi contraseña la primera vez?** Últimos 4 del RFC + últimos 4 de la CURP (8 caracteres). Al entrar pide cambiarla. (Solo cuentas creadas por el administrador; las del padrón que se registran solas no tienen contraseña de fórmula.)
- **Perdí mi folio. ¿Cómo lo encuentro?** En Mis permisos están todos, con su folio. Si lo registró la secretaria o el Sindicato, ellos lo ven en Mis envíos.
- **Mi permiso lleva días "en trámite". ¿Qué hago?** Abrir el permiso y ver el avance: quién lo tiene detenido. Si se pidió al subjefe y ya pasaron 3 días, usar Escalar en Mis permisos.
- **Me pidieron una aclaración. ¿Cuánto tiempo tengo?** 5 días hábiles, lunes a viernes. Responder dentro del permiso, en Mis permisos. Vencido el plazo, se rechaza definitivamente.
- **El sistema no me deja enviar mi solicitud.** Leer el mensaje: casi siempre falta el anexo, falta el horario (obligatorio en Omisión, Retardo mayor y Suplencia) o ya se llegó al límite de ese tipo.
- **¿Puedo pedir un permiso para un compañero?** No con la cuenta de empleado. Solo la secretaria de su departamento y el Sindicato, desde sus cuentas.
- **Rechacé un permiso por error. ¿Se puede arreglar?** No: el rechazo no se puede deshacer y el folio queda cerrado; el empleado debe pedir uno nuevo. Las aprobaciones y las capturas sí se pueden deshacer, si el permiso no avanzó más.
- **Mi nombre o mi turno están mal en el sistema.** Usar "Solicitar corrección de datos"; la petición llega al Encargado de Control de Asistencia, que corrige el registro.
- **¿Necesito imprimir mi permiso?** No: el trámite es todo en el sistema y el registro oficial es la captura. Para una copia en papel, abrir el permiso y usar Imprimir en la réplica.
- **No veo un botón que menciona este manual.** Los botones aparecen solo cuando aplican: Escalar aparece hasta que pasan 3 días; Cancelar desaparece cuando el permiso ya terminó. Si debería aparecer, revisar el estado del permiso o preguntar en Control de Asistencia.
""",
        "figs": [],
    },
    {
        "tab": "Acceso y registro",
        "titulo": "Sobre este manual",
        "roles": [TODOS],
        "cuerpo": """
- Todas las pantallas son capturas reales del sistema funcionando, tomadas el 5 de diciembre de 2026 con cuentas y datos de prueba; los nombres y folios son de ejemplo.
- Si un paso del manual no coincide con lo que se ve en pantalla, avisar a Control de Asistencia para corregirlo: el manual debe decir siempre lo que el sistema hace de verdad.
- Manual de uso del Sistema Digital de Permisos · Hospital General de Occidente (Zoquipan), Servicios de Salud Jalisco. Guía de apoyo para el personal; el trámite oficial es el que queda registrado en el sistema.
""",
        "figs": [],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "El camino de un permiso y sus estados",
        "roles": [TODOS],
        "cuerpo": """
- Un permiso normal tiene 4 pasos: **1)** se pide (formulario y folio); **2)** el jefe lo revisa (autoriza o rechaza; si el cupo semanal está lleno, espera en fila y avanza solo al liberarse un lugar); **3)** queda aprobado; **4)** Control de Asistencia lo registra ("captura") en Inspector y termina.
- Las suplencias tienen 6 pasos (ver Suplencias). Comisión y Tiempo necesario no pasan con el jefe: traen documento oficial que ya los autoriza y van directo al paso 4.
- Estados: **En trámite/Pendiente**, **Aprobado**, **Capturado**, **Rechazado** (con motivo escrito; ese folio ya no se puede usar), **En aclaración** (5 días hábiles para responder), **En revisión** (mandado al Jefe de RH por una duda), **Cancelado**, **Pausado**.
- El avance se ve en Mis permisos o en el detalle del permiso: estado y quién ya autorizó y quién falta.
""",
        "figs": [],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "Solicitar un permiso",
        "roles": [TODOS],
        "cuerpo": """
- **Solicitar permiso** en el menú. Lo pueden usar todos los roles con cuenta ligada al padrón, **excepto el Director General y el administrador**.
- El formulario trae los datos del padrón (tarjeta, nombre, departamento, turno). La tarjeta queda fijada a la cuenta: no se puede pedir a nombre de otro número.
- Tipo de permiso, fechas y motivo según el tipo: opcional en sindicales, económicos y pases de salida; **obligatorio en pago de guardia**; en vacaciones basta el periodo, que se agrega al motivo junto con lo que escriba el empleado.
- Los anexos son obligatorios donde la regla del tipo los exige (por ejemplo, constancia del ISSSTE, oficio o documento aprobatorio).
""",
        "figs": [("assets/cap-12-emp-solicitar.png", "Formulario de solicitud con los datos del padrón ya llenos.")],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "Los 18 tipos de permiso",
        "roles": [TODOS],
        "cuerpo": """
| Tipo | Qué se pone | Anexo | Reglas |
|---|---|---|---|
| Económico | Día o rango | — | Máx. 2 al mes. Turno nocturno o jornada acumulada: cada día cuenta como 2. Motivo opcional. |
| Onomástico | Día | — | Día de cumpleaños. Si se toma otro día, escribir en el motivo que sí se trabajó el cumpleaños. |
| Pago por tiempo ("pago de guardia") | Día o rango | — | Motivo obligatorio: escribir qué día extra se trabajó. |
| Vacaciones | Primer y último día, y periodo (ej. 1ro 2026) | — | Solo periodos pendientes de hasta un año atrás. El periodo se agrega solo al motivo. |
| C-30 (Concepto 30) | Rango y nivel de riesgo (alto, mediano o bajo) | Talón de pago más reciente | Sin talón no se puede enviar. |
| Licencia con goce (sindical) | Día o rango | Justificante solo si son más de 4 días seguidos | Motivo opcional. |
| Lic. cuidados maternos/paternos | Día o rango | Hoja del ISSSTE obligatoria | — |
| Pase de salida | Día; horas opcionales | — | Solo base e interino. Motivo opcional. Las horas se toman del registro de asistencia (Inspector). |
| Omisión | Día, si se olvidó entrada o salida, y horario (ej. 07:00–14:30) | — | Horario obligatorio. Eventual máx. 2 al mes; base/interino máx. 3 por quincena. |
| Suplencia | Día, horario y quién suple | — | Máx. 6 al mes, no 2 seguidas. 6 pasos de autorización. |
| Retardo mayor | Día y horario | — | Solo base e interino. Máx. 2 al mes. Horario obligatorio. |
| Comisión | Rango | Documento oficial que aprueba la comisión | Ya viene autorizado: no pasa con el jefe, va directo a Control de Asistencia. |
| Tiempo necesario | Rango | Documento oficial que lo aprueba | Igual que Comisión. |
| Licencia por matrimonio | Días | Acta de matrimonio obligatoria | — |
| Licencia por maternidad/paternidad | Días | Acta de nacimiento obligatoria | — |
| Licencia por defunción de familiar | Días | Acta de defunción obligatoria | — |
| Constancia médica | Día que se fue al médico | Constancia oficial del ISSSTE obligatoria | — |
| Ausencia autorizada | Rango | Oficio o memo con Vo.Bo. de las autoridades | Ese oficio es la autorización; sin él no se puede enviar. |

- Motivo opcional solo en Económico, Licencia con goce (sindical) y Pase de salida. En los demás hay que escribirlo. En Vacaciones basta poner el periodo.
""",
        "figs": [],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "Elegir al jefe",
        "roles": [TODOS],
        "cuerpo": """
- Escriba el nombre del jefe: los candidatos se reducen mientras escribe, con **nombre + cargo y área**. Solo salen de la lista que calcula el servidor, nunca texto libre. La coincidencia es tolerante a acentos y mayúsculas.
- Si hay un solo candidato elegible, el campo ya viene preseleccionado.
- Reglas por área: **Enfermería**, solo subjefes; **administrativas**, jefe de área, subjefe y jefe general; **médicas**, jefe de área y subjefe, más los subdirectores médicos (el turno matutino no ve al Subdirector Médico General, salvo su personal directo).
- Nunca auto-aprobación: el solicitante no se ofrece a sí mismo.
- Si el departamento y turno no tienen fila en el catálogo, el permiso se crea **sin jefe asignado y nadie lo ve**: avisar al administrador para que complete el catálogo o el organigrama.
""",
        "figs": [("assets/cap-47-solicitar-selector-jefe.png", "Selector de jefe: campo de autocompletado con el texto de ayuda, y debajo el aviso de firma con la casilla para dibujarla de nuevo.")],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "La firma al solicitar",
        "roles": [TODOS],
        "cuerpo": """
- Con firma guardada aparece el aviso **"Su firma registrada se usará en este permiso"** y la casilla **"Dibujar mi firma de nuevo"**. El recuadro para dibujar o subir solo aparece al palomearla.
- Sin firma guardada, los campos se muestran directo: la firma es obligatoria.
- La firma es obligatoria por procedimiento interno (DOM-504), no por ley. No es una firma electrónica: es una imagen subida o dibujada que queda guardada en el perfil y se reutiliza en las siguientes solicitudes.
""",
        "figs": [],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "Tipos sin formato de permiso",
        "roles": [TODOS],
        "cuerpo": """
- **Comisión y Tiempo necesario**: preautorizados, sin aprobación de jefe y sin réplica. Al registrarse quedan aprobados y pasan a la cola de captura de Control de Asistencia. Se ven fechas y anexo, no réplica.
- **Constancia médica**: requiere la constancia del ISSSTE como anexo.
- **Ausencia autorizada**: requiere oficio o memo con Vo.Bo. como anexo.
- Los cuatro tipos requieren anexo, aunque no lleven formato.
""",
        "figs": [],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "Mis permisos",
        "roles": [TODOS],
        "cuerpo": """
- **Mis permisos**: folio, tipo, fechas, estatus y avance de cada solicitud. Filtro por rango de fechas, últimos 3 meses por defecto; los pendientes siempre se ven.
- **Detalle del permiso**: historial completo, quién resolvió cada paso y cuándo, y la réplica.
- Desde aquí se responden las aclaraciones que pide Control de Asistencia (se puede subir archivos nuevos).
- **Cancelar**: abrir el permiso, Cancelar; el estado cambia a Cancelado. Si ocupaba un lugar del cupo semanal, queda libre. No aparece el botón si el permiso ya terminó (capturado o rechazado).
- **Escalar**: si se pidió al subjefe y pasan 3 días sin resolverlo, aparece Escalar y el permiso pasa al jefe general. No aplica al Vo.Bo. de Enfermería: ahí la campanita recuerda al subjefe a los 3 días, sin escalación.
""",
        "figs": [
            ("assets/cap-10-emp-inicio.png", "Inicio del empleado: accesos a Mis permisos, Solicitar permiso, Mis datos y Suplencias por aceptar."),
            ("assets/cap-11-emp-mis-permisos.png", "Mis permisos: folios, tipos, fechas y estatus de las solicitudes."),
            ("assets/cap-15-emp-detalle-permiso.png", "Detalle de un permiso: datos, avance y historial."),
        ],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "La réplica y la constancia",
        "roles": [TODOS],
        "cuerpo": """
- La **réplica** es el formato en pantalla, igual al de papel: datos, tipo marcado, fechas, motivo y firmas.
- No es un archivo guardado: el sistema la genera al abrirla con la información más reciente. Junto a ella se ve quién falta por firmar (esa lista no sale en papel). Para una copia en papel: Imprimir.
- Al capturarse, el sistema crea además la **constancia final** en PDF, con todas las firmas y, si aplica, el sello del sindicato.
""",
        "figs": [],
    },
    {
        "tab": "Solicitar permiso",
        "titulo": "Mis datos",
        "roles": [TODOS],
        "cuerpo": """
- **Mis datos**: datos del padrón, correo y firma guardada (cambiable aquí).
- **Solicitar corrección de datos**: departamento y turno. La solicitud va al **Encargado de Control de Asistencia**, no a los capturistas; él la valida y la aplica. Mientras está pendiente, los permisos en trámite siguen con los datos actuales.
""",
        "figs": [("assets/cap-13-emp-mis-datos.png", "Mis datos: datos del padrón, correo y firma guardada.")],
    },
    {
        "tab": "Suplencias",
        "titulo": "Suplencias por aceptar",
        "roles": ["Empleado", "Secretaria de departamento", "Asistente del jefe"],
        "cuerpo": """
- Módulo propio en el menú: **Suplencias por aceptar**. Solo las del paso 0 donde el empleado es el suplente indicado.
- **Aceptar o rechazar**; el rechazo exige motivo.
- Mismo patrón de firma que al solicitar: aviso de firma registrada + casilla "Dibujar mi firma de nuevo"; el recuadro solo aparece al palomearla.
- **Suplente externo**: casilla "El suplente no es trabajador del HGO"; antes de aceptar hay que indicar el lugar de adscripción. Si el suplente ya tiene firma registrada, al enviar la adscripción la aceptación es automática.
""",
        "figs": [
            ("assets/cap-14-emp-suplencias-aceptar.png", "Suplencias por aceptar, vacía, con el aviso de firma registrada."),
            ("assets/cap-42-suplencias-67890.png", "Suplencias por aceptar de Juan Suplente Prueba (67890): vacía, sin suplencias pendientes de aceptación."),
        ],
    },
    {
        "tab": "Suplencias",
        "titulo": "La cadena de la suplencia (6 pasos)",
        "roles": [TODOS],
        "cuerpo": """
- **0** el suplente acepta o rechaza · **1** subjefe · **2** Vo.Bo. de Control de Asistencia · **3** Jefe de Enfermería · **4** Sindicato · **5** Jefe de RH.
- En **Enfermería** la suplencia nunca se dirige inicialmente al jefe general: primero va con el Vo.Bo. del subjefe. En otras áreas sí se puede dirigir al jefe general; firma los pasos 1 y 3, con el Vo.Bo. de Control de Asistencia en medio.
- Máximo **6 suplencias al mes**, sin 2 consecutivas.
- **Horario obligatorio, tecleado** (p. ej. 07:00-14:30): son las horas que debe trabajar el suplente.
- El motivo se captura al solicitar (obligatorio) y queda en el sistema (detalle y bitácora), pero **no se imprime en la réplica**.
""",
        "figs": [("assets/cap-16-replica-suplencia.png", "Réplica de suplencia: solicitud de suplencias de personal, con bloques de solicitante y suplente.")],
    },
    {
        "tab": "Suplencias",
        "titulo": "La réplica de la suplencia",
        "roles": [TODOS],
        "cuerpo": """
- Cada bloque de firma lleva al aprobador de **su** paso: Jefe Inmediato (paso 1), Vo.Bo. Jefe de Enfermería (paso 3), Vo.Bo. Recursos Humanos (paso 5, al completarse la cadena), Delegado Sindical (paso 4: firma con nombre y fecha, y el sello institucional a la derecha).
- En cada bloque, el nombre en letras pequeñas queda de fondo y la firma va encima.
- Con la cadena completa cabe en **una hoja carta**. El avance de la cadena se ve en pantalla debajo de la réplica, fuera del área de impresión.
""",
        "figs": [],
    },
    {
        "tab": "Suplencias",
        "titulo": "Suplencias pendientes por rol",
        "roles": ["Control de Asistencia", "Encargado de Control de Asistencia", "Sindicato", "Jefe de RH"],
        "cuerpo": """
- La pestaña **Suplencias pendientes** es solo para cuatro roles: **Control de Asistencia** y **Encargado de Control de Asistencia** ven el paso 2 (Vo.Bo.), **Sindicato** el paso 4 y **Jefe de RH** el paso 5.
- Los pasos 1 y 3 no están aquí: se resuelven en la **Bandeja del jefe**.
""",
        "figs": [
            ("assets/cap-24-sindicato-suplencias.png", "Suplencias pendientes vistas por Sindicato (paso 4)."),
            ("assets/cap-26-control-suplencias.png", "Suplencias pendientes vistas por Control de Asistencia (paso 2)."),
            ("assets/cap-36-jefe-rh-suplencias.png", "Suplencias pendientes vistas por el Jefe de RH (paso 5)."),
        ],
    },
    {
        "tab": "Suplencias",
        "titulo": "Vo.Bo. de Control de Asistencia en suplencias",
        "roles": ["Control de Asistencia", "Encargado de Control de Asistencia"],
        "cuerpo": """
- El Vo.Bo. es el **paso 2** de la cadena de la suplencia. Lo hacen igual Control de Asistencia y el Encargado de Control de Asistencia.
- **Suplencias pendientes**: abrir la suplencia, revisar quién la pide, día, horario y quién suple.
- Si todo está bien, **"Sí procede"**: pasa al jefe general (paso 3) y queda registrado quién dio el Vo.Bo. Si algo está mal, **"No procede"** con motivo: la suplencia se detiene y el motivo queda registrado.
""",
        "figs": [],
    },
    {
        "tab": "Aprobaciones",
        "titulo": "Bandeja del jefe",
        "roles": ["Jefe de servicio", "Subjefe", "Subdirector Médico", "Subdirector Administrativo", "Director General", "Jefe de RH"],
        "cuerpo": """
- **Bandeja del jefe**: los permisos asignados por el catálogo. La bandeja es **por asignación, no por rol**: quien esté nombrado jefe en una fila habilitada la tiene.
- **Aprobar o rechazar**; el rechazo exige motivo. Filtro por rango de fechas, últimos 3 meses por defecto; los pendientes siempre se ven. La bandeja se ordena por fecha de inicio del permiso (lo más próximo primero), Sindicato primero.
- Si sale vacía, falta la fila del catálogo para ese departamento y turno: avisar al administrador.
- El Jefe de RH ve solo los permisos de sus empleados directos (sus filas del catálogo).
""",
        "figs": [
            ("assets/cap-19-subjefe-bandeja.png", "Bandeja del subjefe: permiso en espera de su Vo.Bo., con réplica y un aviso en la campanita."),
            ("assets/cap-21-jefe-bandeja.png", "Bandeja del jefe vacía: en Enfermería los permisos llegan al jefe general solo después del Vo.Bo. del subjefe."),
            ("assets/cap-34-jefe-rh-bandeja.png", "Bandeja del jefe del Jefe de RH: solo sus empleados directos."),
            ("assets/cap-38-subdirector-bandeja.png", "Bandeja del subdirector: permisos de los jefes de su rama."),
            ("assets/cap-39-dg-bandeja.png", "Bandeja del Director General: permisos de los subdirectores."),
        ],
    },
    {
        "tab": "Aprobaciones",
        "titulo": "Vo.Bo. de Enfermería",
        "roles": ["Jefe de servicio", "Subjefe"],
        "cuerpo": """
- En **Enfermería**, para todos los permisos excepto suplencia, comisión y tiempo necesario: el **subjefe da Vo.Bo. primero** y el **Jefe de Enfermería es el único que aprueba**. La subjefa no aprueba, solo da Vo.Bo.
- El Vo.Bo. **no va en la réplica**, pero en el detalle se ve quién lo dio y cuándo.
- La subjefa puede rechazar en el Vo.Bo., con motivo obligatorio.
- No hay escalación: la campanita recuerda al subjefe a los 3 días. El permiso del propio subjefe va directo al Jefe de Enfermería, sin Vo.Bo.
""",
        "figs": [],
    },
    {
        "tab": "Aprobaciones",
        "titulo": "Mis aprobaciones",
        "roles": ["Jefe de servicio", "Subjefe", "Subdirector Médico", "Subdirector Administrativo", "Director General", "Jefe de RH"],
        "cuerpo": """
- **Mis aprobaciones**: los permisos que ha aprobado el jefe.
- El jefe general ve también lo aprobado por sus subjefes a cargo; el subjefe solo ve lo propio. El Jefe de RH ve todo.
""",
        "figs": [("assets/cap-22-jefe-mis-aprobaciones.png", "Mis aprobaciones: permisos aprobados por el jefe.")],
    },
    {
        "tab": "Aprobaciones",
        "titulo": "Delegaciones",
        "roles": ["Jefe de servicio", "Subjefe", "Subdirector Médico", "Subdirector Administrativo", "Director General", "Jefe de RH", "Asistente del jefe"],
        "cuerpo": """
- El jefe crea la delegación **directo**, eligiendo a la persona del padrón con autocompletado. Al elegirla, su rol cambia a **asistente del jefe** ahí mismo, sin paso previo del administrador.
- Vigencia desde/hasta. Al vencer, el rol vuelve solo (salvo que la persona tenga otra delegación activa).
- Bitácora de a quién se autorizó y qué aprobó en su nombre; opción **"Autorizar nuevamente"** con fechas nuevas (nueva delegación, no renovación de la misma).
- Al reemplazar a un jefe, sus delegaciones se cierran solas ("Cierre automático: cambio de jefe") y el asistente vuelve a empleado común.
- La asistente actúa con su propio login y ve la bandeja del jefe en su módulo **Bandeja del asistente**. Cada acción registra ambos nombres: resuelto en nombre del jefe, operado por la asistente. El asistente también tiene las opciones de empleado común (Mis permisos, Solicitar permiso, Mis datos, Suplencias por aceptar).
- El Jefe de RH también delega: su asistente ve sus suplencias en paso 5 y sus permisos a revisión, y los resuelve en su nombre.
""",
        "figs": [
            ("assets/cap-20-subjefe-delegaciones.png", "Delegaciones del subjefe: a quién autorizó y con qué vigencia."),
            ("assets/cap-37-jefe-rh-delegaciones.png", "Delegaciones del Jefe de RH."),
            ("assets/cap-41-asistente-bandeja.png", "Bandeja del asistente: pendientes del jefe, en su nombre."),
        ],
    },
    {
        "tab": "Aprobaciones",
        "titulo": "Permisos a revisión",
        "roles": ["Encargado de Control de Asistencia", "Jefe de RH"],
        "cuerpo": """
- El **Encargado de Control de Asistencia** envía un permiso al Jefe de RH para revisión, con un mensaje que explica el motivo.
- El **Jefe de RH** lo libera o lo rechaza desde **Permisos a revisión**.
""",
        "figs": [("assets/cap-35-jefe-rh-revision.png", "Permisos a revisión del Jefe de RH.")],
    },
    {
        "tab": "Aprobaciones",
        "titulo": "Deshacer tu última acción",
        "roles": ["Jefe de servicio", "Subjefe", "Subdirector Médico", "Subdirector Administrativo", "Director General", "Control de Asistencia", "Encargado de Control de Asistencia", "Sindicato", "Jefe de RH"],
        "cuerpo": """
- Si se aprobó algo por error, se puede deshacer: abrir el permiso, botón **Deshacer**; el permiso regresa al paso anterior como si no se hubiera resuelto.
- La acción original no se borra: queda en el historial junto con el deshacer.
- Solo la última acción; solo si el permiso no avanzó más (si la siguiente persona ya resolvió, ya no se puede). El **rechazo nunca se puede deshacer**. Revertir una captura también es en dos pasos, igual que al capturar.
""",
        "figs": [],
    },
    {
        "tab": "Aprobaciones",
        "titulo": "Subdirectores y Director General",
        "roles": ["Jefe de servicio", "Subdirector Médico", "Subdirector Administrativo", "Director General"],
        "cuerpo": """
- Cada quien ve solo su rama: Subdirector Médico y subdirectores de turno, la rama médica; Subdirectora Administrativa, la rama administrativa; Director General, arriba de las dos.
- Jefe general que pide un permiso propio: elige en la lista a qué subdirector de su rama se lo manda; el sistema no lo elige solo por el turno.
- Subdirector de turno: sus permisos van al Subdirector Médico general. Subdirector Médico general y Subdirectora Administrativa: sus permisos van al Director General.
- Para autorizar, todo funciona igual que en la bandeja de cualquier jefe: uno por uno o en lista, aprobar o rechazar con motivo.
""",
        "figs": [],
    },
    {
        "tab": "Aprobaciones",
        "titulo": "Jefe de RH",
        "roles": ["Jefe de RH"],
        "cuerpo": """
- **Bandeja del jefe**: autoriza los permisos del personal que le reporta directo, igual que cualquier jefe (ver Bandeja del jefe). También puede delegar esa bandeja en un asistente desde Delegaciones.
- **Suplencias, paso 5 (último)**: en Suplencias pendientes, las que ya traen todas las firmas anteriores. Al aprobar queda lista para que Control de Asistencia la registre; al capturarse, su firma se pone sola en la constancia final.
- **Permisos a revisión**: los que manda el Encargado de Control de Asistencia, cada uno con un mensaje que explica la duda. Leer el mensaje y el permiso completo, y resolverlo; la resolución queda registrada.
- **Su bitácora es más corta a propósito**: solo muestra permisos capturados o rechazados, es decir, lo que ya terminó. Ve todas las réplicas, sin restricciones.
""",
        "figs": [],
    },
    {
        "tab": "Captura",
        "titulo": "Captura de permisos aprobados",
        "roles": ["Control de Asistencia", "Encargado de Control de Asistencia"],
        "cuerpo": """
- La captura en Inspector es **solo** para Control de Asistencia y Encargado de Control de Asistencia. Ningún otro rol captura.
- **Dos pasos**: palomear y confirmar, para evitar errores de un solo clic. Igual para revertir una captura.
- Filtros por tipo y por periodo: una quincena (1–15 o 16 a fin de mes, por fecha de inicio), un mes o todos los pendientes. Botón para palomear todos los visibles.
- En **Capturados** cada usuario solo ve los permisos capturados con su propio login; los pendientes son cola compartida. El Encargado ve todas las capturas para supervisión.
""",
        "figs": [
            ("assets/cap-25-control-captura.png", "Captura: permiso aprobado listo para capturar, con su réplica."),
            ("assets/cap-31-encargado-captura.png", "Captura vista por el Encargado de Control de Asistencia."),
        ],
    },
    {
        "tab": "Captura",
        "titulo": "Aclaraciones",
        "roles": ["Control de Asistencia", "Encargado de Control de Asistencia", "Empleado"],
        "cuerpo": """
- Control de Asistencia pide aclaración; el empleado responde y puede subir archivos nuevos.
- Plazo máximo: **5 días hábiles** (lunes a viernes) desde la solicitud. Vencido, el permiso se rechaza definitivamente por fuera de tiempo.
- Solo los permisos **aprobados aún no capturados** se pueden rechazar o pausar, siempre con motivo.
""",
        "figs": [("assets/cap-30-encargado-dudas.png", "Dudas y aclaraciones: permisos en aclaración y sus respuestas.")],
    },
    {
        "tab": "Captura",
        "titulo": "Empleados boletinados",
        "roles": ["Encargado de Control de Asistencia", "Administrador"],
        "cuerpo": """
- El administrador **boletina** a un empleado por número de tarjeta, con las fechas en que aplica el boletín.
- Cuando ese empleado registra un permiso, su jefe lo aprueba y queda listo para captura, se notifica al **Encargado de Control de Asistencia**.
""",
        "figs": [],
    },
    {
        "tab": "Captura",
        "titulo": "Encargado de Control de Asistencia",
        "roles": ["Encargado de Control de Asistencia"],
        "cuerpo": """
- Hace todo lo de Control de Asistencia (Vo.Bo., captura, aclaraciones, bitácora) y además:
- **Dudas de capturistas**: cuando un capturista no sabe qué hacer con un permiso, lo manda como duda. Resolverla o mandarla a revisión del Jefe de RH.
- **Correcciones de datos**: cuando un empleado pide corregir un dato (nombre, turno, departamento), la petición llega aquí. Solo el Encargado puede corregir el registro; los capturistas no.
- **Supervisar las capturas**: en Capturados ve las capturas de todo el equipo, no solo las propias.
- **Boletinados**: recibe el aviso cuando un permiso de un empleado boletinado queda aprobado y listo para captura.
- **Permisos a revisión**: envía al Jefe de RH los permisos con duda, con un mensaje que explica el motivo.
""",
        "figs": [],
    },
    {
        "tab": "Captura",
        "titulo": "Constancia final",
        "roles": [TODOS],
        "cuerpo": """
- Documento PDF distinto de la réplica. Se genera **bajo demanda**, no se guarda como archivo.
- Lleva la firma vigente a la fecha de resolución y el sello del sindicato cuando aplica.
""",
        "figs": [],
    },
    {
        "tab": "Administración",
        "titulo": "Administración: 11 pestañas",
        "roles": ["Administrador"],
        "cuerpo": """
- **Administración** tiene 11 pestañas: Usuarios, Jefes por turno, Organigrama, Cuotas semanales, Cargar catálogos, Cargar personal, Sello y logo, Boletinar, Registro de accesos, Configuración y Sincronización.
- El administrador **no aprueba ni captura** permisos. Tampoco borra usuarios: se inhabilitan (el borrado rompería la auditoría).
""",
        "figs": [
            ("assets/cap-02-inicio-admin.png", "Inicio del administrador: accesos a Administración y a las bitácoras."),
            ("assets/cap-03-admin-administracion.png", "Administración con sus 11 pestañas."),
        ],
    },
    {
        "tab": "Administración",
        "titulo": "Usuarios",
        "roles": ["Administrador"],
        "cuerpo": """
- Crear: nombre, login, contraseña (mínimo 8), rol y área. Habilitar o deshabilitar. **Restablecer contraseña**: genera una temporal de 10 caracteres y la muestra una sola vez; obliga cambio en el primer ingreso.
- Restricción de login por IP: el administrador puede limitar un login a una IP indicada; el acceso denegado muestra el mensaje genérico y queda registrado.
- Buscador por nombre, login o tarjeta; subpestañas por rol con conteos, **Todos**, **Inhabilitados** y **Pendientes de validación**; 50 por página.
- El administrador no puede cambiar su propio rol.
""",
        "figs": [],
    },
    {
        "tab": "Administración",
        "titulo": "Organigrama visual",
        "roles": ["Administrador"],
        "cuerpo": """
- El árbol **es la fuente del catálogo**: cada cambio regenera las filas de Jefes por turno en la misma operación.
- Raíz única: Director General. Cada nodo se asigna buscando al empleado en el padrón (autocompletado, nunca texto libre); el **turno se toma del padrón**, no se teclea.
- **Crear subrama** sin límite de profundidad; el administrador pone el nombre de cada rama.
- Casilla **"Único jefe de área (todos los turnos)"**, solo en nodos de jefe de área: la fila cubre todos los turnos y el ruteo la usa cuando no hay fila del turno exacto.
- **Vista de huecos**: nodos sin empleado asignado y departamentos del padrón sin nodo ni fila.
- Ventana con paneo (arrastrar), zoom con rueda y botones (**25%–200%**), "Ajustar a pantalla", "Centrar en la raíz", ramas plegables y buscador que centra y resalta el nodo. Líneas conectoras en codo entre padre e hijo.
""",
        "figs": [("assets/cap-06-admin-organigrama.png", "Organigrama: árbol con el Director General en la raíz, zoom y controles de vista.")],
    },
    {
        "tab": "Administración",
        "titulo": "Jefes por turno",
        "roles": ["Administrador"],
        "cuerpo": """
- Filas: servicio, subárea, turno, jefe general, jefe de área, subjefe, habilitado, aplica cupo semanal.
- Los jefes nombrados deben **existir como usuarios en el padrón**; si no, el sistema no los reconoce como jefes. El padrón va primero.
- Editar e inhabilitar por fila; nunca se borra. La fila inhabilitada deja de recibir permisos nuevos; los que están en trámite no se rompen ni se reasignan.
""",
        "figs": [("assets/cap-09-admin-jefes-turno.png", "Jefes por turno: filas del catálogo con sus jefes y turnos.")],
    },
    {
        "tab": "Administración",
        "titulo": "Cargar padrón y catálogo",
        "roles": ["Administrador"],
        "cuerpo": """
- Carga por **CSV** con vista previa (nuevos, actualizados, ausentes) y errores por fila.
- Padrón: tarjeta, nombre, apellidos, turno, tipo de personal, codestado, departamento, últimos 4 del RFC y de la CURP, correo opcional. Solo se guardan los **últimos 4** del RFC y de la CURP, nunca completos.
- **Actualización completa**: los ausentes se marcan inactivos (no se borran); un campo en blanco no borra el valor anterior.
- Exportar padrón y catálogo en CSV, solo admin. Alta individual de empleados con los mismos campos y validaciones.
- La carga del padrón crea las cuentas **inactivas** (pendientes de validación), sin contraseña de fórmula. El CSV es la fuente del padrón: la sincronización automática no lo sustituye ni sobrescribe los turnos manuales.
""",
        "figs": [],
    },
    {
        "tab": "Administración",
        "titulo": "Configuración, sello y logo",
        "roles": ["Administrador"],
        "cuerpo": """
- **Configuración**: días de escalación (3 días por defecto), enlaces al aviso de privacidad y a los términos y condiciones, y la URL del manual de usuario.
- **Sello y logo**: el logo del hospital y el sello del sindicato se suben desde el panel, sin tocar código.
- **Sincronización**: botón deshabilitado a propósito (fase 2). La pestaña muestra además el estado de la hora de internet (fuente, última sincronización y desfase).
""",
        "figs": [("assets/cap-08-admin-configuracion.png", "Configuración: escalación, enlaces de aviso y términos, y URL del manual.")],
    },
    {
        "tab": "Consultas y auditoría",
        "titulo": "Consulta de permisos por empleado",
        "roles": ["Control de Asistencia", "Director General"],
        "cuerpo": """
- **Consulta de permisos**: buscar empleado por tarjeta o nombre en todo el hospital (tolerante a acentos y mayúsculas) y ver sus permisos aprobados, rechazados y capturados, con detalle y réplica.
- Sin Auditoría ni PDF único: eso es solo del Encargado de Control de Asistencia.
""",
        "figs": [
            ("assets/cap-27-control-consulta.png", "Consulta de permisos vista por Control de Asistencia."),
            ("assets/cap-40-dg-consulta.png", "Consulta de permisos vista por el Director General."),
        ],
    },
    {
        "tab": "Consultas y auditoría",
        "titulo": "Bitácoras",
        "roles": ["Control de Asistencia", "Encargado de Control de Asistencia", "Administrador", "Jefe de servicio", "Subjefe", "Jefe de RH"],
        "cuerpo": """
- **Bitácora general**: folio, fechas, tarjeta, nombre, departamento, turno, tipo, estatus, resolución, motivo de rechazo, capturado por y en.
- **Bitácora de mi área** (jefe/subjefe): solo su departamento y turno.
- **Bitácora técnica** (solo administrador): accesos, consultas por folio y tarjeta, cambios de configuración, cargas CSV. Filtro por rango de fechas, últimos 3 meses por defecto.
- El Jefe de RH tiene su bitácora limitada: solo permisos capturados o rechazados, de todo el hospital.
- **Bitácora de mi área e historial** (jefe/subjefe): **Métricas / Historial** busca por nombre o tarjeta y rango de fechas; muestra todos los permisos de esa persona en ese periodo (útil para ver cuántos económicos lleva antes de autorizar otro). Exportable a Excel.
""",
        "figs": [("assets/cap-04-admin-bitacora-general.png", "Bitácora general: listado completo de permisos con sus datos de auditoría.")],
    },
    {
        "tab": "Consultas y auditoría",
        "titulo": "Auditoría",
        "roles": ["Encargado de Control de Asistencia", "Jefe de RH"],
        "cuerpo": """
- **Auditoría**: buscar por tarjeta o nombre; escribir N empleados separados por coma y elegir el rango de fechas (por fecha de inicio del permiso): lista por empleado con todos sus permisos en ese rango.
- Botón para generar **todas las réplicas en un solo PDF**. Cada generación queda registrada. Solo el Encargado genera el PDF único; el Jefe de RH ve todas las réplicas.
""",
        "figs": [("assets/cap-29-encargado-auditoria.png", "Auditoría: búsqueda por empleado y generación de réplicas en un solo PDF.")],
    },
    {
        "tab": "Consultas y auditoría",
        "titulo": "Alertas de seguridad",
        "roles": ["Administrador"],
        "cuerpo": """
- **Alertas de seguridad**: patrones raros, como muchos fallos de login desde una IP o consultas repetidas de folios ajenos.
- Las consultas por folio y tarjeta quedan registradas (folio y tarjeta intentados, éxito o fracaso, fecha, hora e IP); solo el administrador ve ese registro.
""",
        "figs": [("assets/cap-05-admin-alertas.png", "Alertas de seguridad del administrador.")],
    },
    {
        "tab": "Firma y datos",
        "titulo": "Mi firma / sello",
        "roles": ["Jefe de servicio", "Subjefe", "Sindicato", "Jefe de RH", "Subdirector Médico", "Subdirector Administrativo", "Director General"],
        "cuerpo": """
- **Mi firma / sello**: subir o dibujar la firma. La vigente queda guardada y se reutiliza; las versiones anteriores se conservan (firma versionada).
- Esta pantalla **no es para el empleado común**: él gestiona su firma en **Primer acceso** y en **Mis datos**, no aquí.
- El sello institucional del sindicato solo aparece en el bloque Delegado Sindical de la réplica de suplencia.
""",
        "figs": [("assets/cap-46-mi-firma-sello.png", "Mi firma / sello: firma actual registrada y formulario para subir o dibujar una nueva.")],
    },
    {
        "tab": "Firma y datos",
        "titulo": "Registrar un permiso por otro",
        "roles": ["Sindicato", "Secretaria de departamento"],
        "cuerpo": """
- **Sindicato** registra permisos para otros empleados ("Enviar permiso por un trabajador"). **Secretaria de departamento**, solo para empleados activos de su mismo departamento.
- Regla: si el destinatario **no completó su registro** (cuenta no activa) o **no tiene firma registrada**, no se le puede registrar un permiso; el sistema lo bloquea con un mensaje claro. También aplica en la carga masiva de Sindicato.
- Nadie registra un permiso por otro empleado sin que ese empleado tenga cuenta activa y firma en archivo.
""",
        "figs": [
            ("assets/cap-23-sindicato.png", "Inicio de Sindicato: enviar permiso por un trabajador y suplencias."),
            ("assets/cap-28-sindicato-destinatario.png", "Registro por otro: al buscar un empleado sin cuenta ligada al padrón, el sistema lo rechaza."),
            ("assets/cap-32-secretaria-por-otro.png", "Registro por otro como secretaria: bloqueo cuando el destinatario no completó su registro."),
            ("assets/cap-33-secretaria-mis-envios.png", "Mis envíos de la secretaria: permisos registrados por otros."),
        ],
    },
    {
        "tab": "Firma y datos",
        "titulo": "Carga masiva desde Excel",
        "roles": ["Sindicato"],
        "cuerpo": """
- Para muchos permisos a la vez, no capturarlos uno por uno: se suben juntos desde Excel.
- **Exportar el Excel "Permisos por capturar"**: descarga un archivo con los permisos pendientes del jefe y los ya aprobados por él, en el formato correcto (la plantilla oficial).
- Completar o corregir datos, una fila por permiso. Guardar.
- Subir el archivo en la carga masiva y revisar la **lista previa**: qué permisos se van a crear y qué filas tienen errores.
- **Confirmar**: las filas buenas reciben su folio y quedan pendientes. La carga masiva nunca aprueba nada sola. Las filas con error no se crean y el sistema dice por qué.
- Anexos: por cada permiso se marca si el documento va adjunto o se adjunta después; si el tipo exige documento por regla, el sistema lo marca obligatorio aunque el Excel diga que no.
- Fila con error: corregirla en el Excel y subir de nuevo solo lo que faltó; las demás no se duplican si ya fueron creadas. Usar siempre el archivo que exporta el sistema como base; no cambiar los encabezados de las columnas.
""",
        "figs": [],
    },
    {
        "tab": "Firma y datos",
        "titulo": "Consultar un permiso",
        "roles": [TODOS],
        "cuerpo": """
- La consulta pide **folio y número de tarjeta**.
- Los intentos quedan registrados (folio y tarjeta intentados, éxito o fracaso, fecha, hora e IP) para detectar consultas de folios ajenos; solo el administrador ve ese registro.
""",
        "figs": [],
    },
]


# ---------------------------------------------------------------------------
# Presentación
# ---------------------------------------------------------------------------

def aplica_a(seccion, rol):
    if rol == "Todos los roles":
        return True
    roles = seccion["roles"]
    return TODOS in roles or rol in roles


def etiqueta_roles(seccion):
    """Texto plano (se conserva por compatibilidad)."""
    if TODOS in seccion["roles"]:
        return "Aplica a: todos los roles"
    return "Aplica a: " + ", ".join(seccion["roles"])


def html_roles(seccion, tab=None):
    """Etiquetas de rol en forma de pastillas; opcionalmente indica el tema."""
    if TODOS in seccion["roles"]:
        pastillas = '<span class="rol-tag todos">Todos los roles</span>'
    else:
        pastillas = "".join(
            f'<span class="rol-tag">{r}</span>' for r in seccion["roles"]
        )
    tema = f'<span class="tema-tag">{tab}</span>' if tab else ""
    return (
        '<div class="roles"><span class="roles-titulo">Aplica a:</span>'
        f"{pastillas}{tema}</div>"
    )


def mostrar_seccion(seccion, expandir=False, mostrar_tab=False):
    with st.expander(seccion["titulo"], expanded=expandir):
        st.markdown(
            html_roles(seccion, seccion["tab"] if mostrar_tab else None),
            unsafe_allow_html=True,
        )
        st.markdown(seccion["cuerpo"])
        for ruta, pie in seccion["figs"]:
            st.image(ruta, caption=pie, width="stretch")


def encabezado():
    total_caps = sum(len(s["figs"]) for s in SECCIONES)
    st.markdown(
        f"""
        <div class="hero">
          <p class="hero-lugar">Hospital General de Occidente · Zoquipan, Jalisco</p>
          <h1>Manual de uso del Sistema Digital de Permisos</h1>
          <p>Cómo solicitar, aprobar y capturar los permisos del personal.
          Todo requiere cuenta: la entrada es <b>/acceso/</b>. Elija su rol en
          el menú lateral para ver solo lo que le corresponde; las secciones
          comunes las ven todas las personas.</p>
          <div class="datos">
            <span class="dato"><b>{len(SECCIONES)}</b>secciones</span>
            <span class="dato"><b>{len(ROLES)}</b>roles</span>
            <span class="dato"><b>{total_caps}</b>capturas reales</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main():
    encabezado()

    # Rol inicial desde ?rol=<clave> (lo pasa el menú del sistema).
    rol_inicial = "Todos los roles"
    try:
        clave = st.query_params.get("rol", "")
        if clave in ROL_POR_CLAVE:
            rol_inicial = ROL_POR_CLAVE[clave]
    except Exception:
        pass

    with st.sidebar:
        st.header("🏥 Manual de permisos")
        rol = st.selectbox(
            "Su rol",
            ["Todos los roles"] + ROLES,
            index=(["Todos los roles"] + ROLES).index(rol_inicial),
        )
        busqueda = st.text_input(
            "Buscar en el manual",
            placeholder="Ej.: suplencia, delegación, captura…",
        )

    visibles = [s for s in SECCIONES if aplica_a(s, rol)]

    with st.sidebar:
        st.markdown(
            f'<div class="conteo">Mostrando <b>{len(visibles)}</b> de '
            f"{len(SECCIONES)} secciones</div>",
            unsafe_allow_html=True,
        )
        st.markdown("---")
        st.markdown(
            "**Sobre este manual**\n\n"
            "Capturas reales del sistema (diciembre 2026). "
            "Los textos de aviso de privacidad y términos y condiciones "
            "son borradores pendientes de Jurídico; los enlaces reales "
            "los configura el administrador."
        )

    if busqueda.strip():
        q = busqueda.strip().lower()
        halladas = [
            s
            for s in visibles
            if q in s["titulo"].lower()
            or q in s["cuerpo"].lower()
            or any(q in pie.lower() for _, pie in s["figs"])
        ]
        st.header(f"Resultados para “{busqueda.strip()}” ({len(halladas)})")
        if not halladas:
            st.info("Sin coincidencias. Pruebe con otra palabra (suplencia, captura, firma…).")
        for i, s in enumerate(halladas):
            mostrar_seccion(s, expandir=(i == 0), mostrar_tab=True)
    else:
        etiquetas = [
            f"{t} ({sum(1 for s in visibles if s['tab'] == t)})" for t in TABS
        ]
        pestanas = st.tabs(etiquetas)
        for tab_nombre, tab in zip(TABS, pestanas):
            with tab:
                de_tab = [s for s in visibles if s["tab"] == tab_nombre]
                if not de_tab:
                    st.info("Nada en este tema para el rol seleccionado.")
                for i, s in enumerate(de_tab):
                    mostrar_seccion(s, expandir=(i == 0))

    st.markdown("---")
    st.caption(
        "Manual de uso del Sistema Digital de Permisos HGO · Diciembre 2026 · "
        "Capturas del sistema en pruebas. "
        "Dudas de datos (departamento, turno): al Encargado de Control de Asistencia."
    )


if __name__ == "__main__":
    main()
