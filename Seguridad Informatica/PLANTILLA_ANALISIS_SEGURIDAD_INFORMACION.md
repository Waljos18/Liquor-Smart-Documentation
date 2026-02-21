# PLANTILLA: ANÁLISIS DE SEGURIDAD DE LA INFORMACIÓN Y GESTIÓN DE RIESGOS

**Curso:** Seguridad Informática  
**Metodologías y referentes:** ISO 27001, ISO 31000, ISO 27032, ISO 22301, Ley N° 29733 (Protección de Datos Personales - Perú)  
**Caso de estudio:** Chilalo Shot – Sistema de Gestión Integral de Licorería

---

## 1. Introducción

El presente documento tiene por objetivo evaluar la seguridad de la información en el contexto del proyecto de sistema web y aplicación POS para la licorería Chilalo Shot, identificando activos de información, riesgos, amenazas y vulnerabilidades, y proponiendo líneas de acción alineadas a buenas prácticas y normativa vigente.

Se enmarca en las buenas prácticas de la **ISO 27001** (Sistema de Gestión de Seguridad de la Información), **ISO 31000** (Gestión del Riesgo), **ISO 27032** (Ciberseguridad) y **ISO 22301** (Continuidad del Negocio), así como en el cumplimiento de la **Ley N° 29733** de Protección de Datos Personales del Perú. El alcance comprende los procesos de venta, inventario, facturación electrónica, datos de clientes y empleados, y la infraestructura tecnológica prevista (aplicación web, POS, base de datos, integración con SUNAT/OSE).

A continuación se presenta la información general del caso (sección 2), el planteamiento del problema con inventario de activos, riesgos, amenazas y vulnerabilidades y cuadro de ponderación (sección 3), y el análisis de vulnerabilidades técnicas con escenarios de explotación y conclusiones (sección 4).

---

## 2. Información General

### 2.1 Nombre de la Empresa

| Campo | Descripción |
|-------|-------------|
| **Nombre o razón social** | Chilalo Shot |
| **Sector** | Comercio minorista – Licorería |

### 2.2 Giro de la Empresa

| Aspecto | Descripción |
|---------|-------------|
| **Actividad principal** | Venta al por menor de bebidas alcohólicas y productos afines. |
| **Productos o servicios** | Bebidas (licores, cervezas, vinos), snacks y productos complementarios; emisión de comprobantes electrónicos (boletas, facturas). |
| **Mercado objetivo** | Consumidores finales en zona de influencia del establecimiento (Piura). |
| **Tamaño aproximado** | Pequeño negocio: propietario y empleados; un establecimiento; proyecto de sistema web y POS con integración SUNAT. |

### 2.3 Breve reseña del problema

La licorería Chilalo Shot opera actualmente con procesos mayormente manuales: registro de ventas en libretas o hojas de cálculo, control de inventario por conteo físico (precisión estimada ~70%), emisión de comprobantes en papel o sistemas externos no integrados, y gestión de promociones manual. No existe un inventario formal de activos de información ni controles documentados de seguridad; se manejan datos de clientes (nombre, documento, contacto) y datos fiscales sin una política explícita de protección de datos personales según la Ley 29733. La futura implementación de un sistema web y POS centralizará ventas, inventario, facturación electrónica y datos sensibles (certificados digitales, claves OSE, datos personales), lo que incrementa la superficie de ataque y la obligación de cumplir con condiciones de seguridad.

Esto genera riesgo de pérdida o filtración de datos, multas por incumplimiento con SUNAT o con la Autoridad Nacional de Protección de Datos Personales, y daño reputacional. Por ello se realiza el presente análisis para identificar activos de información, amenazas, vulnerabilidades y riesgos, y proponer medidas alineadas a ISO 27001, ISO 31000, ISO 27032 y Ley 29733.

---

## 3. Planteamiento del Problema

### 3.1 Activos de Información

Inventario de activos de información relevantes para el alcance del análisis (sistema Chilalo Shot y procesos asociados):

| ID | Activo | Tipo | Descripción | Clasificación | Responsable |
|----|--------|------|-------------|----------------|-------------|
| A01 | Base de datos (productos, ventas, inventario) | Sistema/Dato | Datos transaccionales, catálogo de productos, stock, movimientos. | Interno / Confidencial (según campo) | Administrador del sistema |
| A02 | Datos de clientes (nombre, DNI/RUC, contacto) | Dato | Datos personales para facturación e historial. | Confidencial (Ley 29733) | Administrador / Encargado facturación |
| A03 | Credenciales y certificados (OSE, SUNAT, usuarios del sistema) | Dato | Certificado digital, claves OSE, usuarios y contraseñas del POS y web. | Confidencial | Propietario / Administrador |
| A04 | Aplicación web y backend (APIs, lógica de negocio) | Sistema | Servicio web (ej. Spring Boot), APIs REST, integración SUNAT. | Interno | Equipo técnico / Administrador |
| A05 | Aplicación POS (Electron) y estación de trabajo | Sistema | Punto de venta en mostrador; equipo donde se ejecuta. | Interno | Propietario / Vendedor autorizado |
| A06 | Comprobantes electrónicos (XML, PDF) y registros SUNAT | Dato | Boletas, facturas, resúmenes; información fiscal y de clientes. | Confidencial / Legal | Administrador |
| A07 | Reportes y analytics (ventas, inventario, rentabilidad) | Dato | Información consolidada para toma de decisiones. | Interno | Propietario / Administrador |
| A08 | Personal (propietario, vendedores, administrador) | Persona | Conocimiento de procesos, acceso a sistemas y datos. | — | Propietario |
| A09 | Proceso de facturación electrónica y envío a SUNAT | Proceso | Flujo emisión → OSE → SUNAT; cumplimiento tributario. | Interno / Crítico | Administrador |

**Referencia:** ISO 27001 exige identificar los activos dentro del alcance del SGSI. La Ley 29733 exige identificar y proteger los datos personales y definir las condiciones de seguridad para su tratamiento.

---

### 3.2 Riesgos

| ID | Riesgo | Activo(s) afectado(s) | Posible impacto | Prob. (B/M/A) | Impacto (B/M/A) |
|----|--------|------------------------|-----------------|---------------|-----------------|
| R01 | Pérdida o filtración de datos personales de clientes | A02, A06 | Multas (Ley 29733), reclamos, daño reputacional. | M | A |
| R02 | Acceso no autorizado al sistema (web/POS) o a la base de datos | A01, A04, A05, A03 | Robo de datos, manipulación de ventas/inventario, fraude. | M | A |
| R03 | Compromiso de credenciales SUNAT/OSE o certificado digital | A03, A06 | Emisión fraudulenta de comprobantes, bloqueos SUNAT, responsabilidad legal. | B | A |
| R04 | Indisponibilidad del sistema (caída servidor, red, POS) | A04, A05, A09 | Imposibilidad de vender o facturar; pérdida de ventas y posible incumplimiento SUNAT. | M | M |
| R05 | Pérdida de datos por fallo de hardware o sin respaldos | A01, A06, A07 | Pérdida de historial, imposibilidad de recuperar información fiscal. | M | A |
| R06 | Malware o ransomware en estación POS o servidor | A04, A05, A01 | Bloqueo de sistemas, robo o cifrado de datos, extorsión. | B | A |
| R07 | Error humano (borrado accidental, configuración incorrecta) | A01, A03, A06 | Pérdida de integridad o disponibilidad; errores en facturación. | M | M |

*Leyenda: B = Bajo, M = Medio, A = Alto.*

---

### 3.3 Amenazas

| ID | Amenaza | Descripción | Activo(s) | Categoría |
|----|---------|-------------|-----------|-----------|
| AM01 | Acceso no autorizado (externo o interno) | Intrusos o empleados que exceden permisos para acceder a datos o sistemas. | A01, A02, A04, A05, A06 | Humana |
| AM02 | Robo o fuga de información (datos personales, ventas) | Sustracción o filtración de datos de clientes o comerciales. | A02, A01, A06, A07 | Humana |
| AM03 | Malware / ransomware | Software malicioso que compromete disponibilidad o confidencialidad. | A04, A05, A01 | Técnica |
| AM04 | Phishing o ingeniería social | Obtención de credenciales (usuarios, OSE) mediante engaño. | A03, A08 | Humana |
| AM05 | Fallo de hardware o red | Avería de servidor, disco, cortes de energía o conectividad. | A04, A05, A01 | Técnica / Natural |
| AM06 | Desastres naturales (inundación, sismo) | Daño físico a equipos y posible pérdida de datos locales. | A04, A05, A01 | Natural |
| AM07 | Error o negligencia del usuario | Configuración errónea, borrado de datos, exposición de credenciales. | A01, A03, A06, A08 | Humana |
| AM08 | Uso indebido o tratamiento no autorizado de datos personales | Tratamiento sin base legal o sin medidas de seguridad (Ley 29733). | A02, A06 | Humana / Organizativa |

---

### 3.4 Vulnerabilidades

| ID | Vulnerabilidad | Descripción | Activo(s) relacionado(s) | Tipo |
|----|----------------|-------------|---------------------------|------|
| V01 | Contraseñas débiles o compartidas | Política de contraseñas inexistente o no aplicada; uso de contraseñas por defecto o compartidas entre usuarios. | A03, A04, A05 | Organizativa / Técnica |
| V02 | Falta de cifrado en tránsito o en reposo | Comunicaciones sin HTTPS; datos sensibles o respaldos sin cifrado. | A01, A02, A06, A04 | Técnica |
| V03 | Ausencia o insuficiencia de respaldos | Respaldos no automatizados, no probados o inexistentes. | A01, A06 | Proceso / Técnica |
| V04 | Permisos excesivos o sin segregación de roles | Usuarios con más privilegios de los necesarios; falta de roles (ej. solo vendedor vs. administrador). | A04, A05, A01 | Técnica / Organizativa |
| V05 | Software o SO desactualizado | Servidor, POS o dependencias sin parches de seguridad. | A04, A05 | Técnica |
| V06 | Almacenamiento de datos personales sin medidas documentadas | Tratamiento de datos de clientes sin política, sin base legal explícita o sin condiciones de seguridad (Ley 29733). | A02, A06 | Organizativa / Proceso |
| V07 | Exposición de credenciales o certificados | Certificado digital o claves OSE en código, logs o frontend. | A03, A04 | Técnica |
| V08 | Falta de segmentación y controles de red | Servicios expuestos innecesariamente; ausencia de firewall o endurecimiento. | A04, A05 | Técnica |
| V09 | Sin registro de auditoría (logs) de acciones sensibles | Imposibilidad de rastrear quién accedió o modificó datos críticos. | A01, A03, A06 | Proceso / Técnica |

---

### 3.5 Cuadro de Ponderación

Criterios usados: **Probabilidad** e **Impacto** en escala 1–5; **Nivel de riesgo** = Probabilidad × Impacto.  
Prioridad: **Crítico** (20–25) > **Alto** (12–19) > **Medio** (6–11) > **Bajo** (1–5).

| ID Riesgo | Activo | Amenaza | Vulnerabilidad | Prob. (1-5) | Impacto (1-5) | Nivel (P×I) | Prioridad |
|-----------|--------|---------|----------------|-------------|---------------|-------------|-----------|
| R01 | A02, A06 | AM01, AM02, AM08 | V02, V04, V06 | 3 | 5 | 15 | Alta |
| R02 | A01, A04, A05, A03 | AM01, AM02 | V01, V04, V08 | 3 | 5 | 15 | Alta |
| R03 | A03, A06 | AM04, AM07 | V01, V07 | 2 | 5 | 10 | Media-Alta |
| R04 | A04, A05, A09 | AM05 | V08, (infra) | 3 | 4 | 12 | Alta |
| R05 | A01, A06, A07 | AM05, AM06 | V03 | 3 | 5 | 15 | Alta |
| R06 | A04, A05, A01 | AM03 | V05, V08 | 2 | 5 | 10 | Media-Alta |
| R07 | A01, A03, A06 | AM07 | V04, V09 | 3 | 4 | 12 | Alta |

---

## 4. Análisis de Vulnerabilidades

### 4.1 Encontrando vulnerabilidades técnicas

Metodología y actividades para identificar vulnerabilidades técnicas en el entorno del sistema Chilalo Shot (o equivalente):

| Método o herramienta | Qué se evalúa | Resultado (hallazgos relevantes) |
|---------------------|---------------|----------------------------------|
| Revisión de configuración de servidor y aplicación | Puertos expuestos, servicios innecesarios, usuarios por defecto, permisos de archivos. | Riesgo de servicios expuestos (ej. consola de BD, puertos de gestión); permisos demasiado amplios en directorios de configuración. |
| Análisis de parches y versiones | SO, servidor web, framework (Spring Boot), dependencias (npm/Maven), versión de Electron. | Posible uso de versiones con CVE conocidos; necesidad de política de actualización y parches. |
| Revisión de controles de acceso y almacenamiento de credenciales | Autenticación (hash de contraseñas, JWT), almacenamiento de certificados y claves OSE, variables de entorno. | Riesgo de contraseñas en texto plano o hash débil; certificados o claves en repositorio o logs (V07). |
| Revisión de cifrado | Uso de HTTPS (TLS), cifrado en base de datos o en respaldos para datos sensibles. | Falta de cifrado en reposo para datos personales o respaldos (V02); obligación de condiciones de seguridad Ley 29733. |
| Revisión de respaldos y recuperación | Existencia, frecuencia y prueba de restauración de respaldos. | Respaldos no automatizados o no probados (V03); impacto directo en R05. |
| Análisis de código y repositorio | Credenciales o datos sensibles en código, mensajes de error que revelen información. | Posible exposición de credenciales OSE o rutas internas (V07). |
| Consideraciones Ley 29733 | Inventario de datos personales, finalidad, base legal, medidas técnicas y organizativas. | Tratamiento de datos de clientes sin política documentada ni medidas explícitas (V06). |

---

### 4.2 Cómo explotar la vulnerabilidad

Escenarios de explotación (con fines formativos) para vulnerabilidades seleccionadas:

| Vulnerabilidad | Escenario de explotación (descripción) | Condiciones necesarias | Impacto esperado si se explota |
|----------------|----------------------------------------|------------------------|--------------------------------|
| V01 (Contraseñas débiles o compartidas) | Un atacante con acceso a la red (o que obtenga una contraseña por phishing) podría intentar inicio de sesión en la aplicación web o POS con credenciales por defecto o débiles (ej. admin/123456). Con un solo usuario comprometido podría acceder a ventas, inventario y, según el rol, a datos de clientes o configuración. | Conocer o adivinar credenciales; acceso a la interfaz de login (red local o expuesta). | Pérdida de confidencialidad e integridad; acceso a datos personales (Ley 29733); posible fraude en ventas. |
| V02 (Falta de cifrado) | Si las comunicaciones entre el navegador y el servidor no usan HTTPS, o si los respaldos de la base de datos se almacenan sin cifrado, un atacante con acceso a la red (MitM) o al almacenamiento podría capturar o copiar datos de clientes, ventas o credenciales. | Acceso a la red de datos o al medio donde se guardan los respaldos. | Pérdida de confidencialidad; incumplimiento de condiciones de seguridad Ley 29733; multas y daño reputacional. |
| V07 (Exposición de credenciales/certificados) | Si el certificado digital o las claves del OSE están en el código fuente, en variables de entorno en texto plano en el servidor, o se registran en logs, cualquier persona con acceso al repositorio, al servidor o a los logs podría usarlos para emitir comprobantes en nombre del negocio o acceder a servicios de SUNAT. | Acceso al repositorio, al servidor o a los archivos de log. | Fraude fiscal, bloqueos por SUNAT, responsabilidad legal y pérdida de confidencialidad de credenciales. |
| V03 (Ausencia de respaldos) | No es una vulnerabilidad “explotable” por un atacante, pero ante un fallo de disco, ransomware o borrado accidental no hay copia recuperable. Un atacante que despliegue ransomware podría cifrar la base de datos y exigir rescate, sabiendo que no hay respaldo probado. | Fallo de hardware, malware o error humano que afecte los datos. | Pérdida total de disponibilidad e integridad del historial; imposibilidad de cumplir con SUNAT y con conservación de datos personales. |

---

### 4.3 Conclusión de la explotación de vulnerabilidades

El análisis de vulnerabilidades técnicas permitió identificar, entre otros, los siguientes hallazgos críticos: (1) riesgo de acceso no autorizado por contraseñas débiles o compartidas (V01); (2) exposición de datos personales y fiscales por falta de cifrado en tránsito o en reposo (V02); (3) exposición de credenciales SUNAT/OSE o certificados en código o logs (V07); (4) pérdida de datos por ausencia o insuficiencia de respaldos (V03); (5) tratamiento de datos personales sin políticas ni condiciones de seguridad documentadas (V06), en contradicción con la Ley 29733.

La explotación de estas vulnerabilidades podría afectar directamente la **confidencialidad** (datos de clientes, credenciales), la **integridad** (manipulación de ventas, inventario o comprobantes) y la **disponibilidad** (indisponibilidad por ransomware o pérdida de datos sin respaldo). En el caso de datos personales, la falta de medidas técnicas y organizativas adecuadas implica incumplimiento de la Ley 29733 y de sus condiciones de seguridad, con posible sanción por la autoridad competente.

Se recomienda: (1) implementar y hacer cumplir una política de contraseñas fuertes y no compartidas, con roles bien definidos (ISO 27001, control de acceso); (2) usar HTTPS en todas las comunicaciones y valorar cifrado en reposo para datos sensibles y respaldos (ISO 27001, cifrado; Ley 29733); (3) no almacenar certificados ni claves OSE en código ni en logs, y usar gestores de secretos o variables seguras (ISO 27032); (4) establecer respaldos automatizados y probar la restauración de forma periódica (ISO 22301, continuidad); (5) documentar el tratamiento de datos personales (finalidad, base legal, medidas de seguridad) y cumplir las condiciones de seguridad exigidas por la Ley 29733; (6) mantener sistemas y dependencias actualizados y reducir superficie de ataque (ISO 27032). Estas medidas permiten priorizar el tratamiento de los riesgos de mayor ponderación (R01, R02, R04, R05, R07) y alinear el proyecto con ISO 27001, ISO 27032 y la normativa de protección de datos personales.

---

## 5. Continuidad del Negocio

*Referente: ISO 22301 (Sistemas de Gestión de Continuidad del Negocio).*

### 5.1 Planes de Continuidad

Los planes de continuidad definen cómo la organización mantiene o recupera sus actividades críticas ante una interrupción. Para Chilalo Shot se consideran los siguientes:

| Plan | Objetivo | Alcance |
|------|----------|---------|
| **Plan de Continuidad del Sistema de Ventas (POS)** | Garantizar que las ventas puedan realizarse aunque falle el sistema central o la red. | Uso del modo offline del POS; registro local de transacciones; sincronización al recuperar conexión. |
| **Plan de Recuperación de Datos (respaldos)** | Recuperar la base de datos y la información crítica ante pérdida o corrupción. | Respaldos automatizados diarios; almacenamiento en ubicación segura o en la nube; prueba de restauración trimestral. |
| **Plan de Continuidad de Facturación Electrónica** | Cumplir con SUNAT aunque haya fallos temporales de conectividad o del OSE. | Procedimiento de emisión diferida; cola de comprobantes pendientes de envío; contacto con OSE y criterios de contingencia. |
| **Plan de Comunicación y Roles en Incidentes** | Saber quién actúa y cómo se comunica un incidente (caída de sistema, brecha de datos). | Responsable técnico y responsable ante clientes/SUNAT; registro de incidentes; escalamiento según severidad. |

---

### 5.2 Estrategias de Continuidad

| Estrategia | Descripción | Aplicación en Chilalo Shot |
|------------|-------------|----------------------------|
| **Redundancia operativa** | Evitar un único punto de fallo en sistemas críticos. | POS con modo offline; respaldos en más de un soporte/ubicación; opción de conexión alternativa (ej. datos móviles) para envío a SUNAT. |
| **Recuperación en tiempo objetivo** | Definir RTO (Recovery Time Objective) y RPO (Recovery Point Objective) por proceso. | RTO ventas: mínimo posible (horas); RTO facturación: antes del cierre del día SUNAT; RPO base de datos: máximo 24 h (respaldos diarios). |
| **Procedimientos documentados** | Pasos claros para activar respaldos, restaurar servicios y reanudar operación. | Documentar: restauración de BD, reactivación del POS tras fallo, envío diferido de comprobantes, contacto OSE/SUNAT. |
| **Capacitación y pruebas** | El personal conoce los procedimientos y se realizan simulacros o pruebas periódicas. | Capacitar a vendedor y administrador en uso offline del POS y en aviso de incidentes; prueba de restauración de respaldos al menos una vez por trimestre. |

---

### 5.3 Análisis de Impacto

El análisis de impacto (BIA) permite valorar las consecuencias de la interrupción de actividades o sistemas críticos, para priorizar la continuidad.

| Actividad / Sistema | Impacto si se interrumpe (breve) | Tiempo máximo tolerable de interrupción (estimado) | Prioridad de recuperación |
|---------------------|----------------------------------|----------------------------------------------------|---------------------------|
| Punto de venta (ventas en mostrador) | No se pueden registrar ventas; pérdida de ingresos y de trazabilidad. | Horas (crítico en horario de apertura). | Muy alta |
| Base de datos (productos, ventas, clientes) | Imposibilidad de consultar precios, stock e historial; riesgo de pérdida definitiva si no hay respaldo. | Recuperación antes de 24–48 h según RPO. | Muy alta |
| Facturación electrónica y envío SUNAT | Incumplimiento tributario; multas; imposibilidad de emitir comprobantes válidos. | Recuperar antes del cierre del día o según plazos SUNAT. | Muy alta |
| Aplicación web (administración, reportes) | No se puede gestionar inventario, promociones ni ver reportes; impacto en gestión, no en venta inmediata. | Días (menor que POS y facturación). | Alta |
| Conectividad (internet en el establecimiento) | POS puede operar en offline; facturación y sincronización se retrasan. | Mitigado por modo offline; recuperar en horas. | Media (mitigada) |

---

### 5.4 Acciones ante Riesgos y Oportunidades

Acciones concretas frente a los riesgos de continuidad y oportunidades de mejora, alineadas al análisis de riesgos (sección 3) y a ISO 22301:

| Riesgo / Oportunidad | Acción propuesta | Responsable |
|----------------------|------------------|-------------|
| **R04 – Indisponibilidad del sistema** | Implementar modo offline en POS; definir y documentar procedimiento de contingencia cuando el servidor o la red fallen. | Equipo técnico / Administrador |
| **R05 – Pérdida de datos sin respaldos** | Establecer respaldos automatizados diarios; almacenar copias en ubicación segura o nube; probar restauración trimestralmente. | Administrador / Propietario |
| **R06 – Ransomware o malware** | Mantener sistemas y antivirus actualizados; restringir permisos y ejecutables; apoyar la recuperación con respaldos limpios. | Equipo técnico |
| **Oportunidad: mejora de resiliencia** | Documentar todos los planes de continuidad y comunicarlos al personal; realizar al menos una prueba de recuperación o simulacro al año. | Propietario / Administrador |
| **Oportunidad: cumplimiento ISO 22301** | Definir alcance de continuidad (ventas, facturación, datos), mantener BIA actualizado y revisar planes anualmente. | Responsable del proyecto / Propietario |

---

## 6. Políticas de Seguridad

Las políticas de seguridad establecen los principios y normas que la organización adopta para proteger la información y los sistemas, en línea con ISO 27001 y la Ley 29733.

| Política | Objetivo | Contenido clave (resumen) |
|----------|----------|---------------------------|
| **Política de control de acceso** | Asegurar que solo personal autorizado acceda a sistemas y datos según su rol. | Usuario único por persona; contraseñas fuertes y cambio periódico; roles (Administrador, Vendedor) con permisos mínimos necesarios; cierre de sesión al ausentarse. |
| **Política de protección de datos personales** | Cumplir la Ley 29733 y garantizar tratamiento legítimo y seguro de datos de clientes y empleados. | Finalidad y base legal del tratamiento; recopilación mínima necesaria; medidas técnicas y organizativas (acceso restringido, cifrado si aplica); derechos del titular; no cesión salvo obligación legal. |
| **Política de respaldos y recuperación** | Evitar pérdida de información crítica y permitir la continuidad. | Respaldos automáticos de BD y configuración crítica; retención y ubicación segura; prueba de restauración periódica; prohibición de almacenar únicamente en el mismo equipo. |
| **Política de uso aceptable y gestión de incidentes** | Uso responsable de sistemas y respuesta ante incidentes. | Uso de equipos y sistemas solo para fines del negocio; prohibición de software no autorizado; reporte de incidentes (fallos, sospecha de acceso no autorizado); registro y escalamiento. |
| **Política de cifrado y comunicaciones** | Proteger datos en tránsito y, cuando corresponda, en reposo. | HTTPS obligatorio en aplicación web y APIs; no transmitir credenciales en claro; cifrado de respaldos que contengan datos sensibles; protección de certificados y claves OSE. |

### 6.1 Cuadro de Ponderación

Cuadro de ponderación que relaciona políticas de seguridad con los riesgos identificados y prioriza su implementación según el nivel de riesgo (sección 3.5):

| Política | Riesgos que mitiga | Nivel de riesgo asociado (máx.) | Prioridad de implementación | Estado sugerido |
|----------|--------------------|---------------------------------|-----------------------------|-----------------|
| Control de acceso | R01, R02, R07 | Alto (15) | 1 – Crítica | Obligatoria desde el despliegue |
| Protección de datos personales (Ley 29733) | R01, AM08 | Alto (15) | 1 – Crítica | Obligatoria desde el despliegue |
| Respaldos y recuperación | R05, R04, R06 | Alto (15) | 1 – Crítica | Obligatoria desde el despliegue |
| Cifrado y comunicaciones | R01, R02, R03 | Alto (15) | 1 – Crítica | Obligatoria desde el despliegue |
| Uso aceptable e incidentes | R02, R06, R07 | Alto (12–15) | 2 – Alta | Documentar y comunicar en fase de operación |

*Estado sugerido: Obligatoria desde el despliegue = debe estar documentada y aplicada al poner en producción el sistema; Documentar y comunicar = formalizar y dar a conocer al personal en un plazo definido.*

---

## 7. Conclusiones

1. **Activos y riesgos:** Se identificaron los activos de información relevantes para Chilalo Shot (datos de clientes, base de datos, credenciales SUNAT/OSE, aplicaciones web y POS, comprobantes electrónicos, procesos y personal). A partir de ellos se derivaron riesgos significativos en confidencialidad, integridad y disponibilidad, con impacto en cumplimiento legal (Ley 29733, SUNAT) y operación del negocio.

2. **Amenazas y vulnerabilidades:** Las amenazas consideradas (acceso no autorizado, robo de información, malware, fallos técnicos, error humano, uso indebido de datos personales) se asocian a vulnerabilidades técnicas y organizativas ya documentadas (contraseñas débiles, falta de cifrado, ausencia de respaldos, exposición de credenciales, tratamiento de datos personales sin medidas documentadas). El análisis de explotación de vulnerabilidades refuerza la necesidad de controles en acceso, cifrado, respaldos y cumplimiento de la Ley 29733.

3. **Continuidad del negocio:** Los planes y estrategias de continuidad (POS offline, respaldos, recuperación de datos, facturación diferida y comunicación en incidentes) permiten hacer frente a los riesgos de indisponibilidad y pérdida de datos. El análisis de impacto (BIA) prioriza la recuperación del punto de venta, la base de datos y la facturación electrónica, con acciones definidas ante los riesgos R04, R05 y R06 y oportunidades de mejora en resiliencia y alineación a ISO 22301.

4. **Políticas de seguridad:** Las políticas propuestas (control de acceso, protección de datos personales, respaldos y recuperación, cifrado y comunicaciones, uso aceptable e incidentes) cubren los riesgos de mayor ponderación. El cuadro de ponderación prioriza su implementación desde el despliegue del sistema, en especial las que garantizan cumplimiento de la Ley 29733 y la protección de datos e infraestructura crítica.

5. **Enfoque normativo y estándares:** El análisis se enmarca en ISO 27001 (SGSI), ISO 31000 (gestión del riesgo), ISO 27032 (ciberseguridad) e ISO 22301 (continuidad del negocio), y en la Ley N° 29733 de protección de datos personales. La aplicación sistemática de los controles y políticas recomendados permite a Chilalo Shot operar el sistema web y POS con un nivel de seguridad adecuado, reducir la exposición a riesgos y sentar las bases para una mejora continua de la seguridad de la información.

---

## Referencias y conceptos del curso

- **Seguridad de la información vs. Seguridad informática:** La seguridad de la información protege la información (en cualquier soporte) garantizando CID; la seguridad informática se enfoca en sistemas y redes.
- **CID:** Confidencialidad (acceso solo autorizado), Integridad (exactitud y completitud), Disponibilidad (acceso cuando se necesita).
- **Ley N° 29733 (Perú):** Principios (consentimiento, finalidad, proporcionalidad, etc.), tipos de tratamiento, condiciones de seguridad y derechos del titular.
- **Estándares:** ISO 27001 (SGSI), ISO 31000 (riesgos), ISO 27032 (ciberseguridad), ISO 22301 (continuidad).

---

**Fecha:** _______________  
**Versión:** 1.0  
**Elaborado por:** _______________  
**Revisado por:** _______________
