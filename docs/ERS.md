> **Documento académico — Especificación de Requisitos de Software (IEEE 830)**
>
> Fuente de verdad funcional del proyecto PrestaMeDios: requisitos (USR, PRE, RES, NOV, GLO, IA), casos de uso, diseño e iteraciones.
> **Versión viva:** integra en los requisitos y casos de uso los cambios acordados después de la aprobación de la cursada (Iteraciones 5 y 6). La versión entregada para la regularidad es el documento de Google Docs del equipo, que conserva los requisitos tal como se aprobaron (Iteraciones 1 a 4) y registra esos cambios en sus iteraciones y en un anexo.
> Ubicaciones anteriores: `Backend-PrestaMeDios/README.md` (hasta el 2026-10-08) y `Backend-PrestaMeDios/docs/ERS.md` (hasta el 2026-10-27; el historial previo de cambios está en ese repo). Las guías técnicas de instalación y uso están en el `README.md` de [`Backend-PrestaMeDios`](https://github.com/PrestaMeDios-org/Backend-PrestaMeDios) y de [`Frontend-PrestaMeDios`](https://github.com/PrestaMeDios-org/Frontend-PrestaMeDios).

# PrestaMeDios

**Sistema de Gestión de Recursos y Reservas para el Laboratorio de Medios Audiovisuales**

**Laboratorio de Software**
**Curso 2026**

* Matías Araujo
* Joaquín Eberle
* Daniel Sardinas
* Fabrizio Verdú
* Facundo Zamora

**Entrega parcial**
09/10/2026

---

## ÍNDICE

* INTRODUCCIÓN (4)
* ESPECIFICACIÓN DE REQUERIMIENTOS (6)
* Introducción y ámbito del sistema (6)
* Definiciones, siglas y abreviaturas (7)
* Referencias (8)
* Descripción general (8)
* Funciones del producto (8)
* Características de los usuarios (9)
* Restricciones (10)
* Suposiciones y Dependencias (11)
* Requisitos futuros (11)
* Requisitos específicos (11)
* Subsistema 1: Gestión de Usuarios y sus Historiales (11)
* Subsistema 2: Préstamos de Equipamiento y Computadoras (12)
* Subsistema 3: Reserva de Espacios (15)
* Subsistema 4: Novedades y Notificaciones (16)
* Subsistema 5: Configuración Global y Entorno (17)
* Subsistema 6: Integración de IA (límite de alcance) (18)




* CRONOGRAMA DE TRABAJO (19)
* METODOLOGÍA DE DESARROLLO (20)
* HERRAMIENTAS UTILIZADAS (21)
* ANÁLISIS (22)
* Casos de Uso (22)


* DISEÑO (40)
* Diagrama Entidad-Relación (DER) (40)
* Principales Pantallas de la Aplicación (40)
* Arquitectura del Sistema (45)


* SOBRE LAS ITERACIONES (47)
* SOBRE LOS ENTREGABLES (49)
* PRESENTACIÓN VISUAL PARA APROBAR FINAL (50)

---

## INTRODUCCIÓN

En el presente documento se detalla el análisis, diseño y especificación para el desarrollo del sistema PrestaMeDios, concebido para el Laboratorio de Medios Audiovisuales del Instituto de Cultura, Sociedad y Estado (ICSE) de la Universidad Nacional de Tierra del Fuego, Antártida e Islas del Atlántico Sur (UNTDF), abarcando sus sedes de Ushuaia y Rio Grande. Este sistema buscará simplificar y acelerar la gestión de recursos y bienes tecnológicos como préstamos de cámaras y computadoras o reservas de Laboratorios para edición.

### Problema a resolver

Actualmente, el Laboratorio de Medios Audiovisuales gestiona las solicitudes de préstamo de equipamiento técnico, computadoras portátiles y las reservas del aula-estudio e islas de edición mediante correos electrónicos y formularios de Google.

Se identificaron falencias operativas y de usabilidad. Existe una ausencia total de visibilidad sobre el stock e inventario en tiempo real; los estudiantes completan sus solicitudes a ciegas sin conocer si los insumos están efectivamente disponibles para las fechas requeridas. A esto se le suma un flujo de aprobación asincrónico y manual que requiere que se reenvíen correos a los docentes para validar las solicitudes.

### Descripción del proyecto

El proyecto PrestaMeDios consiste en una plataforma integral de software orientada a digitalizar, centralizar y optimizar todos los procesos del Laboratorio de Medios Audiovisuales.

La solución permitirá a estudiantes y docentes:

* Consultar disponibilidad en tiempo real antes de solicitar un préstamo.
* Programar reservas y turnos para el aula-estudio e islas de edición usando un calendario interactivo.
* Acceder a información institucional y recibir notificaciones sobre cursos, talleres y novedades respecto al Laboratorio.

### Motivación

Nuestra motivación principal radica en desarrollar e implementar un producto de software con aplicación e impacto real en la comunidad de la UNTDF. Al desarrollarse dentro del ámbito académico de la sede, se cuenta con la cercanía diaria con los usuarios finales y administradores del laboratorio, lo que facilita un ciclo continuo de retroalimentación, validación directa de requerimientos y ajuste permanente del sistema.

**Referente (Cliente):** Natalia Ader

---

## ESPECIFICACIÓN DE REQUERIMIENTOS

### Introducción y ámbito del sistema

#### Identificación y nombre del sistema

PrestaMeDios será una plataforma integradora de gestión de bienes, herramientas, espacios físicos y control y solicitud de préstamos de equipamiento técnico y tecnológico para el Laboratorio de Medios Audiovisuales, dependiente del Instituto de Cultura, Sociedad y Estado (ICSE) de la Universidad Nacional de Tierra del Fuego, Antártida e Islas del Atlántico Sur (UNTDF).

#### Contexto y problemática actual

En la actualidad, el Laboratorio de Medios Audiovisuales de la UNTDF coordina sus actividades y recursos a través de dos sedes académicas: la sede Ushuaia (Yrigoyen 879) y la sede Río Grande (Thorne 302). En ambas instalaciones se administran recursos pedagógicos, que van desde equipamiento de rodaje (cámaras, trípodes, micrófonos, sistemas de iluminación) y computadoras portátiles, a infraestructuras como el Aula-Estudio para puestas en escena e Isla de Edición.

El mecanismo operativo vigente para gestionar estos recursos presenta deficiencias organizativas y limitaciones operativas:

* **Falta de visibilidad de inventario y disponibilidad:** Todas las reservas se realizan mediante formularios y correos electrónicos. Esto significa un constante intercambio manual de mensajes entre los solicitantes y el personal técnico para consultar si un equipo o turno está libre.
* **Riesgo de solapamientos y pérdidas de tiempo:** Al no existir un calendario sincronizado, se producen duplicaciones de reservas o demoras en la reserva y devolución del equipamiento.

#### ¿Para qué va a servir el sistema?

El objetivo primordial de PrestaMeDios es digitalizar, unificar y automatizar los flujos de préstamos, devoluciones y reservas del Laboratorio de medios. El sistema centraliza todas las operaciones de la institución mediante las funciones fundamentales mencionadas en "Funciones del producto".

#### Destinatarios

El sistema estará destinado a estudiantes, docentes y al personal del Laboratorio de Medios Audiovisuales.

#### Plataformas

PrestaMeDios se concibe como una aplicación web cuya arquitectura posibilitará la expansión futura hacia una aplicación móvil.

### Definiciones, siglas y abreviaturas

* **UNTDF:** Universidad Nacional de Tierra del Fuego, Antártida e Islas del Atlántico Sur.
* **ICSE:** Instituto de Cultura, Sociedad y Estado.
* **CICSE:** Consejo del Instituto de Cultura, Sociedad y Estado.
* **LMA o Laboratorio:** Laboratorio de Medios Audiovisuales.
* **Trabajo de Integración Final (TIF):** Instancia académica de graduación requerida para la obtención del título de grado universitario, pueden solicitar préstamos especiales.
* **Préstamo General:** Solicitud estándar de equipamiento audiovisual (cámaras, sonido, iluminación) para uso fuera del establecimiento por un plazo máximo estipulado de 4 días corridos al administrador.
* **Préstamo Especial:** Préstamo de equipamiento de alta gama o de duración extendida destinado exclusivamente a docentes investigadores o estudiantes en etapa de TIF, el cual requiere aprobación jerárquica del ICSE.
* **Préstamo de Notebooks:** Cesión temporal de computadoras portátiles institucionales por un plazo reglamentario de hasta 15 días corridos, sujeto a renovación según disponibilidad.
* **Aula-Estudio:** Espacio físico e infraestructura del laboratorio acondicionado acústica y técnicamente para grabaciones de sonido, puestas en escena, iluminación y rodajes de estudio.
* **Isla de Edición:** Estación de trabajo informática para montaje audiovisual.
* **ERS:** Especificación de Requisitos Software.

### Referencias

* International Scrum Institute: The Scrum Framework. International Scrum Institute (2020).
* Especificación de Requisitos según el estándar de IEEE 830. Institute of Electrical and Electronics Engineers (2008).
* Resolución CICSE N° 056/2023: Reglamento del Laboratorio de Medios Audiovisuales. Ushuaia (2023). Se adjunta en pdf.
* Ader, N.: Primera entrevista y relevamiento de requerimientos para el sistema PrestaMeDios. Ushuaia (27/08/2026).
* Ader, N.: Segunda entrevista y relevamiento de requerimientos para el sistema PrestaMeDios. Ushuaia (04/09/2026).
* Ader, N.: Tercera entrevista, demostración del Sprint 1 y validación de reglas de negocio del sistema PrestaMeDios. Ushuaia (16/10/2026).
* Ader, N.: Cuarta entrevista y recorrido funcional del sistema PrestaMeDios. Ushuaia (10/11/2026).

### Descripción general

#### Funciones del producto

* **Gestión de Préstamos Generales de Equipamiento:** Permite a los estudiantes y docentes de la Licenciatura en Medios Audiovisuales consultar el catálogo de insumos y equipos con su estado en tiempo real, solicitar préstamos bajo el límite reglamentario de permanencia máxima fuera del establecimiento (hasta 4 días corridos) y registrar la entrega/recepción en el Laboratorio.
* **Visualización Docente Automatizada:** Automatiza el circuito de visualización mediante el cual el sistema reenvía la solicitud del alumno al docente de la materia correspondiente para que pueda ver las solicitudes de préstamos activos y pendientes de los estudiantes de su asignatura.
* **Gestión de Préstamos Especiales (Alta Gama y TIF):** Canaliza las solicitudes de equipamiento avanzado orientadas a docentes investigadores y a estudiantes en etapa de elaboración de sus Trabajos de Integración Final (TIF), las cuales exigen una aprobación jerárquica directa por parte de las autoridades del ICSE.
* **Gestión de Computadoras Portátiles:** Administra el inventario de laptops institucionales disponibles para toda la comunidad académica del ICSE, permitiendo préstamos por un plazo de hasta 15 días de corrido, con posibilidad de renovación sujeta a disponibilidad.
* **Reserva de Espacios Técnicos:** Los usuarios reservan franjas horarias específicas para el Aula-Estudio (grabaciones y puestas en escena) y la Isla de Edición (postproducción audiovisual).
* **Calendario digital:** Cada proceso de préstamo involucra el despliegue del calendario en el que aparecerán los días en los que el equipo o infraestructura estará reservado o disponible.
* **Comunicación:** Se enviarán novedades institucionales, normativas, avisos varios y cualquier comunicación pertinente a los usuarios.

#### Características de los usuarios

**Contacto con los usuarios:**
Al tratarse de un desarrollo para la universidad, el equipo de PrestaMeDios tiene contacto directo y continuo con los usuarios clave del sistema. Lo que permite realizar entrevistas, pruebas y validaciones funcionales directamente con el personal del Laboratorio.

**Nivel de conocimiento técnico:**
Los estudiantes y docentes cuentan con un nivel de conocimiento digital medio en el manejo de páginas y aplicaciones web. La interfaz priorizará la simplicidad, accesibilidad y navegación intuitiva.
El personal del Laboratorio tiene un perfil de usuario de conocimiento digital avanzado a la navegación por plataformas web institucionales.

**Tipos de usuario:**
El sistema tiene 3 perfiles de usuarios, cada uno con roles y responsabilidades propias:

* **Estudiante:** Consulta los elementos disponibles para reserva, solicita préstamos generales y/o especiales, préstamos de computadoras y reserva el Aula-Estudio y la Isla de Edición y recibe notificaciones.
* **Docente:** Visualiza las solicitudes de préstamos iniciadas por los alumnos de su asignatura y puede hacer comentarios, solicita recursos técnicos e instalaciones para dictar clases y equipamiento de alta gama para TIF e investigación.
* **Personal del Laboratorio (Superadministrador y Administradores Locales):** Gestión general del inventario (altas, bajas, modificaciones y registro de estado), control de entrega y recepción física del equipamiento o infraestructura, administración de turnos y disponibilidad de espacios físicos y publicación de avisos institucionales, cursos, o cualquier notificación pertinente.

#### Restricciones

Las siguientes restricciones delimitan el alcance de PrestaMeDios, establecen los límites operacionales, normativos y de infraestructura que el software debe cumplir.

* **Diferenciación entre sedes:** El sistema debe diferenciar de manera estricta el inventario y espacios entre la sede Ushuaia y la sede Río Grande. No permitirá solicitar, reservar ni retirar bienes físicos de una sede desde la otra.
* **Ocultamiento del historial de préstamos:** Ningún usuario estudiante podrá visualizar el historial de préstamos, solicitudes activas ni la identidad de otros solicitantes. Cada usuario tendrá visibilidad únicamente sobre sus propios movimientos, excepto los usuarios administradores que tienen acceso total al historial de préstamos y los docentes que tienen acceso a los préstamos solicitados para su asignatura.
* **Tiempos límites de préstamo:** Para cada tipo de solicitud, el sistema no permitirá registrar solicitudes que excedan los plazos máximos y mínimos fijados por el Laboratorio de Medios (24 horas).
* **Horarios fijos:** El sistema no gestiona automáticamente reservas por fuera del horario de atención de cada sede. Las reservas del Aula-Estudio y de la Isla de Edición en las sedes de Ushuaia y Río Grande estarán acotadas al horario de atención de su sede, que se configura desde el panel de parámetros (GLO-03) y por defecto es de 9:00 a 16:00 hs. Esta restricción garantiza la presencia obligatoria de un docente o no-docente a cargo de la supervisión física.

#### Suposiciones y Dependencias

Debido a que las operaciones del laboratorio requieren la intervención directa del personal, no resulta factible implementar la devolución automatizada de insumos mediante lockers con candados inteligentes.

#### Requisitos futuros

* **Reserva de Isla de Digitalización de Archivos Físicos:** El subsistema de reserva de espacios incorporará en su catálogo interactivo un nuevo espacio físico denominado "Isla de Digitalización de Archivos Físicos". Permitirá a los usuarios agendar bloques horarios específicos para utilizar el equipamiento de recuperación de material de archivo (reproductoras analógicas de formatos VHS, S-VHS, Beta y Hi8).
* **Historial de reparaciones y estadísticas de fallas:** Cada unidad física registrará sus reparaciones (fecha, falla, arreglo realizado y si fue interno o externo; por ejemplo, el recambio de filamentos de un artefacto de iluminación o la costura de un difusor 5 en 1). Un módulo de estadísticas analizará el historial de fallas y roturas del inventario para detectar las unidades que vuelven a fallar por la misma causa y decidir si conviene enviarlas a mantenimiento externo o darlas de baja. Se diferencia de las observaciones que se registran en cada devolución (PRE-13): agrega el ciclo de reparación y el análisis agregado.

### Requisitos específicos

#### Subsistema 1: Gestión de Usuarios y sus Historiales

**Módulo 1: Información de la Cuenta del Usuario**

* **USR-01 - Registro e inicio de sesión:** El sistema permitirá a estudiantes, docentes y administradores registrarse e iniciar sesión, determinando sus permisos y vistas en base a su rol específico.
* **USR-02 - Recuperación de contraseña:** Si el usuario olvida su clave, debe tener una opción en la pantalla de login para restablecerla mediante un correo electrónico. Para no revelar qué correos están registrados, el sistema responde siempre con el mismo mensaje, exista o no la cuenta. El enlace enviado es de un solo uso y tiene una vigencia limitada.
* **USR-03 - Actualización de datos de contacto:** El estudiante y el docente podrán mantener actualizados su teléfono, correo y foto en su perfil. Los demás datos estarán bloqueados para su edición.
* **USR-04 - Gestión de usuarios y accesos:** El Superadministrador tendrá acceso a un directorio general de todos los usuarios (estudiantes, docentes y administradores locales). Contará con permisos para editar perfiles, dar de baja o alta usuarios y buscar perfiles mediante filtros por rol y sede.
* **USR-05 - Registro con validación manual:** El sistema permitirá a los nuevos usuarios completar un formulario de registro con los siguientes datos obligatorios: nombre, apellido, DNI (numérico, de 7 a 8 dígitos), teléfono, correo electrónico y sede. La contraseña debe combinar letras y números. Las cuentas creadas ingresarán en estado "Pendiente en aprobación". El Superadministrador podrá validar, editar o dar de baja perfiles de ambas sedes, mientras que los Administradores Locales sólo tendrán jurisdicción para accionar sobre las cuentas que pertenezcan a su sede asignada.

**Módulo 2: Historial del Usuario**

* **USR-06 - Panel de solicitudes:** El usuario podrá visualizar el estado de sus peticiones (Pendientes / Aprobadas / Rechazadas), ver las fechas límite de devolución y cancelar solicitudes en curso.
* **USR-07 - Historial de actividad:** El sistema mantendrá un registro accesible para el estudiante o docente donde podrá consultar todos sus equipos utilizados o aulas reservadas previamente.
* **USR-08 - Logs de auditoría global:** El administrador tendrá acceso a un registro global sobre las reservas de equipamientos y aulas para auditar los movimientos del sistema.
* **USR-09 - Llamados de atención, faltas y suspensiones:** El administrador podrá registrar en el perfil de un estudiante o de un docente llamados de atención por faltas leves (por ejemplo, retrasos o equipos devueltos en mal estado), con un motivo obligatorio. Los llamados se acumulan en un historial: una cantidad configurable de llamados (tres, por defecto) se convierte en una falta. No retirar un equipo a tiempo también es motivo de llamado de atención. Romper o perder un equipo se registra directamente como falta, y el administrador puede anularla si la cargó por error. Las faltas se reinician con cada año calendario. Con una falta, el administrador evalúa si suspende la cuenta. Al llegar a una cantidad configurable de faltas (dos, por defecto), el sistema suspende la cuenta en forma automática. La suspensión dura un tiempo fijo configurable (30 días, por defecto), y el administrador puede levantarla antes. Cada llamado de atención o sanción se notifica a la persona por correo electrónico. El perfil muestra un indicador visual del estado disciplinario (por ejemplo, verde, amarillo o rojo), que el docente sólo puede consultar, y sólo de los alumnos, mediante un indicador emergente (tooltip) sobre el perfil del alumno. Las cuentas suspendidas o dadas de baja conservan su historial.

#### Subsistema 2: Préstamos de Equipamiento y Computadoras

**Módulo 1: Catálogo y Búsqueda de Recursos**

* **PRE-01 - Visualización del inventario:** Catálogo interactivo para estudiantes y docentes. Mostrará la descripción técnica, el manual/reglas de cuidado, un botón de video instructivo y un mini-calendario de disponibilidad. El estado se calculará dinámicamente mediante la disponibilidad en la base de datos.
* **PRE-02 - Búsqueda con filtros:** Implementación de una barra de búsqueda y filtros por categoría y por Sede (Ushuaia / Río Grande).

**Módulo 2: Solicitud y Reserva de Ítems**

* **PRE-03 - Modalidades de solicitud (individual y carrito):** El sistema permitirá generar reservas de dos formas: de manera directa por un único ítem ("forma simple" desde el catálogo) o agrupando múltiples elementos a través del carrito. En ambos casos, el sistema disparará un único formulario unificado para generar la "Orden de Pedido". En dicho formulario, el estudiante deberá indicar obligatoriamente la Asignatura para la cual requiere el préstamo y aceptar una casilla de Términos y Condiciones antes de procesar el pedido. Estas solicitudes irán directo al Administrador.
* **PRE-04 - Validación de formularios:** El sistema marcará en rojo las casillas obligatorias faltantes. ej materia, bloqueando el envío si el campo está incompleto.
* **PRE-05 - Solicitudes especiales:** El administrador marca en el inventario qué equipos son de "Alta Gama" (especiales). Estos equipos podrán mezclarse en el carrito con equipos comunes. El sistema permitirá agrupar múltiples equipos de Alta Gama en un formulario común donde el estudiante o el docente deberá adjuntar obligatoriamente, en formato PDF, la resolución del Consejo (CICSE/ICSE) que avala el préstamo. Esta solicitud irá directo al Administrador, que verifica la resolución antes de aprobarla.
* **PRE-06 - Selección de fechas y franjas horarias:** Al solicitar un recurso, el usuario deberá seleccionar mediante un calendario la fecha de retiro y devolución, incluyendo obligatoriamente la hora de retiro y hora de devolución estimadas. Estos selectores de hora estarán restringidos a la franja operativa del laboratorio. El retiro y la devolución se hacen sólo en días hábiles de la sede: quedan fuera los fines de semana, los feriados, los asuetos y los cierres cargados en el panel (GLO-03).
* **PRE-07 - Límite de reserva temporal:** El sistema restringirá las fechas seleccionables en el calendario de préstamos, permitiendo un límite máximo de 4 días por solicitud para los estudiantes.
* **PRE-08 - Cancelación automática:** Si un estudiante no se presenta a retirar un equipo reservado dentro de un margen de tolerancia predefinido (ej. 2 horas tras el inicio del turno), el sistema cancelará la reserva automáticamente, liberando el ítem para otros usuarios.
* **PRE-09 - Solicitudes de docentes:** El sistema habilitará a los docentes a generar solicitudes de equipamiento para uso de cátedra. Estas peticiones ingresarán directamente a la bandeja del Administrador para su validación.
* **PRE-10 - Aprobación o Rechazo de Solicitudes de Préstamos de Ítems:** El Administrador confirma la aprobación o rechazo de la solicitud de Ítems. La confirmación de las reservas no son automáticas, se confirman manualmente por el Administrador.

**Módulo 3: Operaciones de Pañol y Control de Stock**

* **PRE-11 - Renovación de computadoras:** La renovación de préstamos de notebooks se realizará exclusivamente de manera presencial: el estudiante presenta la notebook en el mostrador para que el administrador constate su estado, y emite desde la aplicación una nueva solicitud de renovación. La renovación no extiende el préstamo vigente: se tramita como una solicitud nueva, para verificar la disponibilidad y dar oportunidad a otros solicitantes, y el administrador la aprueba o la rechaza.
* **PRE-12 - Gestión de inventario (stock):** El Administrador contará con una vista tipo tabla interactiva filtrable por Sede. Las columnas incluirán flechas de ordenamiento (ascendente/descendente) y mostrarán: Nombre, Categoría, Locker, Tipo (Especial/Común) y unidades disponibles. Permitirá desplegar los ítems para visualizar las unidades físicas individuales (ej. CAM-S-01) y su historial de usuarios. Los lockers de cada sede se numeran desde el 1; hoy son 7 y la cantidad se puede ampliar desde el panel de parámetros (GLO-03).
* **PRE-13 - Registro de entrega y devolución:** El Administrador contará con una función en el mostrador para confirmar la entrega física del recurso (cambiando automáticamente su estado a "En Uso") y registrar su retorno (cambiando el estado a "Disponible"). El sistema alertará visualmente en rojo los préstamos demorados. Al momento de registrar esta devolución, el sistema habilitará un campo de texto para añadir observaciones sobre el estado físico del recurso, las cuales quedarán guardadas en el historial particular de esa unidad.
* **PRE-14 - Bloqueo por mantenimiento:** El administrador podrá cambiar manualmente el estado de una unidad física a "En Mantenimiento" o "Fuera de Servicio", ajustando el stock lógico y bloqueando su reserva. "En Mantenimiento" es temporal. La baja ("Fuera de Servicio") es definitiva: pide una confirmación expresa, no se puede revertir y la unidad se conserva en el sistema para no perder su historial.
* **PRE-15 - Historial de solicitudes y bandeja centralizada:** Panel operativo central para el administrador con el listado global de todas las órdenes. La bandeja filtrará automáticamente los trámites pendientes según la jurisdicción del usuario (limitado a su sede para administradores locales, o con vista consolidada para el Superadministrador).
* **PRE-16 - Calendario maestro de operaciones:** Vista global de monitoreo para el Administrador que mostrará todos los recursos físicos agrupados por estado ("En Uso" y "En Reserva") para organizar la logística diaria.
* **PRE-17 - Resolución de conflictos:** Si la reducción de stock físico (por rotura) genera un conflicto con reservas futuras aprobadas, el Administrador podrá ejecutar una "Cancelación Forzada". El sistema exigirá ingresar un motivo obligatorio y enviará una alerta al usuario.
* **PRE-18 - Modificación horaria en aprobación:** Al momento de evaluar una solicitud pendiente, el Administrador tendrá la facultad de editar la hora de retiro y/o devolución sugerida por el usuario antes de cambiar el estado a "Aprobada", con el fin de optimizar la logística del mostrador y evitar cuellos de botella.
* **PRE-19 - Alta de nuevo equipamiento:** Al registrar equipos, el sistema asignará la sede automáticamente para administradores locales. Los administradores con acceso global deberán seleccionar obligatoriamente el destino (Ushuaia o Río Grande).

**Módulo 4: Validación y Monitoreo Docente**

* **PRE-20 - Panel de validación docente:** Las solicitudes de estudiantes vinculadas a una asignatura aparecerán en una vista exclusiva para el docente a cargo. Este rol solo tendrá permisos de lectura/observación, no de aprobación.

#### Subsistema 3: Reserva de Espacios

**Módulo 1: Gestión de Turnos de Espacios (Isla de Edición y Aula-Estudio)**

* **RES-01 - Calendario interactivo:** El sistema proveerá un calendario visible para mostrar los bloques horarios y la disponibilidad operativa de los espacios físicos del laboratorio (Isla de Edición y Aula-Estudio).
* **RES-02 - Asignación de turnos:** El sistema permitirá al estudiante o docente enviar una solicitud para reservar un bloque horario, registrando el trámite en estado "Pendiente". El sistema admitirá múltiples solicitudes concurrentes para una misma franja horaria, delegando el bloqueo definitivo del recurso y la actualización del estado a "Ocupado" a la posterior aprobación manual del Administrador.
* **RES-03 - Cancelación de reserva:** El usuario podrá anular, a través de su panel, una reserva de espacio pendiente o aprobada cuyo turno todavía no haya comenzado. La franja se libera de inmediato para el resto de los usuarios.
* **RES-04 - Bloqueo administrativo de espacios:** El administrador tendrá permisos para inhabilitar la disponibilidad de las Islas de Edición seleccionando días completos (por mantenimiento o feriados) o franjas horarias específicas, impidiendo que los usuarios generen nuevas reservas en esos periodos bloqueados.
* **RES-05 - Aprobación o Rechazo de Solicitudes de Reservas de Espacios:** La confirmación de las reservas de espacios físicos no es automática. El Administrador Local o el Superadministrador evaluarán las peticiones y confirmarán la aprobación o rechazo de la solicitud de manera manual. En caso de registrarse solicitudes concurrentes para un mismo bloque horario, la aprobación de una de ellas adjudicará el espacio al usuario seleccionado y descartará las peticiones superpuestas.

#### Subsistema 4: Novedades y Notificaciones

**Módulo 1: Tablón Informativo y Comunicados**

* **NOV-01 - Portal estático:** El sistema debe contar con una sección donde se publiquen de forma estática las normativas, horarios y datos institucionales del laboratorio.
* **NOV-02 - Gestión de novedades y comunicados:** El sistema proveerá una interfaz para publicar comunicados. Incorporará la capacidad de segmentar los avisos: un administrador local publicará novedades visibles solo para los estudiantes y docentes de su sede, mientras que el Superadministrador podrá emitir comunicados globales para ambas.

**Módulo 2: Centro de Notificaciones**

* **NOV-03 - Alertas de devolución:** El sistema enviará automáticamente una notificación al usuario 24 horas antes del vencimiento de su préstamo, y emitirá alertas si se excede la fecha.
* **NOV-04 - Notificaciones internas:** El sistema incluirá un indicador visual (campanita) para avisar cambios de estado en solicitudes. Emitirá una alerta crítica inmediata si el Administrador cancela una reserva por fuerza mayor, o si aprueba una solicitud modificando el horario original propuesto por el usuario, detallando la nueva franja horaria asignada.

#### Subsistema 5: Configuración Global y Entorno

**Módulo 1: Filtros Operativos y Geográficos**

* **GLO-01 - Filtro geográfico por sede y jerarquía de administración:** El sistema diferenciará el nivel de acceso geográfico en los perfiles. Los estudiantes, docentes y Administradores Locales operarán bajo una restricción estricta de sede (Ushuaia o Río Grande), visualizando, aprobando y gestionando únicamente los recursos y solicitudes correspondientes a su locación. Se incorpora el rol de "Superadministrador", el cual poseerá privilegios globales para visualizar, filtrar e intervenir en las bandejas de validación, inventarios y calendarios de ambas sedes (de forma individual o combinada). Al momento de crear una cuenta de administrador, el sistema requerirá asignar obligatoriamente su alcance: "Ushuaia", "Río Grande" o "Ambas sedes". El Superadministrador podrá delegar temporalmente su rol en un Administrador Local (por ejemplo, durante sus vacaciones). Al delegar fija la duración (hasta 90 días, configurable), y puede revocar la delegación antes de que venza; al vencer o ser revocada, el Administrador Local vuelve a su alcance de sede.
* **GLO-02 - Restricción de horarios operativos:** El sistema bloqueará en el calendario los días y horarios en los que el laboratorio de cada sede se encuentre cerrado, según el horario de atención de esa sede (GLO-03), impidiendo realizar reservas en esos periodos.

**Módulo 2: Panel de Control del Administrador**

* **GLO-03 - Panel de parámetros:** El sistema provee una interfaz para el administrador que le permite modificar variables operativas sin necesidad de alterar el código. Entre ellas: el horario de atención de cada sede (por ejemplo, de 9:00 a 16:00 en Ushuaia y de 10:00 a 17:00 en Río Grande), la anticipación mínima de las solicitudes (24 horas), los plazos máximos de préstamo (4 días corridos en general y 15 para notebooks), la tolerancia para el retiro, el aviso de vencimiento (24 horas), la ventana máxima de reserva a futuro (120 días), el correo de contacto del laboratorio y las cantidades de las sanciones de USR-09 (llamados por falta, faltas para la suspensión automática y duración de la suspensión). El Administrador Local puede cambiar el horario de su propia sede. El panel incluye además el calendario de días no hábiles: los feriados y asuetos del año, que carga el Superadministrador, y los cierres de cada sede, que carga también su Administrador Local.
* **GLO-04 - Gestión dinámica del calendario:** El administrador dispondrá de un control interactivo para inhabilitar manualmente un rango de fechas ante imprevistos, opcionalmente limitado a una franja horaria, con un motivo obligatorio. El bloqueo impide generar nuevas reservas en ese período, y el motivo se muestra al pasar el mouse sobre el día bloqueado. El administrador puede revertir el bloqueo si la situación se normaliza.
* **GLO-05 - Anotaciones privadas e internas:** El administrador dispondrá de un panel de notas privadas con título, contenido y etiquetas. Las notas podrán configurarse como personales o compartirse globalmente con los demás administradores mediante tags institucionales.

**Módulo 3: Preferencias de Interfaz**

* **GLO-06 - Accesibilidad y preferencias de interfaz:** El sistema integrará controles de navegación global que permitirán al usuario alternar entre un tema claro y oscuro, y colapsar el menú lateral.

#### Subsistema 6: Integración de IA (límite de alcance)

**Módulo 1: Interfaz y Consultas en Lenguaje Natural**

* **IA-01 - Interfaz del asistente:** El sistema integrará un botón de acceso rápido en la interfaz principal para desplegar el asistente virtual.
* **IA-02 - Consulta de disponibilidad (Lectura):** El chatbot deberá tener acceso de lectura, mediante la API REST del sistema y con la sesión del usuario, para responder consultas en lenguaje natural sobre el stock y las fechas disponibles de los equipos y aulas. No accede de forma directa a la base de datos (ver Arquitectura, Agente MCP).
* **IA-03 - Procesamiento conversacional de reservas:** El chatbot permitirá al usuario interactuar mediante lenguaje natural para consultar la disponibilidad del catálogo, y ejecutar reservas guiadas directamente en el sistema utilizando la sesión activa del usuario.

---

## CRONOGRAMA DE TRABAJO

### Visión general

| Actividad / Semana | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Def. del tema del trabajo | ◉ | ◉ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Especif. requerimientos |  | ◉ | ◉ | ◉ |  |  |  |  |  |  |  |  |  |  |  |  |
| Def. de metodología |  |  | ◉ | ◉ | ◉ |  |  |  |  |  |  |  |  |  |  |  |
| Análisis y diseño |  |  |  |  | ◉ | ◉ | ◉ | ◉ | ◉ | ◉ | ◉ | ◉ |  |  |  |  |
| Desarrollo y codificación |  |  |  |  |  |  |  | ◉ | ◉ | ◉ | ◉ | ◉ | ◉ | ◉ | ◉ |  |
| Validación |  |  |  |  |  |  |  |  |  | ◉ |  |  |  | ◉ | ◉ |  |
| Entrega |  | ◉ |  | ◉ | ◉ |  |  |  |  | ◉ |  | ◉ |  |  |  | ◉ |

### Cronograma por requerimientos

Leyenda: ◉ = trabajo realizado en esa semana (especificación, diseño, código o validación); una fila sin marcas en las semanas recientes es trabajo pendiente (no empezado). Los requerimientos se agrupan por módulo y por spec para que la tabla se pueda leer; cada fila cita los requisitos que cubre. Estado al 19/11/2026 (semana 16).

| Requerimiento / Semana | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Perfil 1** · USR-01, USR-04, USR-05, GLO-01 (registro, login, roles y alcance de sede; SPEC-01 y SPEC-02) |  |  |  |  |  |  |  | ◉ |  | ◉ | ◉ |  |  |  |  |  |
| **Perfil 1** · USR-02, USR-03 (recuperación de contraseña, correo, foto y renovación de sesión; SPEC-03) |  |  |  |  |  |  |  |  |  |  |  |  |  | ◉ | ◉ |  |
| **Perfil 1** · GLO-03 y USR-05 (horario y correo por sede, teléfono obligatorio; SPEC-09) |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ◉ | ◉ |
| **Perfil 1** · GLO-06 (consistencia visual, tema claro/oscuro; SPEC-10) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ◉ |
| **Perfil 1** · USR-06…09, GLO-05 y delegación temporal (GLO-01) |  |  |  |  |  |  |  |  |  |  |  |  |  | ◉ |  |  |
| **Perfil 2** · PRE-01, PRE-02, PRE-12, PRE-14, PRE-19 (catálogo, stock, estados; SPEC-04 Fases A y B) |  |  |  |  |  |  |  |  |  | ◉ | ◉ | ◉ |  | ◉ | ◉ |  |
| **Perfil 2** · PRE-17, parte de `inventory`, y Fase C de SPEC-04 (historial por unidad, reservas afectadas) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Perfil 3** · PRE-03…PRE-07, PRE-09, PRE-10, PRE-15, PRE-18 (solicitud, validación y bandeja; SPEC-05 Fases 1 y 2) |  |  |  |  |  |  |  |  |  |  | ◉ |  |  | ◉ | ◉ |  |
| **Perfil 3** · PRE-08, PRE-11, PRE-13, PRE-16, PRE-17, PRE-20 (mostrador, cancelación forzada, renovación, calendario maestro, panel docente; SPEC-05 Fases 3 a 5) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Perfil 4** · RES-01…RES-05, GLO-02, GLO-04 (calendario, turnos, bloqueos; SPEC-08) |  |  |  |  |  |  |  |  |  | ◉ | ◉ |  |  |  | ◉ |  |
| **Perfil 5** · NOV-01, NOV-02 (portal y comunicados; SPEC-06 Fase A) |  |  |  |  |  |  |  |  |  |  |  |  |  | ◉ | ◉ | ◉ |
| **Perfil 5** · NOV-03, NOV-04 (alertas y campanita; SPEC-06 Fases B y C) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Perfil 5** · IA-01…IA-03 (asistente; SPEC-07 reservado) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Transversal** · integración a `staging`, demos y entregas |  |  |  |  |  |  |  |  |  | ◉ | ◉ |  |  |  | ◉ |  |

**Notas y supuestos del cronograma (reconstruido el 19/11/2026):**

* **Semana 1 = lunes 03/08/2026 (confirmado por el equipo el 19/11/2026).** Con esa fecha, la primera entrevista con la referente (27/08) cae en la semana 4, la segunda (04/09) en la 5, las reuniones de roles (18 al 21/09) en la 8, la entrega parcial del 09/10 en la semana 10 (coincide con "Validación" y "Entrega" de la *Visión general*), la demo ante la cátedra del 12/11 en la semana 15 y la semana 16 es del 16 al 22/11. La semana 7 empieza el 14/09 y la 10, el 05/10 (primer commit del backend).
* **Fuentes de las fechas:** historial de `git` de los tres repositorios (primer commit del backend y del frontend el 05/10/2026, del repo de documentación el 27/10/2026), fechas de merge de los PR de GitHub, fechas de aprobación e implementación de cada spec (`specs/NN-*/spec.md`) y bitácora de `MEMORY.md`. Las tareas de ClickUp se cargaron el 19/11/2026 a partir de esas mismas fuentes: no se llevaban al día durante el desarrollo.
* **Las semanas 1 a 7 no tienen filas por requerimiento** porque en ese período sólo se hicieron la definición del tema, las entrevistas y el relevamiento (ver la tabla de *Visión general*); no hubo trabajo separable por requisito, salvo la definición de roles y de alcance por sede (semana 8).
* **Las filas sin marcas en las semanas 14 a 16 son trabajo pendiente** (USR-06…09, GLO-05, delegación temporal, Fase C de `inventory`, Fases 3 a 5 de `loans`, Fases B y C de `notifications`, SPEC-07 del asistente; tomados de `MEMORY.md`). Quedan fuera de las 16 semanas previstas y no tienen fecha comprometida: la fecha del final no está confirmada. La fila de USR-06…09, GLO-05 y la delegación temporal tiene marca en la semana 14 sólo por el análisis: el 02/11/2026 se registraron en ADR-022 las reglas de la tercera entrevista (llamados de atención, faltas y suspensión, delegación temporal); no tiene spec ni código.
* **PRE-17 (resolución de conflictos) se reparte entre dos perfiles:** el Perfil 2 detecta las reservas afectadas por una baja de stock (`reservas_afectadas`, Fase C de SPEC-04) y el Perfil 3 hace la cancelación forzada con motivo (CU-L06, Fase 3 de SPEC-05). `AGENTS.md` §3 lo asigna al Perfil 3. La lectura que usa el Perfil 2, `reservas_futuras_de_unidad` (T2.11), ya está en `develop` y cuenta dentro de la Fase 2 de `loans`.
* Varios specs (SPEC-03, 05, 06, 08, 09 y 10) se redactaron entre las semanas 14 y 16, después de los primeros commits del módulo, así que "Análisis y diseño" y "Desarrollo" se solapan más de lo previsto en la *Visión general*.
* Cobertura de **PRE-08, PRE-09 y PRE-20** sin verificar contra el código: se agruparon según lo que informa `MEMORY.md` al 18/11/2026 (Fases 1 y 2 de `loans` salvo notificaciones).

---

## METODOLOGÍA DE DESARROLLO

### Resumen de la metodología elegida

El desarrollo de PrestaMeDios se regirá bajo un marco de trabajo Ágil basado fuertemente en los principios de Scrum, adaptado para un entorno académico. Esta metodología iterativa e incremental permite la entrega de software funcional en ciclos cortos (Sprints), garantizando la flexibilidad ante los cambios en los requerimientos del cliente (el Laboratorio de Medios Audiovisuales) y priorizando la funcionalidad sobre la documentación exhaustiva.

### Adecuación de la metodología

Dado que el equipo consta de 5 integrantes y un plazo limitado de 16 semanas, Scrum resulta ideal. La gestión de los entregables se orquestará utilizando ClickUp, mediante flujos de trabajo personalizados con estados como Backlog, En Desarrollo, Code Review y QA. Las ceremonias de Scrum (Planning y Reviews) se alinearán con las entregas parciales exigidas por la cátedra, garantizando demos funcionales progresivas al 40% y 80% del avance del software.

**Cómo nos adaptamos (19/11/2026).** En la práctica, el flujo real fue más cercano a Spec-Driven Development con pull requests que a un Scrum con tablero: cada perfil escribió o aprobó un spec (`specs/NN-*`), lo implementó en una rama `feat/…` hacia `develop` y lo integró por PR con revisión del Perfil 1; las decisiones y la deuda técnica se registraron en `MEMORY.md`. Las ceremonias coincidieron con las entregas de la cátedra (demo parcial del 09/10 y demo del 12/11) y con las entrevistas con la referente, que hicieron de Sprint Review. ClickUp se usó poco durante el desarrollo: la lista "Cronograma y Entregables" sólo tenía las tareas de sprint y de perfil, y el detalle por requerimiento se cargó recién el 19/11/2026, reconstruido desde `git` y los PR. Ese desfase es la principal desviación respecto de lo prometido en esta sección y se corrige de aquí en adelante: ClickUp pasa a ser la fuente del cronograma.

#### Error de estimaciones

Comparación entre lo planificado en *Visión general* y lo observado (semana 1 = 03/08/2026, ver notas del cronograma):

| Actividad | Planificado | Observado (al 19/11, semana 16; cobertura, al 24/12) |
| --- | --- | --- |
| Desarrollo y codificación | semanas 8 a 15 | empezó en la semana 10 (05/10), dos semanas después de lo previsto, y sigue abierto en la semana 16; Perfiles 3, 4 y 5 con funciones pendientes |
| Análisis y diseño | semanas 5 a 12 | specs de SPEC-03, 05, 06, 08, 09 y 10 escritos en las semanas 14 a 16, solapados con el código |
| Cobertura funcional | 80 % para el final (exigencia de la cátedra) | 22 de 47 requisitos con pantalla y 10 más sólo con backend (10/11). Al 24/12: 35 de 47 de punta a punta (74 %) en `develop`, y 39 de 47 (83 %) con los PR abiertos |

No hay horas reales registradas en ClickUp (revisado el 28/12/2026), así que no se puede calcular un error de estimación en horas por requerimiento. El error se mide en semanas de calendario: el desarrollo debía terminar en la semana 15 (12/11/2026) y el congelamiento de código está previsto para la semana 28 (14/02/2027), 13 semanas después. Las causas y la replanificación están en `docs/planificacion-mesa-febrero.md` §2. Como aproximación de tiempo real, el cronograma por requerimientos usa las fechas de apertura y merge de los PR.

---

## HERRAMIENTAS UTILIZADAS

* **Lenguaje:**
* Backend: Python.
* Frontend: Javascript, Typescript.


* **Base de datos:** PostgreSQL.
* **Framework de Frontend:** React.
* **Framework de backend:** FastAPI.
* **Control de versiones:** Git, Github.
* **Gestión del proyecto:** ClickUp.
* **Diseño de Prototipos y Diagramación:**
* Figma.
* Diagrams.
* PlantText.


* **Comunicación interna de Grupo:**
* Discord.
* WhatsApp.



---

## ANÁLISIS

### Casos de Uso

#### Subsistema 1: Gestión de Usuarios y sus Historiales

##### Módulo 1: Información de la Cuenta del Usuario

**Caso de uso:** Registro y validación de cuentas (USR-01, USR-05)

* **Actor:** Estudiante, Docente, Administrador
* **Precondiciones:** El usuario no posee una cuenta activa en el sistema.
* **Flujo principal:**
1. El usuario accede a la pantalla de registro y completa el formulario con sus datos obligatorios: nombre, apellido, DNI, teléfono, correo electrónico, sede y contraseña.
2. El usuario envía la solicitud de creación de cuenta. El sistema valida el formato de los datos (DNI numérico de 7 a 8 dígitos, contraseña con letras y números) y marca los campos incorrectos o faltantes antes de aceptar el envío.
3. El sistema registra el perfil en estado "Pendiente en aprobación", asociándolo a la sede elegida, y bloquea el inicio de sesión.
4. El Administrador Local (de la sede correspondiente) o el Superadministrador accede a su bandeja de directorio.
5. El administrador valida los datos de forma manual y aprueba la solicitud.
6. El sistema habilita la cuenta para su uso.


* **Postcondiciones:** El usuario queda registrado y puede iniciar sesión con los permisos de su rol.
* **Flujo alternativo:**
* **Condición:** El administrador detecta que los datos son incorrectos o la identidad no es válida.
* **Acciones:**
1. El administrador selecciona la opción de rechazar la solicitud.
2. El administrador registra obligatoriamente el motivo del rechazo.


* **Respuesta del sistema:** El sistema marca la cuenta en estado "Rechazada" conservando el registro y el motivo para auditoría, e impide el acceso del usuario. El usuario podrá volver a enviar el formulario de registro con el mismo correo electrónico, en cuyo caso la cuenta retorna al estado "Pendiente en aprobación".



**Caso de uso:** Inicio de sesión (USR-01, GLO-01)

* **Actor:** Estudiante, Docente, Administrador
* **Precondiciones:** El usuario posee una cuenta registrada en el sistema.
* **Flujo principal:**
1. El usuario ingresa sus datos de acceso en el formulario correspondiente.
2. El sistema identifica las atribuciones y la sede asociadas a su perfil.
3. El sistema dirige al usuario hacia la interfaz principal de su rol.


* **Postcondiciones:** El usuario inicia sesión correctamente y accede a la interfaz correspondiente a su rol.
* **Flujo alternativo - 01:**
* **Condición:** Las credenciales ingresadas no son válidas.
* **Acciones:**
1. El usuario ingresa credenciales incorrectas.


* **Respuesta del sistema:** El sistema informa que las credenciales ingresadas no son válidas y permite al usuario volver a intentarlo.


* **Flujo alternativo - 02:**
* **Condición:** El usuario no recuerda su contraseña.
* **Acciones:**
1. El usuario selecciona la opción "Olvidé mi contraseña".


* **Respuesta del sistema:** El sistema inicia el caso de uso USR-02 - Recuperación de contraseña.



**Caso de uso:** Recuperación de contraseña (USR-02)

* **Actor:** Estudiante, Docente, Administrador
* **Precondiciones:**
1. El usuario posee una cuenta activa en el sistema.
2. La cuenta tiene una dirección de correo electrónico asociada.


* **Flujo principal:**
1. El sistema solicita la dirección de correo electrónico asociada a la cuenta.
2. El usuario ingresa su dirección de correo electrónico.
3. El sistema informa que, si existe una cuenta activa asociada a esa dirección, recibirá un correo con las instrucciones.
4. El sistema genera un enlace de recuperación de un solo uso y con vigencia limitada.
5. El sistema envía el enlace de recuperación al correo electrónico del usuario.
6. El usuario accede al enlace recibido.
7. El sistema muestra un formulario para establecer una nueva contraseña.
8. El usuario ingresa y confirma su nueva contraseña.
9. El sistema valida la nueva contraseña, actualiza las credenciales de la cuenta y cierra las sesiones abiertas.
10. El sistema informa que la contraseña fue actualizada correctamente.


* **Postcondiciones:**
1. La contraseña del usuario ha sido actualizada.
2. El usuario puede iniciar sesión utilizando la nueva contraseña.


* **Flujo alternativo - 01:**
* **Condición:** Correo electrónico no registrado o cuenta que no está activa (pendiente, rechazada, suspendida o inactiva).
* **Acciones:**
1. El usuario ingresa una dirección de correo electrónico que no está asociada a una cuenta activa.


* **Respuesta del sistema:** El sistema muestra el mismo mensaje que en el paso 3 del flujo principal y no envía ningún correo. Así no revela qué direcciones están registradas.


* **Flujo alternativo - 02:**
* **Condición:** El enlace ya se usó, venció o fue reemplazado por uno más reciente.
* **Acciones:**
1. El usuario accede a un enlace de recuperación que ya no es válido.


* **Respuesta del sistema:** El sistema informa que el enlace no es válido y permite solicitar uno nuevo.


* **Flujo alternativo - 03:**
* **Condición:** Se superó la cantidad de solicitudes permitidas en un período.
* **Acciones:**
1. El usuario solicita la recuperación repetidas veces en poco tiempo.


* **Respuesta del sistema:** El sistema rechaza la solicitud e indica que vuelva a intentarlo más tarde.



**Caso de uso:** Edición de información personal (USR-03)

* **Actor:** Estudiante, Docente
* **Precondiciones:** El usuario ha autenticado su sesión en la plataforma.
* **Flujo principal:**
1. El usuario entra a la sección de ajustes de su cuenta.
2. Modifica sus datos de contacto o imagen personal.
3. El usuario confirma y aplica las modificaciones.


* **Postcondiciones:** La información actualizada queda asentada en la base del sistema.
* **Flujo alternativo:**
* **Condición:** El usuario busca alterar datos no modificables (ej. DNI, Rol).
* **Acciones:**
1. El usuario intenta cambiar atributos protegidos del sistema.


* **Respuesta del sistema:** El sistema bloquea la modificación dejando los campos inhabilitados.



**Caso de uso:** Gestión administrativa de usuarios (USR-04)

* **Actor:** Administrador
* **Precondiciones:** El administrador ha autenticado su sesión en la plataforma.
* **Flujo principal:**
1. El administrador accede al directorio general de usuarios.
2. El sistema despliega únicamente los perfiles de la sede correspondiente (o de ambas si es Superadministrador).
3. Utiliza los filtros por rol y sede para ubicar un perfil específico.
4. Selecciona un perfil y modifica sus atributos o procede a darlo de baja.


* **Postcondiciones:** La información del perfil queda modificada o se remueve del registro del sistema.
* **Flujo alternativo:**
* **Condición:** El perfil a modificar o dar de baja posee restricciones de seguridad.
* **Acciones:**
1. El administrador intenta modificar o dar de baja un usuario protegido.


* **Respuesta del sistema:** El sistema emite un mensaje de error impidiendo la acción.



##### Módulo 2: Historial del Usuario

**Caso de uso:** Gestión del panel de solicitudes (USR-06)

* **Actor:** Estudiante, Docente
* **Precondiciones:** El usuario ha autenticado su sesión y posee reservas previas.
* **Flujo principal:**
1. El usuario entra a su panel general de peticiones.
2. Observa el listado según su estado ("Pendiente", "Aprobada" o "Rechazada") y las fechas límite para la devolución.


* **Postcondiciones:** El usuario conoce la situación actual de sus solicitudes.
* **Flujo alternativo:**
* **Condición:** El usuario requiere dar de baja una petición.
* **Acciones:**
1. El usuario marca una solicitud en curso.
2. Confirma la cancelación del trámite.


* **Respuesta del sistema:** El sistema invalida la solicitud y deja libre el recurso.



**Caso de uso:** Consultas de historial y auditoría (USR-07, USR-08)

* **Actor:** Estudiante, Docente, Administrador
* **Precondiciones:** Existen eventos asentados previamente en la plataforma.
* **Flujo principal:**
1. El usuario accede a la sección de su historial personal.
2. Revisa los elementos utilizados y espacios reservados con anterioridad.


* **Postcondiciones:** El usuario visualiza sus registros históricos dentro de la plataforma.
* **Flujo alternativo:**
* **Condición:** El administrador requiere supervisar la actividad global.
* **Acciones:**
1. El administrador ingresa al panel general de auditoría.


* **Respuesta del sistema:** El sistema expone la totalidad de movimientos, solicitudes y registros para su verificación.



**Caso de uso:** Llamados de atención y sanciones (USR-09)

* **Actor:** Administrador, Docente
* **Precondiciones:** El estudiante o docente cometió una falta leve (por ejemplo, un retraso en la devolución o un equipo devuelto en mal estado) y el administrador tiene jurisdicción sobre su sede.
* **Flujo principal:**
1. El administrador ubica la ficha de la persona o se encuentra en el registro de devoluciones.
2. Registra un llamado de atención con un motivo obligatorio.
3. El sistema agrega el llamado al historial de la persona y le avisa por correo electrónico.
4. Si la persona alcanza la cantidad de llamados configurada (tres, por defecto), el sistema los convierte en una falta y se lo avisa por correo electrónico.
5. El sistema actualiza el indicador visual del estado disciplinario en la ficha.


* **Postcondiciones:** El llamado de atención, y la falta si corresponde, quedan asentados en el historial de la persona.
* **Flujo alternativo - 01:**
* **Condición:** El estudiante o docente acumula una falta.
* **Acciones:**
1. El administrador evalúa el caso y decide suspender la cuenta.


* **Respuesta del sistema:** El sistema suspende la cuenta por el tiempo configurado, impide el inicio de sesión (la persona ve "Tu cuenta está suspendida") y avisa la sanción por correo electrónico.


* **Flujo alternativo - 02:**
* **Condición:** El estudiante o docente alcanza la cantidad de faltas configurada (dos, por defecto).
* **Acciones:**
1. El administrador registra el llamado de atención que completa esa falta.


* **Respuesta del sistema:** El sistema suspende la cuenta en forma automática por el tiempo configurado y avisa la sanción por correo electrónico.


* **Flujo alternativo - 03:**
* **Condición:** El administrador considera que la suspensión debe terminar antes de tiempo.
* **Acciones:**
1. El administrador levanta la suspensión desde la ficha de la persona.


* **Respuesta del sistema:** El sistema reactiva la cuenta y conserva el historial de llamados, faltas y suspensiones.


* **Flujo alternativo - 04:**
* **Condición:** El docente requiere consultar el estado disciplinario de un alumno.
* **Acciones:**
1. El docente coloca el puntero sobre la ficha del usuario.


* **Respuesta del sistema:** El sistema despliega una ventana informativa (tooltip) no editable con el estado disciplinario del alumno.


* **Flujo alternativo - 05:**
* **Condición:** El estudiante o docente rompió o perdió un equipo.
* **Acciones:**
1. El administrador registra la rotura o pérdida desde la ficha de la persona, con un motivo obligatorio.


* **Respuesta del sistema:** El sistema registra una falta directa, sin pasar por los llamados de atención, y se lo avisa por correo electrónico. Si con ella alcanza la cantidad configurada, suspende la cuenta (flujo alternativo 02). El administrador puede anular la falta si la cargó por error.



#### Subsistema 2: Préstamos de Equipamiento y Computadoras

##### Módulo 1: Catálogo y Búsqueda de Recursos

**Caso de uso:** Búsqueda y visualización de catálogo (PRE-01, PRE-02)

* **Actor:** Estudiante, Docente
* **Precondiciones:** El usuario ha autenticado su sesión en la plataforma.
* **Flujo principal:**
1. El usuario entra al catálogo interactivo de recursos.
2. Aplica los filtros por categoría y por Sede (Ushuaia / Río Grande) desde la barra de búsqueda.
3. Examina la especificación técnica, el número de Locker asignado, pautas de uso, material instructivo y el visor de disponibilidad.


* **Postcondiciones:** El usuario identifica el equipamiento requerido y verifica su disponibilidad.
* **Flujo alternativo:**
* **Condición:** No se encuentran resultados para la búsqueda realizada.
* **Acciones:**
1. El usuario ingresa un término de búsqueda inexistente o aplica filtros incompatibles.


* **Respuesta del sistema:** El sistema despliega un aviso indicando que no hay recursos disponibles para el criterio seleccionado.



##### Módulo 2: Solicitud y Reserva de Ítems

**Caso de uso:** Solicitud de equipamiento estándar (PRE-03, PRE-06, PRE-07, PRE-09, PRE-10)

* **Actor:** Estudiante, Docente
* **Precondiciones:** El usuario seleccionó la sede correspondiente e ingresó al catálogo.
* **Flujo principal:**
1. El usuario selecciona uno o varios ítems agregándolos a su lista de pedido mediante el carrito.
2. El sistema genera la solicitud unificada (Orden de Pedido).
3. Determina en el calendario la fecha y hora específica de retiro, y la fecha y hora específica de devolución (respetando el máximo de 4 días y la franja operativa).
4. Si el actor es Estudiante, completa obligatoriamente el selector condicional de asignatura (sin necesidad de indicar año o cuatrimestre). Si es Docente, emite el pedido para uso de cátedra.
5. Acepta la normativa vigente y efectúa el envío del trámite.


* **Postcondiciones:** La reserva queda registrada en estado "Pendiente" y se deriva directamente al Administrador.
* **Flujo alternativo:**
* **Condición:** Faltan datos obligatorios (PRE-04).
* **Acciones:**
1. El usuario intenta enviar el formulario incompleto.


* **Respuesta del sistema:** El sistema resalta los campos faltantes e impide el despacho del formulario.



**Caso de uso:** Solicitud de equipos de Alta Gama (PRE-05)

* **Actor:** Estudiante, Docente
* **Precondiciones:** El usuario requiere tramitar la reserva de un recurso especial.
* **Flujo principal:**
1. El usuario selecciona unidades clasificadas como "Alta Gama" (permitiendo combinarlas con recursos comunes en el carrito).
2. El sistema unifica estos elementos en la Orden de Pedido.
3. El usuario adjunta en forma obligatoria, en formato PDF, la resolución del Consejo (CICSE/ICSE) que avala el préstamo.
4. Confirma y envía la solicitud.


* **Postcondiciones:** La petición se encamina de manera directa a la bandeja del Administrador, que verifica la resolución antes de aprobarla. Sólo el solicitante y los administradores con jurisdicción pueden descargar el PDF.
* **Flujo alternativo:**
* **Condición:** El usuario no adjunta el comprobante de aprobación en formato PDF.
* **Acciones:**
1. El usuario intenta enviar la solicitud sin adjuntar el documento requerido.


* **Respuesta del sistema:** El sistema mantiene el botón de envío en estado deshabilitado (bloqueado) hasta que se cargue el PDF.



##### Módulo 3: Operaciones de Pañol y Control de Stock

**Caso de uso:** Validación administrativa y logística (PRE-15, PRE-18)

* **Actor:** Administrador
* **Precondiciones:** Existen peticiones registradas en estado "Pendiente".
* **Flujo principal:**
1. El administrador accede a la bandeja de validaciones, la cual filtra automáticamente los trámites pendientes según su jurisdicción (Sede local, o vista global para Superadministrador).
2. Revisa las solicitudes de estudiantes (incluyendo comentarios previos del docente si los hubiera) o solicitudes especiales.
3. Otorga la conformidad (estado "Aprobada") o rechaza el pedido del recurso (estado "Rechazada").


* **Postcondiciones:** La orden modifica su estado y se remite la notificación al solicitante.
* **Flujo alternativo:**
* **Condición:** El rango horario elegido provoca alta congestión en la entrega (PRE-18).
* **Acciones:**
1. Durante la revisión, el Administrador rectifica el horario programado para el retiro o la devolución.
2. Actualiza el registro al estado "Aprobada".


* **Respuesta del sistema:** El sistema guarda la nueva franja asignada para optimizar la operativa y notifica al usuario del cambio.



**Caso de uso:** Registro de entregas y devoluciones en mostrador (PRE-13, PRE-08)

* **Actor:** Administrador
* **Precondiciones:** Un usuario con solicitud en estado "Aprobada" acude al sector de entregas.
* **Flujo principal:**
1. El Administrador ubica el trámite y efectúa la entrega presencial del elemento.
2. El sistema actualiza el estado a "En Uso".
3. Cumplido el período, el usuario efectúa la restitución del bien y el Administrador asienta el reingreso, modificando el estado a "Disponible".
4. El Administrador consigna las anotaciones del estado del material y, si corresponde, registra un llamado de atención al solicitante (USR-09).


* **Postcondiciones:** Se da por concluido el circuito del préstamo y el historial queda actualizado.
* **Flujo alternativo 1:**
* **Condición:** El usuario no retira el equipamiento asignado en el tiempo estipulado (PRE-08).
* **Acciones:**
1. Se excede la ventana de tolerancia establecida desde la hora de retiro pactada.


* **Respuesta del sistema:** El sistema invalida la reserva automáticamente y restaura la disponibilidad del bien.


* **Flujo alternativo 2:**
* **Condición:** El usuario omite la devolución del equipo en el plazo fijado.
* **Acciones:**
1. El usuario no entrega el equipo en el plazo pactado.


* **Respuesta del sistema:** El sistema modifica el estado a "Demorado" y emite una alerta visual en rojo.



**Caso de uso:** Renovación de préstamos de notebooks (PRE-11)

* **Actor:** Estudiante, Administrador
* **Precondiciones:** El estudiante tiene en su poder una notebook prestada y quiere seguir usándola.
* **Flujo principal:**
1. El estudiante acude personalmente al mostrador con la notebook.
2. El Administrador constata el estado del equipo.
3. El estudiante emite desde la aplicación una nueva solicitud de renovación, precargada con la notebook que tiene en su poder.
4. El sistema valida la solicitud como cualquier otra (franja horaria, plazo máximo y asignatura), salvo la anticipación mínima, que no se exige porque se emite en el mostrador.
5. El Administrador aprueba la solicitud de renovación.


* **Postcondiciones:** Se registra un nuevo préstamo de la notebook con su propia fecha de devolución; el préstamo anterior se cierra.
* **Flujo alternativo:**
* **Condición:** La notebook tiene una reserva aprobada de otro usuario que se superpone con el nuevo período.
* **Acciones:**
1. El estudiante solicita renovar una notebook reservada por otra persona.


* **Respuesta del sistema:** El sistema impide asignar esa notebook para el nuevo período. El Administrador puede asignar otra notebook libre o rechazar la renovación; en ese caso, el estudiante devuelve la notebook en la fecha original.



**Caso de uso:** Gestión de inventario y estado físico (PRE-12, PRE-14, PRE-17, PRE-19)

* **Actor:** Administrador
* **Precondiciones:** El perfil cuenta con facultades de administración de existencias.
* **Flujo principal:**
1. Selecciona la alternativa de alta para un nuevo equipamiento (PRE-19).
2. Si la cuenta es de un Administrador Local, el sistema asigna la Sede a la herramienta de forma automática y oculta el selector.
3. Si la cuenta es del Superadministrador, el sistema exige seleccionar obligatoriamente el destino (Ushuaia o Río Grande).
4. El sistema crea la entrada correspondiente dentro del registro, habilitando su visualización en el catálogo (PRE-12).


* **Postcondiciones:** El nuevo recurso queda incorporado con su ubicación correcta en el inventario del sistema.
* **Flujo alternativo:**
* **Condición:** Un elemento presenta desperfectos o averías (PRE-14).
* **Acciones:**
1. El Administrador modifica el estado a "En Mantenimiento".


* **Respuesta del sistema:** Ajusta las existencias lógicas e inhabilita la unidad para nuevas reservas.
* **Condición:** La inoperatividad genera un conflicto con compromisos futuros aprobados (PRE-17).
* **Acciones:**
1. El Administrador aplica la cancelación forzada asentando la justificación pertinente.


* **Respuesta del sistema:** El sistema anula el trámite e informa al usuario afectado mediante un aviso.



**Caso de uso:** Monitoreo en Calendario Maestro (PRE-16)

* **Actor:** Administrador
* **Precondiciones:** El Administrador requiere planificar la operativa diaria del área.
* **Flujo principal:**
1. Accede a la pantalla general de control.
2. Revisa la totalidad de bienes agrupados según su estado ("En Uso" y "En Reserva").


* **Postcondiciones:** El Administrador coordina los despachos y recepciones en el mostrador.
* **Flujo alternativo:**
* **Condición:** Se aplican filtros sin coincidencias en el calendario maestro.
* **Acciones:**
1. El Administrador filtra la vista por un estado o rango de fechas sin actividades.


* **Respuesta del sistema:** El sistema despliega el calendario sin eventos marcados para el período o estado seleccionado.



##### Módulo 4: Validación y Monitoreo Docente

**Caso de uso:** Monitoreo de solicitudes en curso (PRE-20)

* **Actor:** Docente
* **Precondiciones:** Un estudiante ha registrado una petición asociada a la asignatura del docente.
* **Flujo principal:**
1. El docente ingresa a su panel de supervisión específico.
2. Revisa el trámite emitido por el alumno en relación con su materia.
3. (Opcional) El docente ingresa un comentario u observación dirigida a la administración.


* **Postcondiciones:** El docente audita los trámites mediante atribuciones exclusivas de lectura y observación, sin aprobar ni rechazar la petición.
* **Flujo alternativo:**
* **Condición:** No hay solicitudes en curso registradas para la asignatura.
* **Acciones:**
1. El docente ingresa al panel de supervisión sin solicitudes asociadas.


* **Respuesta del sistema:** El sistema informa que no existen solicitudes registradas para la materia seleccionada.



#### Subsistema 3: Reserva de Espacios

##### Módulo 1: Gestión de Turnos de Isla de Edición y Aula-Estudio

**Caso de uso:** Reserva de bloques horarios (RES-01, RES-02)

* **Actor:** Estudiante, Docente
* **Precondiciones:** El usuario ha autenticado su sesión y seleccionó la sede correspondiente.
* **Flujo principal:**
1. El usuario entra al apartado de reserva de espacios.
2. El sistema despliega el calendario dinámico con los bloques horarios libres.
3. El usuario determina el tramo deseado y envía la petición.
4. El sistema registra el trámite en estado "Pendiente" sin bloquear el espacio para otros usuarios, permitiendo que ingresen múltiples peticiones para el mismo bloque.


* **Postcondiciones:** La orden de reserva queda asentada a la espera de la validación del administrador.
* **Flujo alternativo - 01:**
* **Condición:** El bloque horario ya ha sido aprobado para otro usuario previamente.
* **Acciones:**
1. El usuario intenta seleccionar un bloque que figura en gris o rojo en la grilla.


* **Respuesta del sistema:** El sistema inhabilita la selección de la celda y bloquea el envío del formulario.


* **Flujo alternativo - 02:**
* **Condición:** El turno elegido empieza antes de la anticipación mínima configurada (24 horas, GLO-03).
* **Acciones:**
1. El usuario envía una solicitud para un turno demasiado próximo.


* **Respuesta del sistema:** El sistema rechaza la solicitud y muestra un aviso con el correo de contacto del laboratorio, para que el usuario canalice la urgencia por ese medio.



**Caso de uso:** Aprobación o Rechazo manual de espacios (RES-05)

* **Actor:** Administrador Local, Superadministrador
* **Precondiciones:** Existen peticiones de espacios registradas en estado "Pendiente".
* **Flujo principal:**
1. El administrador accede a su panel operativo y visualiza las solicitudes de espacios.
2. Revisa las peticiones concurrentes emitidas por diferentes usuarios para una misma franja horaria.
3. El administrador decide a quién otorgar la prioridad y aprueba la solicitud seleccionada de manera manual.
4. El sistema actualiza el estado de esa solicitud a "Aprobada" y marca el bloque horario como "Ocupado" en el calendario general.


* **Postcondiciones:** El turno queda adjudicado oficialmente a un único usuario.
* **Flujo alternativo - 01:**
* **Condición:** Quedan peticiones "Pendientes" que solapan con la reserva recién aprobada.
* **Acciones:**
1. El administrador aprueba una solicitud para un bloque en disputa.


* **Respuesta del sistema:** El sistema rechaza automáticamente el resto de las solicitudes concurrentes para esa misma franja, cambia su estado a "Rechazada" y notifica la denegación a los usuarios afectados.


* **Flujo alternativo - 02:**
* **Condición:** El administrador decide rechazar una solicitud.
* **Acciones:**
1. El administrador rechaza la solicitud e ingresa obligatoriamente el motivo.


* **Respuesta del sistema:** El sistema cambia el estado a "Rechazada" y le muestra el motivo al solicitante.



**Caso de uso:** Cancelación de reserva de espacios (RES-03)

* **Actor:** Estudiante, Docente
* **Precondiciones:** El usuario cuenta con una reserva de espacio pendiente o aprobada cuyo turno todavía no comenzó.
* **Flujo principal:**
1. El usuario accede al panel de peticiones o historial.
2. Marca la reserva y procede a dar de baja la solicitud.
3. El sistema procesa la anulación del trámite.


* **Postcondiciones:** La reserva queda cancelada y el espacio restaura su disponibilidad de forma inmediata en el calendario general.
* **Flujo alternativo:**
* **Condición:** El turno de la reserva ya comenzó.
* **Acciones:**
1. El usuario intenta cancelar la reserva.


* **Respuesta del sistema:** El sistema no permite la cancelación e informa que el turno ya está en curso.

**Caso de uso:** Bloqueo administrativo de espacios (RES-04, GLO-02)

* **Actor:** Administrador
* **Precondiciones:** El administrador ha autenticado su sesión en el entorno de gestión.
* **Flujo principal:**
1. El administrador ingresa a la herramienta de control de calendario y disponibilidad.
2. Marca jornadas completas por feriados, paros o tareas de mantenimiento, o tramos específicos.
3. Aplica la restricción sobre las Islas de Edición.


* **Postcondiciones:** El sistema deshabilita las fechas indicadas impidiendo la emisión de nuevas peticiones en esos lapsos.

#### Subsistema 4: Novedades y Notificaciones

##### Módulo 1: Tablón Informativo y Comunicados

**Caso de uso:** Visualización del portal estático (NOV-01)

* **Actor:** Estudiante, Docente, Administrador
* **Precondiciones:** El usuario ingresa a la plataforma.
* **Flujo principal:**
1. El usuario accede al sector principal de la plataforma.
2. Consulta la información institucional, reglamentaciones y horarios operativos del laboratorio.


* **Postcondiciones:** El usuario toma conocimiento sobre las normativas vigentes.

**Caso de uso:** Gestión de novedades y comunicados (NOV-02)

* **Actor:** Administrador
* **Precondiciones:** El administrador ha autenticado su sesión en la herramienta de administración.
* **Flujo principal:**
1. El administrador entra a la sección de comunicados.
2. Completa el encabezado, el cuerpo del mensaje, opcionalmente adjunta un archivo gráfico, y define el alcance geográfico de la publicación (Sede local obligatoria, o Global si posee el nivel de Superadministrador).
3. Despacha la publicación general para avisos, talleres o cursos.
4. El sistema refresca el tablón general en forma inmediata para los usuarios de la sede o sedes seleccionadas.


* **Postcondiciones:** La novedad queda expuesta para los usuarios en la pantalla principal.
* **Flujo alternativo:**
* **Condición:** El administrador requiere modificar o remover una publicación antigua.
* **Acciones:**
1. Ubica el comunicado en el directorio y escoge modificar o dar de baja el registro.


* **Respuesta del sistema:** El sistema actualiza el portal asentando las modificaciones de manera instantánea.



##### Módulo 2: Centro de Notificaciones

**Caso de uso:** Emisión de alertas automáticas de devolución (NOV-03)

* **Actor:** Sistema
* **Precondiciones:** Existen préstamos de material en estado "En Uso".
* **Flujo principal:**
1. El sistema realiza verificaciones automáticas de las fechas de vencimiento.
2. Al verificar la proximidad de 24 horas para la restitución, confecciona un aviso automático.
3. El sistema transmite la alerta al perfil correspondiente.


* **Postcondiciones:** El usuario recibe el recordatorio con anterioridad al término fijado.
* **Flujo alternativo:**
* **Condición:** Transcurre la fecha límite sin asentarse la entrega del bien.
* **Respuesta del sistema:** El sistema modifica el registro a "Demorado", dispara un indicador visual en rojo dentro del mostrador para el administrador y remite una notificación por falta al solicitante.



**Caso de uso:** Notificaciones internas y avisos críticos (NOV-04)

* **Actor:** Sistema, Administrador
* **Precondiciones:** Ocurre una actualización en el estado del trámite o un ajuste por parte del administrador.
* **Flujo principal:**
1. El usuario nota un indicador en el ícono de la campana dentro de la interfaz.
2. Despliega el menú para verificar las variaciones en la situación de sus peticiones.


* **Postcondiciones:** El usuario realiza el seguimiento de sus trámites.
* **Flujo alternativo:**
* **Condición:** El administrador anula la solicitud por imprevistos o ajusta la franja programada al momento de validar.
* **Respuesta del sistema:** El sistema despacha un aviso de alta prioridad detallando la justificación o el nuevo horario fijado.



#### Subsistema 5: Configuración Global y Entorno

##### Módulo 1: Filtros Operativos y Geográficos

**Caso de uso:** Selección de sede, filtrado geográfico y administración global (GLO-01)

* **Actor:** Estudiante, Docente, Administrador
* **Precondiciones:** El usuario ha autenticado su sesión en la plataforma.
* **Flujo principal:**
1. El sistema lee las atribuciones y el alcance geográfico asociado a la cuenta del usuario.
2. Si el actor es Estudiante, Docente o Administrador Local, el sistema procesa la restricción en forma automática fijando su entorno a su sede de origen (Ushuaia o Río Grande).
3. El sistema oculta toda información, peticiones e inventario de la sede ajena, impidiendo la interacción cruzada.
4. Si el actor es Superadministrador, el sistema despliega un selector global en el panel superior con las opciones "Ushuaia", "Río Grande" o "Ambas sedes".
5. El Superadministrador define la vista deseada para operar.


* **Postcondiciones:** Las bandejas de validación de préstamos, el directorio de usuarios, el calendario y los catálogos despliegan únicamente la información y los permisos correspondientes a la ubicación habilitada o escogida.
* **Flujo alternativo - 01:**
* **Condición:** El Superadministrador requiere auditar las solicitudes o stock general de todo el laboratorio.
* **Acciones:**
1. El Superadministrador selecciona la opción "Ambas sedes" en el selector global.


* **Respuesta del sistema:** El sistema consolida y unifica las vistas operativas mostrando los recursos y trámites pendientes tanto de Ushuaia como de Río Grande en una misma pantalla.


* **Flujo alternativo - 02:**
* **Condición:** El Superadministrador se ausentará por un período (por ejemplo, vacaciones).
* **Acciones:**
1. El Superadministrador elige un Administrador Local y le delega temporalmente su rol, indicando la duración (hasta 90 días, configurable).


* **Respuesta del sistema:** Durante ese período, el Administrador Local opera con los privilegios globales del Superadministrador. Al vencer el plazo, o si el Superadministrador revoca antes la delegación, el sistema le devuelve su alcance de sede. Ningún otro rol puede recibir la delegación.



##### Módulo 2: Panel de Control del Administrador

**Caso de uso:** Configuración mediante panel de parámetros (GLO-03, GLO-04)

* **Actor:** Administrador
* **Precondiciones:** El administrador posee privilegios activos en el entorno.
* **Flujo principal:**
1. El administrador entra al área de parámetros del sistema.
2. Altera las variables de funcionamiento (horario de atención de cada sede, tiempos de tolerancia, anticipación mínima, plazos, correo de contacto del laboratorio, cantidades de las sanciones) o inactiva un rango de fechas ante eventos de fuerza mayor, opcionalmente limitado a una franja horaria, indicando obligatoriamente el motivo.
3. Confirma y aplica los cambios.


* **Postcondiciones:** La lógica de la plataforma se actualiza de forma dinámica sin requerir ajustes en la estructura, y cada cambio de parámetro queda registrado en un historial. Los días bloqueados muestran su motivo al pasar el mouse sobre ellos en el calendario.
* **Flujo alternativo:**
* **Condición:** La contingencia finaliza y se restablece el servicio.
* **Acciones:**
1. El administrador accede al panel de control y remueve el bloqueo de los días afectados.


* **Respuesta del sistema:** El sistema rehabilita esos días para nuevas reservas.





**Caso de uso:** Gestión de anotaciones privadas e internas (GLO-05)

* **Actor:** Administrador
* **Precondiciones:** El administrador se encuentra operando en su panel central.
* **Flujo principal:**
1. El administrador selecciona la alternativa para ingresar una nota interna.
2. Establece un título, redacta el contenido y asigna los identificadores (Tags).
3. Define el carácter de la nota como personal o de acceso público para el equipo mediante etiquetas institucionales.
4. Asienta el registro.


* **Postcondiciones:** La nota queda registrada y visible para el personal autorizado según el tag vinculado.

##### Módulo 3: Preferencias de Interfaz

**Caso de uso:** Personalización de interfaz y accesibilidad (GLO-06)

* **Actor:** Estudiante, Docente, Administrador
* **Precondiciones:** El usuario ha autenticado su sesión en la plataforma.
* **Flujo principal:**
1. El usuario interactúa con los ajustes de navegación visual de la pantalla.
2. Modifica la apariencia entre modo claro u oscuro, o contrae la barra lateral según su preferencia.


* **Postcondiciones:** La apariencia del entorno se ajusta a las preferencias seleccionadas por el usuario.

#### Subsistema 6: Integración de IA (límite de alcance)

##### Módulo 1: Interfaz y Consultas en Lenguaje Natural

**Caso de uso:** Interacción con el asistente virtual (IA-01, IA-02, IA-03)

* **Actor:** Estudiante, Docente
* **Precondiciones:** El usuario ha autenticado su sesión en el entorno.
* **Flujo principal:**
1. El usuario selecciona la opción de acceso directo para desplegar la ventana del asistente virtual.
2. Realiza una consulta mediante lenguaje coloquial consultando disponibilidades de recursos o salas.
3. El sistema procesa la consulta mediante lecturas de la API REST y responde la inquietud planteada.
4. Si el usuario decide avanzar, solicita al asistente proseguir con la reserva.
5. El chatbot toma de forma automática la información del perfil (ID, Rol, Sede) y tramita la solicitud, asentándose en estado "Pendiente".


* **Postcondiciones:** La orden asistida queda asentada correctamente en la plataforma.
* **Flujo alternativo:**
* **Condición:** El bien solicitado no cuenta con unidades disponibles para el período fijado.
* **Acciones:**
1. El chatbot identifica la falta de stock en los registros, informa la situación al usuario y sugiere opciones o fechas alternativas.





> **Figura 1.** Diagrama de casos de uso del sistema PrestaMeDios.
> Para el Diagrama de Casos de Uso nos abstraemos de los casos de uso secundarios, solo mostramos la funcionalidad del sistema a través de los casos de uso principales o más significativos. Omitimos la diferenciación entre Superadministradores y Administradores Locales, agrupándolos en Administradores.
> **Original:** [`docs/diseno/historico/casos-de-uso-v1.png`](diseno/historico/casos-de-uso-v1.png) · **Versión actualizada al código:** [`docs/diseno/casos-de-uso.md`](diseno/casos-de-uso.md)

---

## DISEÑO

### Diagrama Entidad-Relación (DER)

A partir del análisis de los casos de uso, se procedió a modelar la persistencia de datos relacional para el sistema PrestaMeDios.

> **Figura 2.** Diagrama Entidad-Relación del sistema PrestaMeDios.
> **Link:** DER-PrestaMeDios
> **Original:** [`docs/diseno/historico/der-v1.webp`](diseno/historico/der-v1.webp) · **Modelo actual:** [`docs/diseno/modelo-de-datos.md`](diseno/modelo-de-datos.md)

### Principales Pantallas de la Aplicación

Como parte de la documentación técnica de la etapa de diseño, se elaboraron los prototipos de interfaz de usuario en Figma para los flujos operativos centrales del sistema. A continuación se detallan las vistas representativas correspondientes a los tres roles clave de la plataforma:

#### Rol Estudiante: Formulario de Solicitud de Recursos (Orden de Préstamo)

Esta pantalla materializa el requerimiento de solicitud unificada (PRE-03), desplegándose tanto para pedidos de ítems individuales como para aquellos consolidados a través del carrito de recursos.

**Componentes de la interfaz:**

* **Resumen de recursos:** Lista interactiva que detalla los equipos técnicos o computadoras agregadas al pedido, junto con su categoría y locker asignado.
* **Selectores temporales restringidos:** Controles de fecha y hora para el retiro y la devolución acotados a la franja operativa del laboratorio (PRE-06), aplicando de forma estricta la restricción de permanencia máxima de cuatro (4) días corridos para estudiantes (PRE-07).
* **Encuadre académico:** Selector obligatorio de la asignatura curricular que motiva la petición, requisito indispensable para el posterior seguimiento docente (PRE-03).
* **Adjunto condicional (Alta Gama):** Sección para la carga de comprobantes en formato PDF, habilitada y exigida en caso de incorporar equipos clasificados como de Alta Gama (PRE-05).
* **Controles de validación:** Casilla de verificación para la aceptación de Términos y Condiciones, complementada con alertas visuales en rojo que bloquean el envío en caso de existir campos obligatorios vacíos (PRE-04).

> **Figura 3 y 4.** Interfaz de formulario unificado para la solicitud de préstamos (Rol Estudiante).

#### Rol Docente: Panel de Supervisión y Observación de Solicitudes

Refleja la vista exclusiva de supervisión para el docente a cargo (PRE-20). A diferencia del perfil de estudiante, este panel segrega la información para exhibir las peticiones tramitadas por alumnos matriculados específicamente en su asignatura.

**Componentes de la interfaz:**

* **Atribuciones de solo lectura:** La interfaz no cuenta con botones de aprobación o rechazo definitivo, respondiendo a la regla de negocio acordada donde la confirmación del préstamo compete exclusivamente a la administración del laboratorio.
* **Módulo de observaciones a la administración:** Campo de texto interactivo donde el docente puede ingresar comentarios, avales académicos o advertencias pedagógicas sobre la pertinencia del pedido.
* **Trazabilidad de comentarios:** Las observaciones registradas quedan asociadas a la orden de pedido y son visibles en tiempo real para el personal del pañol al momento de evaluar el trámite (PRE-15, PRE-20).

> **Figura 5.** Vista de monitoreo y carga de observaciones sobre solicitudes de cursada (Rol Docente).
> **Figura 6.** Formulario de carga de observaciones sobre solicitudes de cursada (Rol Docente).

#### Rol Administrador: Bandeja Centralizada y Listado de Órdenes

Constituye el panel operativo central para el personal del laboratorio y superadministradores (PRE-15), permitiendo auditar y gestionar el universo de trámites del sistema.

**Componentes de la interfaz:**

* **Filtros por tipo de orden:** Pestañas superiores y selectores para segmentar las solicitudes de manera rápida entre "Estudiantes", "Docentes" y "Especiales".
* **Grilla de datos:** Columnas ordenables que exponen el número de orden, usuario solicitante, fecha y hora prevista de retiro/devolución, asignatura y el registro de comentarios docentes adjuntos.
* **Acciones de resolución logística:** Botones para aprobar o rechazar manualmente la orden (PRE-10).

> **Figura 7.** Bandeja centralizada de solicitudes operativas (Rol Administrador).

#### Inicio de sesión: identidad institucional

La pantalla de inicio de sesión es la misma para las dos sedes, por lo que no usa imágenes de una sola ciudad. Su fondo reúne las Islas Malvinas, que convocan a ambas sedes, con una cámara, un micrófono y los logos de la UNTDF, el ICSE y el IDEI. La presencia conjunta de los dos institutos refleja la organización de la UNTDF en institutos. La referente validó el diseño el 10/11/2026 y pidió más contraste en el fondo (Iteración 6).

### Arquitectura del Sistema

Se implementará una Arquitectura Intermedia (Monolito Modular por Dominio / API-First). A diferencia de una arquitectura por capas tradicionales que genera cuellos de botella en equipos de 5 personas, la estructura Feature-First aislará el código verticalmente en dominios de negocio específicos: users, inventory, loans, spaces y assistant. Esto permitirá integración sin fricción para la futura incorporación del Agente MCP de Inteligencia Artificial podrá consumir los esquemas OpenAPI de manera nativa sin acoplarse a la interfaz visual.

**Justificación técnica de la infraestructura:**

* **Capa de Presentación (Frontend):** Representa la aplicación de interfaz visual desarrollada con la biblioteca React y tipado estricto mediante TypeScript. Al estar totalmente desacoplada del servidor (enfoque API-First), esta capa se encarga exclusivamente del renderizado (formularios, calendarios interactivos) y puede alojarse en plataformas optimizadas para contenido estático.
* **Capa de Aplicación (Backend):** Constituye el núcleo central del sistema, operando bajo un servidor asincrónico construido con Python y FastAPI. Su arquitectura interna organiza el código verticalmente por dominios del negocio (usuarios, inventario, préstamos y espacios) para permitir el desarrollo en paralelo de los 5 integrantes del equipo. Este nodo expone automáticamente las reglas de negocio hacia el exterior mediante documentación estandarizada OpenAPI/Swagger.
* **Capa de Persistencia (Base de Datos):** El motor relacional PostgreSQL se sitúa en una capa aislada. Su función es fundamental no solo para el almacenamiento persistente, sino para garantizar la integridad transaccional (ACID): se encarga de abortar las peticiones concurrentes y evitar los solapamientos temporales sobre un mismo recurso físico mediante restricciones de exclusión.
* **Integración Externa (Agente MCP - Subsistema 6):** El chatbot con inteligencia artificial se despliega como un servicio o cliente independiente. Para preservar la seguridad del sistema y no eludir las validaciones de negocio (como el límite de préstamos de 4 o 15 días), el Agente MCP no se conecta a PostgreSQL de forma directa. En su lugar, lee los contratos OpenAPI expuestos por FastAPI y ejecuta las reservas mediante peticiones REST, exactamente de la misma manera que lo hace el cliente web de React.

En el módulo `spaces`, las reservas pendientes no ocupan el espacio hasta ser aprobadas; las aprobadas y las que están en uso no pueden solaparse. Las transiciones válidas son `Pendiente` → `Aprobada`/`Rechazada`/`Cancelada`, `Aprobada` → `En_Uso`/`Cancelada` y `En_Uso` → `Finalizada`. Los bloqueos pueden cubrir días completos o una franja diaria con ambas horas dentro del horario operativo (hoy, de 09:00 a 16:00 en las dos sedes; pasa a ser el horario de atención de cada sede, GLO-03). La consulta de disponibilidad devuelve los intervalos libres por espacio, calculados restando las reservas activas y los bloqueos al horario operativo; las escrituras incompatibles responden con HTTP 409.

> **Figura 8.** Borrador de Diagrama de Infraestructura de PrestaMeDios
> **Link v1:** Diagrama de Infraestructura v1
> **Original:** [`docs/diseno/historico/arquitectura-v1.webp`](diseno/historico/arquitectura-v1.webp) · **Versión actualizada al código:** [`docs/diseno/arquitectura.md`](diseno/arquitectura.md)

---

## SOBRE LAS ITERACIONES

Un capítulo donde se reflexione sobre los cambios que haya sufrido el proyecto, por ejemplo en sus iteraciones, pero también es de interés analizar el error en las estimaciones de tiempo y todo lo que haga a la evolución del proceso de desarrollo.

### Iteración 1

Primera entrevista con Natalia Ader (cliente) 27/08/2026: conversamos para sacarnos dudas principales de los requerimientos. Conocimos el Laboratorio de Medios. Conversamos acerca de las falencias de los procedimientos y le mostramos un diseño aproximado de lo que podríamos ofrecerle como solución, de ahí surgieron nuevas necesidades y ampliaciones del proyecto, como la gestión de inventario en los lockers, la restricción que nuestro sistema sólo funcionará para reservas en horarios habilitados (09hs -16hs), nos comentó sobre la implementación futura de la isla de Digitalización.

### Iteración 2

Segunda entrevista con Natalia Ader 04/09/2026: Entrevista con preguntas puntuales de cuestiones claves para el funcionamiento de la app, por ejemplo, pensábamos que en las aprobaciones participaban Docentes en primera instancia y luego los Admins, pero resultó que no es así, el proceso de aprobación fue reestructurado a que el estudiante solicita directamente al Admin (Natalia encargada de ambas sedes, Victoria en Ushuaia o Facundo en Rio Grande, que son los no-docentes encargados del Laboratorio de Medios Audiovisuales). Otra cosa que se modificó fue que se eliminó el usuario admin ICSE, y que no deberán ingresar a la plataforma, sino que ellos aprueban los préstamos mediante resoluciones del CICSE.

### Iteración 3

18/09/2026 - 21/09/2026: Natalia solicitó una diferenciación estricta en los permisos, ya que ella es la única persona que requiere acceso y visibilidad total sobre los laboratorios de Ushuaia y Río Grande. En contraste, los administradores locales (Victoria en Ushuaia y Facundo en Río Grande) únicamente deben visualizar y gestionar las operaciones de sus respectivas locaciones para evitar la interacción cruzada con información ajena.

A raíz de este planteo, se agregó el concepto del rol de "Superadministrador". Este perfil exclusivo cuenta con privilegios globales para visualizar, filtrar e intervenir en las bandejas de validación, los inventarios y los calendarios de ambas sedes, pudiendo operar de forma individual o combinada. Esta decisión modificó la estructura de los requerimientos globales (GLO-01), definiendo una jerarquía clara al momento de crear cuentas de administrador e impactando en el diseño de las vistas para separar la administración local de la global.

### Iteración 4

Durante esta etapa, el enfoque principal del equipo transitó desde el relevamiento hacia el modelado de datos y la estructuración técnica y visual del sistema. A partir del análisis de los casos de uso, se elaboró el Diagrama Entidad-Relación (DER) para definir la persistencia relacional, modelando las entidades del negocio y garantizando la base para la integridad transaccional. En paralelo, se diseñaron los prototipos de interfaz de usuario en Figma para las principales pantallas, abarcando los flujos operativos de los tres roles clave: el rol Estudiante (con el formulario unificado de reservas), el rol Docente (con el panel exclusivo de supervisión y carga de observaciones) y el rol Administrador (con la bandeja centralizada de validaciones y gestión logística).

En cuanto a las decisiones técnicas y de diseño, se estableció la adopción de una Arquitectura Intermedia (Monolito Modular por Dominio / API-First) apalancada en Python con FastAPI y PostgreSQL.

De cara al desarrollo definimos cómo nos dividiremos las tareas.

### Iteración 5

Tercera entrevista con Natalia Ader 16/10/2026: le presentamos la primera versión funcional del sistema (demo del Sprint 1) y recorrimos con ella el registro y la validación de cuentas, la reserva de espacios, los bloqueos del calendario, el panel de parámetros, los préstamos de notebooks y de alta gama, y la gestión de roles por sede. Natalia validó lo construido y precisó varias reglas operativas:

* **Registro:** los datos obligatorios son nombre, apellido, DNI (numérico, de 7 a 8 dígitos), teléfono, correo electrónico y sede. La contraseña combina letras y números. La cuenta queda "Pendiente en aprobación" hasta que un administrador la activa.
* **Reserva de espacios:** si un estudiante intenta reservar con menos de 24 horas de anticipación, además del bloqueo se le muestra un aviso con el correo del laboratorio para canalizar urgencias. El rechazo de una reserva exige un motivo. En el calendario maestro, el administrador ve el nombre de quien reservó cada turno. Si el estudiante cancela una reserva, la franja se libera.
* **Bloqueos del calendario:** se cargan por rango de fechas (y opcionalmente por franja horaria) con un motivo, que se muestra al pasar el mouse sobre el día bloqueado. Los bloqueos se pueden revertir si la situación se normaliza (GLO-04).
* **Parámetros globales (GLO-03):** el horario de atención se configura por sede (por ejemplo, de 9:00 a 16:00 en Ushuaia y de 10:00 a 17:00 en Río Grande). Se confirmaron el aviso de vencimiento (24 horas), los plazos máximos de préstamo (4 días corridos en general y 15 para notebooks), la tolerancia para el retiro, la anticipación mínima (24 horas) y la ventana máxima de reserva a futuro (120 días, un cuatrimestre).
* **Renovación de notebooks:** es estrictamente presencial. El estudiante presenta el equipo en el mostrador para constatar su estado y emite una nueva solicitud desde la aplicación, lo que permite verificar la disponibilidad y dar oportunidad a otros solicitantes.
* **Roles:** el Superadministrador puede crear administradores locales y delegar temporalmente su rol.
* **Alta gama:** el administrador marca en el inventario los equipos de alta gama. Al solicitarlos, estudiantes y docentes adjuntan obligatoriamente el PDF de la resolución del Consejo (CICSE/ICSE), que el administrador verifica antes de aprobar.
* **Llamados de atención y sanciones:** se incorpora el llamado de atención, previo a una suspensión, para faltas leves (por ejemplo, retrasos o equipos devueltos helados por quedar en un vehículo). Cada llamado de atención o sanción se notifica al estudiante por correo electrónico, y al acumular el límite de faltas la cuenta se suspende. Las cuentas dadas de baja o suspendidas conservan su historial y las cuentas inactivas pueden reactivarse.

Como el Reglamento no fija cantidades para las sanciones, después de la entrevista el equipo definió estas reglas (son configurables desde el panel de parámetros):

* Los dos primeros llamados de atención no constituyen falta; el tercero se convierte en una falta.
* Con una falta, el administrador evalúa si corresponde suspender la cuenta; con dos faltas, la suspensión es automática.
* La suspensión dura un tiempo fijo, y el administrador puede levantarla antes si lo considera necesario.
* La delegación del rol de Superadministrador sólo puede recibirla un Administrador Local. El Superadministrador fija su duración al delegar (por ejemplo, unos días o una semana, o el período de sus vacaciones) y puede revocarla antes del vencimiento.
* Se confirmó que no hay estudiantes sin DNI argentino y que los docentes también solicitan, con regularidad, equipos de alta gama.

Estas definiciones impactan en USR-05 (teléfono obligatorio), USR-09 (llamados de atención, faltas y suspensión automática), GLO-01 (delegación temporal), GLO-03 (horario por sede y correo de contacto del laboratorio), GLO-04, RES-03, PRE-05 y PRE-11. El 10/11/2026 se actualizaron en este documento esos requisitos y sus casos de uso, junto con GLO-02 (horario por sede) y los casos de uso de reserva y de aprobación de espacios (aviso de anticipación con el correo del laboratorio y motivo obligatorio del rechazo). En la misma revisión, el caso de uso de recuperación de contraseña (USR-02) pasó a responder siempre con el mismo mensaje, exista o no la cuenta, para no revelar qué correos están registrados. Los specs de cada perfil incorporan estas reglas a medida que se implementan.

En diciembre de 2026 Natalia precisó varias de estas reglas, y el 25/12/2026 se actualizaron USR-09, PRE-06, GLO-01, GLO-03 y sus casos de uso: las faltas se reinician con el año calendario; la suspensión dura un mes; la demora y el no retiro son motivo de llamado de atención; romper o perder un equipo es falta directa; la delegación dura hasta 90 días; Ushuaia atiende de 9 a 16 y Río Grande de 10 a 17; el Administrador Local puede cambiar el horario de su sede; y los equipos no se retiran ni se devuelven los fines de semana, los feriados ni los días de cierre. También respondió que las sanciones alcanzan a estudiantes y docentes; USR-09 y su caso de uso se actualizaron el 28/12/2026.

El 22/12/2026 Natalia agregó que por ahora el laboratorio sigue con los lockers actuales, pero que es posible que más adelante quieran sumar otros y conviene dejar esa posibilidad. Por eso PRE-12 ya no fija la cantidad en 7.

### Iteración 6

Cuarta entrevista con Natalia Ader 10/11/2026: recorrimos con ella el sistema en funcionamiento. La grabación cubre sólo la parte final de la reunión.

* **Inventario:** validó que cada unidad física tenga un identificador propio (por ejemplo, Cámara 1 y Cámara 2), porque eso ya permitió aislar una cámara con un píxel quemado en el sensor. Las unidades en reparación se marcan "En mantenimiento" y dejan de estar disponibles: el estudiante ve en el catálogo cuántas quedan (por ejemplo, 2 de 3) y no puede pedir la que está en reparación. Cada sede tiene su propio catálogo, y el de Río Grande es más chico, de acuerdo con su dotación real.
* **Baja definitiva:** dar de baja una unidad por rotura irreparable ("Fuera de servicio") pide una confirmación expresa y no se puede revertir. La unidad se conserva en el sistema para no perder su historial (PRE-14).
* **Historial de reparaciones y estadísticas:** Natalia planteó registrar las reparaciones de cada equipo (por ejemplo, el recambio de filamentos de una luz o la costura de un difusor) para saber si vuelve a fallar por la misma causa o si conviene mandarlo a mantenimiento externo. Se acordó dejarlo, junto con un módulo de estadísticas de fallas, como requisito futuro.
* **Recuperación de contraseña:** una sugerencia docente planteó qué pasa si un usuario olvida su contraseña un fin de semana, sin personal del laboratorio disponible. Le mostramos que el sistema ya la resuelve sin intervención del administrador: envía por correo un enlace de un solo uso para elegir una contraseña nueva (USR-02). Natalia lo valoró porque le quita trabajo administrativo.
* **Suplencia del Superadministrador:** le mostramos cómo puede pasarle su rol a un administrador local durante una licencia, para que gestione las dos sedes, y cómo devolverlo a su sede al volver, sin cambiar contraseñas ni datos. Hoy se hace con un cambio de rol manual (USR-04). La delegación con vencimiento automático (GLO-01) sigue en desarrollo.
* **Estado del desarrollo:** le mostramos la estructura del proyecto (interfaz y servidor por separado) y la bandeja de reservas de espacios. El circuito de confirmación del carrito de préstamos todavía estaba en desarrollo. El envío de correos funciona y ya se usa en la recuperación de contraseña. Falta configurar el servidor de correo de la universidad y conectar las notificaciones al envío por correo.
* **Pantalla de inicio de sesión:** como el inicio de sesión es el mismo para las dos sedes, Natalia desaconsejó usar imágenes de una sola ciudad y propuso las Islas Malvinas, que convocan a las dos sedes. Validó el diseño de Joaquín, que reúne los logos de la UNTDF, el ICSE y el IDEI con las Islas Malvinas, una cámara y un micrófono. Destacó que estén juntos el ICSE y el IDEI, porque representa la organización de la UNTDF en institutos y no en facultades. Pidió más contraste en el fondo.
* **Manual de uso:** nos comprometimos a preparar un manual para el personal del laboratorio y los estudiantes.
* **Cierre y puesta en producción:** proyectamos completar el carrito de préstamos y los detalles pendientes para el cierre del cuatrimestre. Durante el verano, el personal del laboratorio va a probar la plataforma a fondo para encontrar errores y problemas de uso. La entrega final se prevé para febrero de 2027, con la instalación en el servidor de la universidad. *(Precisado el 22/11/2026: la universidad no opera sistemas ni cuenta con presupuesto para un servidor, así que la instalación se hace en una computadora prestada por el laboratorio y la opera el equipo; ver "Plan de cierre y puesta en producción".)*

Ninguno de estos puntos modifica los requisitos aprobados para la regularidad: el historial de reparaciones y las estadísticas se agregan a los requisitos futuros, y la baja definitiva precisa PRE-14.

---

## SOBRE LOS ENTREGABLES

*[Esta sección es requerida para aprobar la materia, no para la regularidad]*

### Aplicaciones y plataformas que forman al sistema

El sistema es una aplicación web. Lo forman tres partes propias y los servicios externos que usa la instalación de producción (SPEC-11).

| Parte | Qué es | Plataforma |
| --- | --- | --- |
| Aplicación web | Interfaz para estudiantes, docentes, administradores locales y superadministrador. Se usa desde el navegador, sin instalar nada | React y TypeScript (Vite), servida por nginx |
| API | Reglas de negocio, permisos por rol y sede, archivos y documentación OpenAPI | Python y FastAPI |
| Base de datos | Datos, historiales y archivos; garantiza que no haya reservas superpuestas | PostgreSQL 16 |
| Tareas programadas | Copias de seguridad, limpieza de archivos y envío de correos | Contenedor propio, con la misma base de código que la API |

| Servicio externo | Para qué |
| --- | --- |
| Cloudflare Tunnel y dominio propio | Publicar la aplicación con TLS sin abrir puertos en la red del Laboratorio |
| Proveedor de correo transaccional | Recuperación de contraseña y avisos |
| Almacenamiento externo (compatible con S3) | Copias de seguridad cifradas fuera del Laboratorio |
| Monitoreo (UptimeRobot y Healthchecks.io) | Avisar si la aplicación se cae o si una tarea no corre |

Todo corre con Docker Compose en una computadora con Ubuntu Server. El código está en tres repositorios de la organización `PrestaMeDios-org`: `Backend-PrestaMeDios`, `Frontend-PrestaMeDios` y `Docs-PrestaMeDios`. La arquitectura se detalla en `docs/diseno/`.

### Requerimientos técnicos para la instalación

Descripción técnica de los requerimientos y pasos necesarios para la instalación del software desarrollado.

Se detallan en la [guía de instalación](instalacion.md) (`docs/instalacion.md`): computadora con Ubuntu Server 24.04 y Docker (4 núcleos, 8 GB de RAM recomendados, SSD de 120 GB o más, conexión por cable con salida HTTPS), dominio propio, túnel de publicación de Cloudflare, proveedor de correo transaccional, almacenamiento externo de las copias cifradas y monitoreo. La operación posterior (actualizaciones, copias, restauración y respuesta a avisos) está en el [manual de operación](operacion.md).

Copia del software desarrollado al menos en un 80% de su funcionalidad, según los requerimientos definidos para dicho trabajo.

### Manual de uso

Manual para el personal del laboratorio y los estudiantes con el uso básico de la plataforma, comprometido en la cuarta entrevista (Iteración 6).

Está en [`docs/manual-de-uso.md`](manual-de-uso.md). Es un borrador sobre la versión de `develop` del 28/12/2026; las capturas se agregan con la versión final.

### Plan de cierre y puesta en producción

* **Cierre del cuatrimestre:** completar el circuito del carrito de préstamos y los detalles pendientes.
* **Pruebas de usuario:** durante el verano y hasta febrero de 2027, el personal del laboratorio prueba la plataforma a fondo para detectar errores y problemas de uso.
* **Pruebas en el entorno real:** desde enero de 2027 (previsto para el 13/01), la plataforma corre en la computadora que presta el laboratorio, publicada con el dominio propio del proyecto, con datos de prueba.
* **Entrega final:** febrero de 2027, con una instalación limpia de producción en esa misma computadora (Linux y contenedores Docker), publicada a Internet por un túnel saliente con TLS, sin requerir infraestructura de la universidad.
* **Operación del servicio:** la universidad no se hace cargo de la parte de sistemas. El equipo opera el sistema después de la entrega: actualizaciones, copias de seguridad diarias cifradas fuera del laboratorio, restauración, monitoreo y correo saliente por un proveedor externo con el dominio propio. El único costo recurrente es el dominio. Detalle técnico en SPEC-11 (`specs/11-despliegue-ci/spec.md`).

---

## PRESENTACIÓN VISUAL PARA APROBAR FINAL

*[Esta sección es requerida para aprobar la materia, no para la regularidad]*

La presentación dura 60 minutos: 20 de exposición, 20 de demo y 20 de preguntas. El material está en `docs/presentaciones/final/`:

* [Guion de la presentación](presentaciones/final/guion-presentacion.md): reparto, láminas y tiempos.
* [Guion de la demo](presentaciones/final/guion-demo.md): un préstamo de punta a punta, con su plan B.
* [Banco de preguntas y registro de devoluciones](presentaciones/final/preguntas-y-devoluciones.md).

Las láminas finales, con los números definitivos, se cierran el 16/02/2027.