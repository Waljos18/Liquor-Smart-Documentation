# TRABAJO ACADÉMICO APLICADO (TAA)

## Sistema Web de Gestión de Ventas e Inventario con IA aplicado a la licorería Chilalo Shot

**Proyecto:** Chilalo Shot
**Código:** PROY-LICOR-PIURA-2025-001
**Fecha:** Enero 2025

---

# INTRODUCCIÓN

Este documento es el Trabajo Académico Aplicado (TAA) que describe la investigación y el diseño de una solución tecnológica para la licorería Chilalo Shot, negocio familiar ubicado en Piura, Perú. El punto de partida fue una observación concreta: los negocios pequeños de este rubro, que suelen operar con uno o dos empleados, rara vez cuentan con herramientas de gestión adecuadas a su escala, y eso termina costándoles más de lo que parece a primera vista.

**¿Qué se investigó?** Se revisó a fondo cómo trabaja actualmente Chilalo Shot: cómo registra sus ventas, cómo lleva (o más bien no lleva) el control del inventario, qué pasa con los comprobantes electrónicos que exige SUNAT y por qué, hasta ahora, ninguna solución ha funcionado de forma duradera. El diagnóstico fue bastante claro: los procesos manuales son el principal obstáculo para el crecimiento del negocio.

**¿Por qué este trabajo?** Porque las pérdidas que genera operar sin sistema son concretas y cuantificables. Se estimó que Chilalo Shot pierde alrededor de S/. 33,000 al año entre inventario descontrolado, multas por no emitir boletas electrónicas, ventas que se pierden por falta de stock y tiempo que se desperdicia en tareas que un sistema podría automatizar. No es una cifra menor para un negocio de esa escala.

**Objetivos:** El propósito central es diseñar e implementar un sistema web y punto de venta con inteligencia artificial que permita manejar ventas, inventario, facturación electrónica y promociones de forma integrada, mejorando la operación sin complicar la vida de quienes lo usan a diario.

**¿Cómo se hizo?** A partir del análisis de los documentos del negocio, la normativa vigente de SUNAT, entrevistas con los stakeholders e identificación de requisitos funcionales y no funcionales. También se evaluaron las causas raíz del problema y se compararon distintas alternativas de solución antes de llegar a la propuesta final.

**Contenido de los capítulos:**

- **Capítulo I - Análisis del Negocio:** Describe la organización Chilalo Shot: su historia, visión, misión, organigrama, análisis FODA, necesidades identificadas, requisitos del sistema, análisis del problema y la propuesta de solución con sus alternativas evaluadas.
- **Capítulo II - Planificación del Proyecto:** Explica el enfoque de gestión elegido (Scrum combinado con Cascada para el modelado), la arquitectura del software, los artefactos a usar, y toda la planificación: alcance, objetivos, beneficios, cronograma, interesados, supuestos, restricciones, factores críticos de éxito, riesgos y gestión de comunicaciones.

---

# CAPÍTULO I: ANÁLISIS DEL NEGOCIO

## 1. GENERALIDADES

En este capítulo se presenta el análisis del negocio de Chilalo Shot, la organización cliente para la que se diseñará y construirá el **Sistema Web de Gestión de Ventas e Inventario con IA aplicado a la licorería Chilalo Shot**. El análisis abarca desde la comprensión de cómo funciona el negocio hoy, pasando por sus necesidades reales, hasta llegar a la propuesta concreta de solución tecnológica que se desarrollará como proyecto.

---

## 2. DESCRIPCIÓN DE LA ORGANIZACIÓN

Chilalo Shot es una licorería pequeña ubicada en la ciudad de Piura, Perú. Funciona como negocio familiar con uno o dos empleados, donde habitualmente el propio dueño trabaja en el local. Se dedica principalmente a vender bebidas alcohólicas —cervezas, vinos, licores, whiskies— y productos complementarios, con atención presencial a clientes del sector. Cuenta con RUC 10028596796 y lleva funcionando bajo su administración actual desde abril de 2023.

Como ocurre con muchos negocios de este tipo, Chilalo Shot acumula problemas que nunca se resolvieron formalmente: las ventas se registran en cuadernos, no hay manera de saber cuánto stock queda sin revisar físicamente, no se emiten comprobantes electrónicos como exige SUNAT, y no existe ningún mecanismo real para fidelizar clientes ni para aplicar promociones de forma ordenada. Todo eso genera pérdidas concretas y limita las posibilidades de crecer o competir con negocios más tecnificados.

---

## 3. HISTORIA DE LA ORGANIZACIÓN

El local fue adquirido por el dueño actual en 2023, aunque ya venía operando unos dos años antes bajo otra administración. Desde ese cambio, el negocio siguió adelante, pero también fueron acumulándose problemas operativos que no se resolvieron formalmente. La siguiente línea de tiempo resume los momentos más importantes desde el inicio del establecimiento hasta el estado actual:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LÍNEA DE TIEMPO - CHILALO SHOT                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ~2021 ───► INICIO DE OPERACIONES                                           │
│             Apertura del establecimiento (gestión anterior).                 │
│             Aproximadamente dos años de funcionamiento como licorería.        │
│                                                                             │
│  2023 ────► ADQUISICIÓN POR EL DUEÑO ACTUAL                                 │
│             El propietario actual adquiere la licorería.                     │
│             Continuidad del negocio bajo nueva administración.                │
│             Operación desde entonces hasta la actualidad.                     │
│                                                                             │
│  2023-2025 ► CONSOLIDACIÓN Y DETECCIÓN DE NECESIDADES                        │
│             Operación con procesos manuales (cuadernos, sin sistema).        │
│             Identificación de problemas: multas SUNAT, inventario descontrolado. │
│             Búsqueda de soluciones (Excel, POS genérico sin éxito).         │
│                                                                             │
│  2026 ────► ESTADO ACTUAL - PROYECTO DE TRANSFORMACIÓN                      │
│             Definición de requerimientos para licorería pequeña.             │
│             Inicio del proyecto de Sistema Web de Gestión de Ventas e Inventario con IA. │
│             Objetivo: Digitalización completa de operaciones.                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 4. VISIÓN EMPRESARIAL

**"Ser la licorería líder en Piura reconocida por su servicio ágil, cumplimiento normativo y uso de tecnología innovadora que mejora la experiencia del cliente y la eficiencia operativa."**

Esta visión marca hacia dónde quiere llegar Chilalo Shot. No es solo una declaración de intenciones: plantea un negocio que se diferencia por cómo atiende al cliente y cómo gestiona sus operaciones, con la tecnología como herramienta concreta de mejora, no como un lujo reservado para empresas grandes.

---

## 5. MISIÓN EMPRESARIAL

**"Ofrecer a nuestros clientes una amplia variedad de bebidas de calidad con un servicio ágil y profesional, cumpliendo cabalmente con las normativas fiscales, mediante procesos eficientes y tecnología que optimice nuestra gestión, generando valor para clientes, empleados y la comunidad."**

La misión expresa lo que Chilalo Shot hace y para quién lo hace. Hay tres elementos centrales: el producto (bebidas de calidad), la forma de entregarlo (ágil y profesional) y el marco operativo en que trabaja (cumplimiento normativo, eficiencia). Es una misión que reconoce que operar bien no es solo vender, sino hacerlo de forma ordenada y con responsabilidad.

---

## 6. ORGANIGRAMA TIPO MOF

El organigrama de Chilalo Shot refleja su estructura real: es simple, con tres niveles jerárquicos y pocas áreas, algo que corresponde exactamente a cómo funciona un negocio familiar de esta escala. El **Área de Ventas/Caja** es donde se concentra la mayor parte de la actividad diaria y, por tanto, donde la solución tecnológica tendrá mayor impacto.

**Figura.** Organigrama tipo MOF – Chilalo Shot (3 niveles). Elaborado a partir de `integrador 3/diagramas/Organigrama_MOF_Chilalo_Shot.puml`. Exportar a PNG/SVG desde [PlantUML](https://www.plantuml.com/plantuml/uml) para incluir la figura en el documento final.

```
                         ┌─────────────────────────┐
                         │   GERENCIA / DUEÑO     │
                         │   (Administración)      │
                         └────────────┬────────────┘
                                       │
           ┌───────────────────────────┼───────────────────────────┐
           │                           │                           │
           ▼                           ▼                           ▼
  ┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
  │  VENTAS / CAJA  │       │ ALMACÉN /       │       │ CONTABILIDAD /  │
  │                 │       │ INVENTARIO      │       │ FINANZAS        │
  │ ★ Área donde   │       │                 │       │                 │
  │   se ejecuta    │       │                 │       │                 │
  │   el Proyecto   │       │                 │       │                 │
  └─────────────────┘       └─────────────────┘       └─────────────────┘
```

El Área de Ventas/Caja concentra las tareas más críticas del día a día: atender al cliente, procesar el cobro, registrar la venta, emitir comprobantes, aplicar descuentos cuando corresponde y actualizar el stock. Todo eso hoy se hace a mano o directamente no se hace, lo que convierte a esta área en el punto de mayor impacto para la solución propuesta.

---

## 7. ANÁLISIS FODA

| **FORTALEZAS** (Internas - Ventaja competitiva) | **DEBILIDADES** (Internas - Desventaja) |
|------------------------------------------------|----------------------------------------|
| Ubicación estratégica en zona de alto tráfico de Piura | Procesos manuales obsoletos (cuadernos, sin sistema informático) |
| Conocimiento del cliente y relación cercana con la comunidad | Personal reducido (1-2 empleados) con múltiples funciones |
| Experiencia acumulada en el sector de bebidas | Incumplimiento normativo SUNAT por falta de facturación electrónica |
| | |
| **OPORTUNIDADES** (Externas - Aprovechar) | **AMENAZAS** (Externas - Riesgo) |
| Creciente exigencia de comprobantes electrónicos (mercado formal) | Competencia de licorerías con sistemas automatizados |
| Disponibilidad de tecnologías accesibles (cloud, IA, herramientas gratuitas) | Fiscalización creciente de SUNAT y multas por incumplimiento |
| Mercado de licorerías pequeñas en Piura sin soluciones adecuadas | Obsolescencia de métodos manuales frente a digitalización del comercio |

---

## 8. IDENTIFICACIÓN DE LAS NECESIDADES (Problema u Oportunidad)

La situación de Chilalo Shot mezcla un problema concreto con una oportunidad que no conviene ignorar. El problema es que hoy trabajan con métodos que generan errores, demoras y pérdidas que se acumulan mes tras mes. Las ventas se anotan a mano en cuadernos, lo que hace prácticamente imposible tener información confiable sobre cuánto se vendió, qué productos rotan más o cuáles están próximos a vencerse. El inventario no se controla en tiempo real: se agotan los productos que más piden los clientes y al mismo tiempo hay stock parado de artículos de baja rotación. Y sin comprobantes electrónicos, SUNAT llega con multas que el negocio tampoco puede sostener.

Pero al mismo tiempo existe una oportunidad real. La tecnología que antes estaba reservada para empresas grandes hoy está disponible a costos que un negocio pequeño puede asumir. Con un sistema bien diseñado, Chilalo Shot podría reducir el tiempo de atención por venta de 3–5 minutos a unos 30 o 45 segundos, evitar las pérdidas mensuales por inventario descontrolado (estimadas en S/. 800 al mes), cumplir con SUNAT sin complicaciones y tomar mejores decisiones de compra con datos reales. La propuesta de solución busca atender ambas caras de este escenario: resolver el problema y aprovechar la oportunidad de transformación.

---

## 9. ELICITACIÓN DE REQUISITOS

| ID | Tipo | Requisito | Descripción |
|----|------|-----------|-------------|
| RF-01 | Funcional | Sistema de Punto de Venta (POS) | Permitir ventas rápidas con búsqueda por código de barras, nombre o categoría; cálculo automático de totales; múltiples formas de pago; impresión de tickets. |
| RF-02 | Funcional | Control de inventario en tiempo real | Gestión de productos con stock actual, mínimo y máximo; actualización automática con cada venta; alertas de stock bajo y productos próximos a vencer. |
| RF-03 | Funcional | Facturación electrónica SUNAT | Emisión de boletas y facturas electrónicas; integración con OSE; generación de XML y PDF; consulta de estado de comprobantes. |
| RF-04 | Funcional | Gestión de promociones y packs | Creación de packs, descuentos por volumen (2x1, lleva 3 paga 2); promociones por categoría y fecha; aplicación automática durante la venta. |
| RF-05 | Funcional | Reportes y dashboard | Dashboard con ventas del día/semana/mes; productos más vendidos; reportes de inventario; exportación a Excel/PDF. |
| RF-06 | Funcional | Recomendaciones con IA | Sugerencias de productos complementarios durante la venta basadas en historial de compras. |
| RF-07 | Funcional | Predicción de demanda | Alertas de productos que se agotarán; sugerencias de cantidad a comprar basadas en tendencias. |
| RF-08 | Funcional | Programa de fidelización | Registro de clientes; sistema de puntos; canje por descuentos. |
| RF-09 | Funcional | Modo offline POS | Funcionalidad básica para operar sin conexión temporal; sincronización al restablecer internet. |
| RNF-01 | No Funcional | Usabilidad | Interfaz intuitiva para uso con 1-2 personas; curva de aprendizaje mínima; atajos de teclado. |
| RNF-02 | No Funcional | Rendimiento | Tiempo de respuesta de APIs menor a 500ms; venta completada en menos de 45 segundos. |
| RNF-03 | No Funcional | Seguridad | Autenticación JWT; control de roles (Administrador, Vendedor); encriptación de datos sensibles. |
| RNF-04 | No Funcional | Disponibilidad | Sistema disponible 99% del tiempo; respaldo automático de datos. |
| RNF-05 | No Funcional | Compatibilidad | Acceso desde navegador web; aplicación POS en Windows; opcional: app móvil Android. |

---

## 10. ANÁLISIS (del problema u oportunidad)

### 10.1 Definición del Problema u Oportunidad

El problema central es operar con procesos manuales que ya no son sostenibles frente a las exigencias actuales del mercado y la normativa fiscal. El negocio pierde dinero, tiempo y clientes precisamente porque no cuenta con un sistema que automatice lo que hoy se hace a mano. La oportunidad, en cambio, está en aprovechar tecnología accesible —incluida la inteligencia artificial— para transformar esas operaciones y darle a Chilalo Shot las herramientas que necesita para competir y crecer dentro de su sector.

### 10.2 Comprensión de las Causas Raíz

| Causa Raíz | Descripción |
|------------|-------------|
| Ausencia de tecnología adecuada | Sistemas POS comerciales son costosos y complejos para negocios con 1-2 empleados; no existen soluciones integrales a precios accesibles. |
| Limitaciones de recursos humanos | El personal debe realizar ventas, inventario y facturación simultáneamente; la información excede la capacidad de gestión manual. |
| Desconocimiento normativo | Requisitos de SUNAT para facturación electrónica son complejos; falta de asesoría y resistencia al cambio. |
| Falta de visibilidad de datos | Información dispersa en cuadernos y memoria; imposibilidad de análisis y decisiones basadas en datos. |
| Limitaciones financieras | Márgenes ajustados; priorización de gastos operativos sobre tecnología; ROI incierto percibido. |

### 10.3 Evaluación del Impacto

| Dimensión | Impacto |
|-----------|---------|
| **Financiero** | Pérdidas de S/. 2,750/mes (S/. 33,000/año): inventario S/. 800, multas SUNAT S/. 250, ventas perdidas S/. 1,200, ineficiencia S/. 300, errores S/. 200 |
| **Operativo** | 2-3 horas/día en tareas manuales; tiempo de venta 3-5 min vs. 30 seg óptimo; precisión de inventario ~70% |
| **Normativo** | Riesgo de multas S/. 1,000-3,000; exclusión del mercado corporativo que requiere facturas |
| **Cliente** | Tiempos de espera prolongados; productos no disponibles (15-20 clientes/semana); falta de comprobantes |

### 10.4 Identificación de Stakeholders

| Stakeholder | Interés | Necesidad Principal |
|-------------|---------|---------------------|
| Dueño/Propietario | Maximizar rentabilidad; reducir carga de trabajo | Sistema simple, económico, cumplimiento SUNAT automático |
| Empleado/Vendedor | Facilidad de uso; menos estrés | Interfaz intuitiva; ventas rápidas |
| Clientes | Atención rápida; productos disponibles; comprobantes | Tiempo de espera reducido; disponibilidad; boletas/facturas |
| SUNAT | Cumplimiento normativo | Comprobantes electrónicos según normativa |
| Equipo de Desarrollo | Entregar solución de calidad | Requerimientos claros; feedback del cliente |

---

## 11. PROPUESTA DE SOLUCIÓN

La propuesta de solución atiende la situación desde tres ángulos complementarios:

### 11.1 Perspectiva de Procesos

| Proceso Actual | Proceso Propuesto |
|----------------|-------------------|
| Ventas registradas en cuaderno manualmente | POS digital con registro automático; tiempo de venta 30-45 segundos |
| Inventario sin control en tiempo real | Sistema con actualización automática; alertas inteligentes; predicción de demanda |
| Sin emisión de comprobantes electrónicos | Integración SUNAT; emisión automática de boletas y facturas |
| Promociones inexistentes o manuales | Módulo de promociones y packs con aplicación automática |
| Decisiones por intuición | Reportes analíticos; insights de IA para optimización |

### 11.2 Perspectiva de Personas

| Aspecto | Solución |
|---------|----------|
| Usuarios | Capacitación simplificada; interfaz diseñada para 1-2 personas; roles Administrador y Vendedor |
| Reducción de carga | Automatización de cálculos, registro y facturación; sugerencias de IA para decisiones |
| Adopción | UI/UX intuitiva; curva de aprendizaje mínima; soporte durante implementación |

### 11.3 Perspectiva de Infraestructura Tecnológica

| Componente | Especificación |
|------------|----------------|
| **Hardware** | Computadora/tablet para POS; lector de código de barras opcional (USD 30); impresora térmica opcional (USD 80) |
| **Software** | Sistema web React.js; POS Electron; Backend Spring Boot; Base de datos PostgreSQL |
| **Servicios TIC** | Hosting cloud (Render/Railway tier gratuito); Base de datos cloud (Supabase/Neon); OSE para SUNAT; Servicio de IA (Python/FastAPI) |
| **App Móvil** | Android con Kotlin + Firebase (opcional, fases posteriores) |

La arquitectura sigue un modelo cliente-servidor con API REST, sincronización en tiempo real y modo offline básico en el POS para cubrir cortes de conexión eventuales.

---

## 12. FACTIBILIDAD DEL PROYECTO

Antes de comprometerse con un proyecto, vale la pena preguntarse si es posible ejecutarlo, si la organización puede asimilarlo y si económicamente conviene. A eso apunta el análisis de factibilidad: dar una respuesta fundamentada desde tres dimensiones —técnica, operativa y económica— que sustenten la decisión de avanzar.

---

### 12.1 Recursos tecnológicos actuales y factibilidad técnica

**Evaluación de los recursos tecnológicos**

Lo primero es revisar con qué cuenta hoy Chilalo Shot y si eso es suficiente para implementar la solución sin inversiones desproporcionadas:

| Recurso / Aspecto | Estado actual en Chilalo Shot | ¿Permite ejecutar el proyecto? |
|-------------------|-------------------------------|--------------------------------|
| **Herramientas (software de usuario)** | Uso de Windows; sin sistema de gestión actual. | **Sí.** Cliente web y POS con Electron son compatibles con Windows; no se requieren licencias adicionales de oficina. |
| **Software (plataforma)** | Sin servidores ni infraestructura propia. | **Sí.** Solución en la nube (Render, Supabase/Neon) elimina necesidad de servidores locales; stack React, Spring Boot, PostgreSQL y FastAPI se alojan en servicios cloud de tier gratuito. |
| **Hardware** | 1 PC o laptop en el establecimiento; posibilidad de tablet. | **Sí.** El sistema corre en equipo estándar; opcional: lector de código de barras (USD 30) e impresora térmica (USD 80). |
| **Infraestructura tecnológica** | Conectividad internet en zona urbana de Piura (residencial o comercial). | **Sí.** Suficiente para sistema web y sincronización con SUNAT; el POS incluye modo offline para cortes breves. |
| **Integración con terceros** | Requiere OSE para facturación electrónica SUNAT. | **Sí.** OSE disponibles en el mercado (Nubefact, Fact, etc.) con APIs documentadas; integración técnica estándar. |

**Identificación de riesgos tecnológicos**

No todo saldrá sin complicaciones, por eso también se anticipan los posibles problemas y cómo enfrentarlos:

| Riesgo tecnológico | Descripción | Mitigación |
|--------------------|-------------|------------|
| **Cortes de internet prolongados** | Sin conexión, la facturación electrónica y la sincronización se retrasan. | Modo offline en POS; cola de comprobantes para emitir al restablecer conexión; uso de datos móviles como respaldo. |
| **Cambios en APIs de SUNAT o OSE** | Actualizaciones normativas o del proveedor OSE pueden requerir ajustes en el sistema. | Diseño modular de integración; documentación de APIs; plan de pruebas ante actualizaciones. |
| **Límites de tier gratuito en cloud** | Servicios gratuitos pueden tener cuotas de uso o disponibilidad limitada. | Monitoreo de uso; plan de migración a plan de pago bajo si crece el volumen; alternativas (Railway, Neon) ya identificadas. |
| **Falla de equipo en punto de venta** | PC o laptop dañada impide operar el POS. | Sistema accesible desde navegador; posibilidad de usar otro dispositivo temporalmente; respaldo de datos en la nube. |

**Conclusión técnica:** La infraestructura que tiene Chilalo Shot es suficiente para implementar el sistema sin requerir grandes inversiones. Los riesgos son reales pero manejables con las medidas señaladas. La factibilidad técnica es **alta**.

---

### 12.2 Recursos humanos y factibilidad operativa

**Evaluación de las habilidades de los colaboradores**

El sistema tiene que poder ser usado por personas sin formación técnica especializada. Por eso, antes de diseñarlo, conviene revisar qué tan preparado está el equipo de Chilalo Shot para adoptarlo:

| Colaborador | Habilidades actuales | Necesidad para el sistema | Valoración |
|-------------|----------------------|---------------------------|------------|
| **Dueño / Administrador** | Gestión del negocio, venta, manejo básico de PC/celular. | Uso del POS, reportes, configuración básica, emisión de comprobantes. | **Adecuada.** La interfaz se diseña para usuarios no técnicos; capacitación corta y documentación permiten asimilar la solución. |
| **Empleado / Vendedor** | Atención al cliente, venta presencial, uso de cuaderno o calculadora. | Registro de ventas en POS, consulta de precios y stock, aplicación de promociones. | **Adecuada.** Tareas acotadas; curva de aprendizaje mínima (RNF-01); soporte en puesta en marcha. |

El equipo de desarrollo se encargará del despliegue y el soporte técnico inicial, de modo que nadie en el negocio necesita saber programar ni administrar servidores.

**Análisis de la estructura organizacional**

| Aspecto estructural | Situación en Chilalo Shot | Adecuación al proyecto |
|--------------------|---------------------------|-------------------------|
| **Tamaño** | El negocio opera con una o dos personas: el dueño actúa como gerente y, en algunos turnos, cuenta con un empleado en ventas y caja. | El sistema fue concebido para negocios de esta escala. No requiere configurar múltiples departamentos ni estructuras jerárquicas complejas; con dos perfiles de usuario queda cubierta toda la operación. |
| **Roles** | El dueño gestiona y supervisa el negocio; el vendedor atiende directamente al cliente y opera la caja. | Los roles del sistema —Administrador y Vendedor— encajan de forma natural con cómo ya trabaja el equipo. No se necesita ninguna reestructuración: solo asignar el perfil correspondiente a cada persona. |
| **Área de impacto** | La operación diaria se concentra en el área de Ventas/Caja, donde el proyecto tendrá su mayor efecto (ver organigrama, §6). | Al enfocarse en una sola área, la implementación resulta más sencilla, el seguimiento más directo y la resistencia al cambio menor, lo que favorece una adopción rápida y sostenida. |
| **Toma de decisiones** | El dueño toma todas las decisiones de forma directa, sin depender de aprobaciones externas ni otras áreas. | Esa centralización juega a favor del proyecto: permite definir prioridades, organizar los tiempos de capacitación y responder a imprevistos con agilidad, sin capas intermedias de aprobación. |

**Evaluación de procesos, actividades y tareas impactadas por la solución**

| Proceso / Actividad / Tarea | Situación actual | Impacto de la solución |
|-----------------------------|------------------|-------------------------|
| **Registro de ventas** | Anotación manual en cuaderno; cálculo manual de totales. | Sustituido por POS digital; registro automático; tiempo de venta reducido de 3–5 min a 30–45 s. |
| **Consulta de precios y stock** | Memoria o búsqueda manual; sin visibilidad en tiempo real. | Consulta inmediata en POS; alertas de stock bajo; sugerencias de productos (IA). |
| **Emisión de comprobantes** | No se emiten o se hace de forma irregular; multas SUNAT. | Emisión electrónica integrada; cumplimiento normativo automático. |
| **Control de inventario** | Inexistente o en Excel disperso; sin alertas. | Inventario en tiempo real; alertas y predicción de demanda; reportes de productos próximos a vencer. |
| **Aplicación de promociones** | Manual o inexistente. | Módulo de promociones y packs; aplicación automática en la venta. |
| **Reportes y análisis** | No hay reportes sistemáticos; decisiones por intuición. | Dashboard y reportes exportables; insights para compras y ventas. |

Los procesos más afectados son precisamente los que mayor carga generan hoy. Al simplificarlos o automatizarlos, la adopción del sistema se vuelve más natural para el personal.

**Conclusión operativa:** El personal tiene el perfil adecuado para aprender a usar el sistema con capacitación básica y soporte acotado. La estructura de Chilalo Shot se adapta bien al proyecto sin necesidad de cambios organizacionales. La factibilidad operativa es **alta**.

---

### 12.3 Análisis costo-beneficio y factibilidad económica

**¿Vale la pena económicamente?**

Sí. Con el enfoque de desarrollo propuesto —software de código abierto, hosting en nube con tiers gratuitos e integración con SUNAT a través de un OSE— los costos de implementación son muy bajos en comparación con los beneficios que se esperan obtener.

**Análisis de costos**

Presupuesto detallado de todos los costos asociados al proyecto:

| Rubro | Concepto | Costo estimado (USD) | Notas |
|-------|----------|----------------------|-------|
| **Software** | Licencias de desarrollo y producción | 0 | React, Spring Boot, PostgreSQL, FastAPI; código abierto. |
| **Software** | Hosting y base de datos cloud | 0 | Tier gratuito (Render, Supabase/Neon). |
| **Software** | OSE / facturación electrónica SUNAT | 0–30/mes | Según proveedor; existen opciones gratuitas o de bajo costo. |
| **Equipos** | Uso de PC/laptop existente | 0 | No se exige equipo nuevo. |
| **Equipos** | Lector de código de barras (opcional) | 30 | Una sola vez. |
| **Equipos** | Impresora térmica (opcional) | 80 | Una sola vez. |
| **Otros** | Dominio, certificado (opcional) | 10–20 | Una sola vez. |
| **Mano de obra** | Desarrollo | 0 | Proyecto académico. |
| **Capacitación** | Tiempo del personal | In kind | 1–2 sesiones cortas; asumido por el negocio. |
| **Total inicial (escenario típico)** | | **30–150** | Aprox. S/. 120–600. |
| **Total recurrente (mensual)** | | **0–30** | Según OSE elegido. |

**Análisis de beneficios**

Estimación de los beneficios esperados, tanto tangibles como intangibles:

| Tipo | Beneficio | Estimación (anual) / Descripción |
|------|-----------|-----------------------------------|
| **Tangible** | Reducción de pérdidas por inventario descontrolado | S/. 9,600 |
| **Tangible** | Evitar multas SUNAT por falta de comprobantes | S/. 3,000 |
| **Tangible** | Ventas recuperadas por menor desabastecimiento | S/. 14,400 |
| **Tangible** | Ganancia por mayor eficiencia y menos errores | S/. 6,000 |
| **Tangible** | **Total beneficios tangibles estimados** | **S/. 33,000/año** |
| **Intangible** | Cumplimiento normativo y menor estrés fiscal | Mejor relación con SUNAT; tranquilidad operativa. |
| **Intangible** | Imagen de negocio formal y tecnificado | Atractivo para clientes corporativos y exigentes. |
| **Intangible** | Decisiones basadas en datos (reportes, IA) | Mejor compra y surtido; menor desperdicio. |
| **Intangible** | Experiencia del cliente (menor tiempo de espera) | Mayor satisfacción y posible fidelización. |

**Cálculo costo-beneficio y viabilidad financiera**

| Indicador | Cálculo | Resultado |
|-----------|---------|-----------|
| **Costo total de implementación (máximo)** | USD 150 ≈ S/. 600 | Inversión única acotada. |
| **Beneficios anuales (tangibles)** | Según análisis de impacto (§10.3) | S/. 33,000/año |
| **Relación beneficio/costo (año 1)** | 33,000 / 600 | **55:1** (los beneficios son 55 veces el costo inicial en el primer año). |
| **Periodo de recuperación (payback)** | 600 / (33,000/12) | **Menos de 1 mes**. |
| **Viabilidad financiera** | Beneficios > Costos; payback muy corto | **Viable.** El proyecto es financieramente rentable. |

**Conclusión económica:** Los números son elocuentes. La inversión es mínima, el retorno llega en menos de un mes y los beneficios anuales proyectados superan ampliamente el costo de implementación. La factibilidad económica es **alta**.

---

### Conclusión de la factibilidad del proyecto

Mirando las tres dimensiones en conjunto, el panorama es claro: el proyecto es técnicamente posible con la infraestructura disponible, operativamente viable dado el perfil del equipo y la estructura del negocio, y económicamente rentable con una relación costo-beneficio muy favorable. No hay una sola dimensión que plantee un obstáculo insalvable. **El proyecto es factible** y este análisis respalda la decisión de avanzar con su implementación.

---

## 13. ALTERNATIVAS A SOLUCIÓN PROPUESTA

Se evaluaron tres caminos posibles antes de definir la solución final. A continuación se describe cada uno y se fundamenta la elección.

**Alternativa 1: Sistema POS Comercial de Marca (por ejemplo Tiendita, Fact, Siigo).** La idea sería adquirir un sistema POS ya hecho, con facturación electrónica incluida, soporte técnico y actualizaciones del proveedor. La ventaja es que funciona desde el primer día sin necesidad de desarrollo propio. El problema es el costo: entre USD 800 y 1 500 de inversión inicial más una suscripción mensual de USD 30 a 80, y encima sin adaptarse a las particularidades de una licorería pequeña ni incorporar inteligencia artificial. Para un negocio con los márgenes de Chilalo Shot, ese gasto recurrente es difícil de sostener. Por eso **no se recomienda** esta alternativa.

**Alternativa 2: Hoja de cálculo (Excel o Google Sheets) con servicio de facturación externa.** Llevar el inventario y las ventas en planillas y contratar un OSE por separado para emitir comprobantes. Es la opción más barata al inicio —entre USD 50 y 150— y familiar para la mayoría de usuarios. Pero escala muy mal: los errores son frecuentes, no hay control en tiempo real, no reduce el tiempo de venta y exige una disciplina manual constante que termina siendo tan problemática como el cuaderno. Se considera una **solución temporal** que no resuelve el problema de fondo.

**Alternativa 3: Desarrollo a medida (solución propuesta).** Un sistema construido específicamente orientado a licorerías pequeñas, con POS, inventario, facturación SUNAT, promociones e inteligencia artificial integrados desde el diseño. El costo de implementación es muy bajo en el contexto del proyecto académico (USD 30 a 150 en hardware opcional más servicios en tier gratuito), el código queda en manos del negocio y el sistema puede crecer con él. El único punto en contra es que requiere unas 14 semanas de desarrollo y acompañamiento del equipo al inicio. Sin embargo, la relación costo-beneficio es imbatible y la personalización para el contexto de una licorería en Piura marca la diferencia. Es la **alternativa recomendada**.

En términos de costos comparativos: la alternativa 1 supone entre USD 800 y 1 500 iniciales más USD 30–80/mes; la alternativa 2, entre USD 50 y 150 iniciales más USD 20–50/mes; y la alternativa 3, entre USD 30 y 150 iniciales sin costo recurrente gracias al uso de servicios en tier gratuito. La opción 3 es la más conveniente para Chilalo Shot en todos los aspectos que importan.

---

# CAPÍTULO II: PLANIFICACIÓN DEL PROYECTO

## 2.1 Enfoque de Gestión del Proyecto y del Ciclo de Vida a Aplicar

Para este proyecto se adoptó una estrategia que combina dos enfoques de forma deliberada: uno para administrar el proyecto y otro para construir el software. No son incompatibles; al contrario, se complementan bien cuando se entiende qué problema resuelve cada uno dentro del contexto del **Sistema Web de Gestión de Ventas e Inventario con IA aplicado a la licorería Chilalo Shot**.

### A. Gestión del Proyecto: Marco de Trabajo Scrum

La administración de los recursos, el control del cronograma y la interacción con los interesados se regirá bajo Scrum. Este marco es adecuado porque el proyecto implica cierto nivel de incertidumbre: los requerimientos del dueño pueden ajustarse conforme ve funcionar el sistema, y la priorización entre módulos depende de lo que más impacte al negocio en cada momento.

- **Ciclo de Trabajo:** Sprints fijos de 2 semanas.
- **Control de Avance:** Product Backlog (Pila de Producto) y Sprint Backlog para monitorear el progreso de las tareas.
- **Roles de Gestión:**
  - **Product Owner:** Representante del Dueño/Propietario de Chilalo Shot, encargado de priorizar funcionalidades (POS, inventario, facturación SUNAT, promociones, IA) según el valor para el negocio.
  - **Scrum Master:** Responsable de facilitar el trabajo del equipo y resolver los impedimentos que frenen el avance.

### B. Modelado e Ingeniería del Software: Metodología en Cascada (Waterfall)

Para la parte técnica —diseño de base de datos, arquitectura, modelo de clases— se aplica un enfoque secuencial. La razón es directa: cuando un sistema maneja ventas, stock y comprobantes fiscales, no se puede improvisar la estructura de datos. Un error en el modelo al inicio cuesta mucho más corregirlo una vez que ya hay código escrito.

- **Secuencialidad del Modelado:** Ningún módulo entra en desarrollo hasta que su Modelo de Base de Datos y Diagrama de Clases hayan sido finalizados y validados.
- **Ciclo de Ingeniería:** Requisitos → Análisis → Diseño (Modelado) → Implementación → Pruebas.

---

## 2.2 Justificación del Enfoque del Proyecto a Aplicar

La elección de este enfoque híbrido no es arbitraria. Responde directamente a las necesidades del negocio de Chilalo Shot y a los riesgos concretos que se quieren evitar.

### 1. Alineación con la Sostenibilidad Financiera (Reducción de Pérdidas y Cumplimiento SUNAT)

Chilalo Shot necesita resultados pronto. Cada mes sin sistema sigue perdiendo plata por multas y por inventario descontrolado, y el negocio no puede darse ese lujo indefinidamente.

- **Justificación de Negocio:** Scrum permite priorizar en los primeros Sprints el módulo de POS y la integración con SUNAT. En lugar de esperar varios meses por un sistema completo (como ocurriría con un enfoque 100% Cascada), el dueño tendrá en un plazo acotado herramientas funcionales para registrar ventas y emitir comprobantes, acelerando el retorno de inversión y reduciendo el riesgo de multas más rápido.

### 2. Alineación con la Integridad de Datos y Cumplimiento Normativo

Los comprobantes electrónicos y el control de inventario requieren datos precisos y trazables. Un error puede derivar en sanciones de SUNAT o en comprobantes rechazados.

- **Justificación de Negocio:** Usar Waterfall para el modelado garantiza que la base de datos esté bien diseñada desde el inicio, con integridad referencial y coherencia entre ventas, stock y facturación electrónica. Eso protege al negocio y evita retrabajos costosos más adelante.

### 3. Alineación con la Eficiencia Operativa (Reducción de Costos y Carga Administrativa)

El objetivo operativo es reducir el tiempo y el esfuerzo que hoy se va en tareas manuales que un sistema podría automatizar.

- **Justificación de Negocio:** La gestión por Sprints permite identificar en cada iteración qué procesos generan más carga y enfocar el desarrollo ahí. El modelado robusto asegura que esa automatización sea sólida a largo plazo y no requiera correcciones costosas en el futuro.

---

## 2.3 Arquitectura del Software a Utilizar

La arquitectura elegida es de **N-Capas** con el patrón **MVC (Modelo-Vista-Controlador)**. Esto separa responsabilidades, hace el sistema más fácil de mantener y permite que crezca sin romper lo que ya funciona.

| Capa del Sistema | Responsabilidad en la Ingeniería (Waterfall) | Tecnologías |
|------------------|----------------------------------------------|-------------|
| **Capa de Presentación (Vista)** | Interfaz de usuario. Se diseña al final del flujo de modelado. Debe ser intuitiva para garantizar la adopción del usuario (1-2 empleados). | React (Web responsive); POS con Electron |
| **Capa de Servicios (Controlador)** | Orquestación de peticiones. Valida la seguridad y formato de los datos antes de procesarlos. | API REST con Spring Boot (Java) |
| **Capa de Lógica de Negocio (Modelo)** | Núcleo del Modelado. Aquí residen las reglas de negocio (cálculo de totales, promociones, validación de stock). Se define estrictamente en la fase de diseño. | Java (Backend Spring Boot) |
| **Capa de Datos (Persistencia)** | Base del Sistema. El Modelo Entidad-Relación se congela antes de programar para asegurar integridad referencial (ACID). | PostgreSQL (cloud: Supabase/Neon) |
| **Capa de Servicios de IA (opcional)** | Recomendaciones y predicción de demanda. Se integra vía API. | Python / FastAPI (servicio desacoplado) |

---

## 2.4 Modelos y Artefactos a Aplicar

Se distinguen los artefactos según su propósito: **Gestión (Scrum)** o **Ingeniería (Waterfall)**.

### Artefactos de Ingeniería y Modelado (Waterfall)

Estos documentos definen la estructura técnica del software y no cambian durante el desarrollo.

1. **Diagrama de Clases (UML):** Define las entidades del sistema (Producto, Venta, Cliente, Promoción, Comprobante, etc.) y las relaciones entre ellas. Es el plano técnico del que parte toda la codificación.
2. **Modelo Entidad-Relación (MER):** Diseño normalizado de la base de datos. Garantiza que no haya duplicidad de ventas, inconsistencias de stock ni errores en la facturación electrónica.
3. **Diccionario de Datos:** Especificación de cada campo (tipo de dato, longitud, restricciones) para asegurar compatibilidad con los formatos que exige SUNAT (tipos de documento, series, numeración).

### Artefactos de Gestión y Control (Scrum)

Estos documentos guían el avance del proyecto semana a semana.

1. **Product Backlog (Pila de Producto):** Lista de necesidades del negocio expresadas como historias de usuario. Por ejemplo: *"Como Dueño, quiero ver un reporte diario de ventas e ingresos"*; *"Como Vendedor, quiero registrar una venta en menos de 45 segundos"*.
2. **Sprint Backlog:** Tareas técnicas concretas a completar en las próximas dos semanas.
3. **Incremento:** Lo que queda funcionando al final de cada Sprint (ej. POS básico, conexión con el OSE de SUNAT).
4. **Burndown Chart:** Gráfico para ver si el equipo va al ritmo que corresponde y proyectar si se llegará a las fechas clave del cronograma.

---

## 2.5 Planificación del Proyecto

Esta sección detalla cómo se ejecutará, controlará y cerrará el proyecto: alcance definido, objetivos, cronograma, beneficios esperados, quiénes son los interesados, qué se asume, qué restricciones existen, cuáles son los factores críticos de éxito, qué riesgos se anticipan y cómo se gestionará la comunicación con todos los involucrados.

---

### 2.5.1 Enunciado de Alcance del Proyecto (EAP)

#### Descripción del Proyecto

El **Sistema Web de Gestión de Ventas e Inventario con IA aplicado a la licorería Chilalo Shot** es un producto de software que permitirá:

- Registrar ventas en un punto de venta (POS) digital con búsqueda por código de barras, nombre o categoría, cálculo automático de totales y múltiples formas de pago.
- Gestionar inventario en tiempo real: entradas y salidas, stock actual por producto, alertas de stock bajo y productos próximos a vencer; manejo de packs (sixpack, twelvepack) descomponiendo y registrando en unidades.
- Emitir boletas y facturas electrónicas integradas con SUNAT mediante OSE.
- Configurar y aplicar promociones, packs y descuentos por volumen de forma automática en la venta.
- Generar reportes y dashboard (ventas del día/semana/mes, productos más vendidos, inventario) con exportación a PDF y Excel.
- Ofrecer recomendaciones con IA (productos complementarios) y predicción de demanda para optimizar compras.
- Gestionar clientes y programa de fidelización (puntos, canje por descuentos).
- Operar en modo offline básico en el POS con sincronización al restablecer conexión.

#### Entregables

| Entregable | Descripción |
|------------|-------------|
| **Sitio web / aplicación** | Interfaz web adaptable (React); POS con Electron; gestión completa de inventario (unidades y packs); módulo de ventas; facturación electrónica; promociones; reportes; seguridad (JWT, roles). |
| **Documentación** | Manual de usuario para Dueño y Vendedor; guía técnica de despliegue; documentación de APIs. |
| **Base de datos** | Esquema en PostgreSQL (cloud); datos migrados o cargados iniciales según catálogo de Chilalo Shot. |

#### Exclusiones del Proyecto

- Diseño gráfico o identidad visual personalizada más allá de una interfaz limpia y usable.
- Integración con sistemas contables o ERP de terceros (fuera del alcance inicial).
- Soporte técnico post-lanzamiento más allá de 30 días desde la puesta en producción.
- Desarrollo de aplicación móvil para clientes finales (opcional en fases posteriores; el POS puede usarse en tablet/navegador).

#### Criterios de Aceptación

- Cumplimiento de los requisitos funcionales (RF-01 a RF-09) y no funcionales (RNF-01 a RNF-05) definidos en el Capítulo I.
- Compatibilidad con navegadores modernos (Chrome, Edge, Firefox) y con Windows para el POS.
- Seguridad: autenticación JWT, roles Administrador y Vendedor, encriptación de datos sensibles.
- Facilidad de uso validada por el Dueño y el empleado (curva de aprendizaje mínima).
- Documentación de usuario y técnica entregada y revisada.

#### Restricciones del Proyecto

- **Presupuesto:** Inversión acotada (aprox. USD 30–150 en escenario típico; proyecto académico con herramientas en tier gratuito).
- **Duración:** 14–15 semanas desde el inicio del desarrollo hasta la puesta en producción.
- **Equipo:** Equipo de desarrollo reducido (1–3 desarrolladores); el cliente (Chilalo Shot) aporta 1–2 usuarios para validación y capacitación.

---

### 2.5.2 Objetivos del Proyecto

#### Objetivo general

Desarrollar e implementar un sistema web y punto de venta con inteligencia artificial que le permita a la licorería Chilalo Shot gestionar de forma integrada sus operaciones de venta, inventario y facturación electrónica, reduciendo pérdidas estimadas en S/. 33,000 al año, cumpliendo con normativas SUNAT y mejorando la eficiencia operativa en un plazo de 15 semanas.

#### Objetivos específicos

- Diseñar e implementar una interfaz de usuario intuitiva para el POS y el panel de administración, orientada a 1–2 usuarios con curva de aprendizaje mínima.
- Implementar el control de inventario en tiempo real con registro en unidades, soporte de packs (sixpack, twelvepack) y alertas de stock bajo y productos próximos a vencer.
- Integrar la emisión de boletas y facturas electrónicas con SUNAT mediante un OSE, garantizando cumplimiento normativo.
- Desarrollar el módulo de promociones y packs con aplicación automática en la venta y sugerencias de IA para productos complementarios.
- Entregar reportes y dashboard de ventas e inventario con exportación a PDF y Excel, y documentación de usuario y técnica.

---

### 2.5.3 Beneficios del Proyecto

1. **Reducción de tiempos:** Tiempo de venta reducido de 3–5 minutos a 30–45 segundos; gestión manual que hoy ocupa 2–3 horas diarias bajará a aproximadamente 30 minutos.
2. **Reducción de costos y pérdidas:** Pérdidas por inventario descontrolado pasan de S/. 800/mes a cerca de S/. 160/mes; multas SUNAT se eliminan o reducen drásticamente.
3. **Mayor capacidad operativa:** Precisión del inventario sube de ~70% a 98%; ventas perdidas por desabastecimiento bajan de S/. 1,200/mes a aproximadamente S/. 300/mes.
4. **Mejor calidad y satisfacción:** Cumplimiento normativo sostenido; imagen de negocio formal; clientes atendidos más rápido y con comprobante cuando lo soliciten.
5. **Decisiones basadas en datos:** Reportes y predicción de demanda que permiten optimizar compras y surtido, reduciendo desperdicio y mejorando la rentabilidad.

---

### 2.5.4 Cronograma

Las actividades se organizan en Sprints de 2 semanas, con el modelado en cascada completado por módulo antes de entrar a codificación.

```
CRONOGRAMA DEL PROYECTO — Sistema Chilalo Shot (14–15 semanas)
================================================================

Fase / Hito                          Semanas  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
------------------------------------------------------------------------------------------
Inicio y definición (alcance, EAP)    1      [==]
Modelado y diseño (BD, clases)        2      [======]
Sprint 1–2: POS básico + inventario   4            [================]
Sprint 3–4: Facturación SUNAT        4                  [================]
Sprint 5–6: Promociones + reportes   4                        [================]
Sprint 7:  IA, fidelización, ajustes  2                              [====]
Pruebas integradas y UAT              2                                    [====]
Despliegue y capacitación             1                                          [==]
Cierre y documentación               1                                            [==]
------------------------------------------------------------------------------------------
Hitos: ● Inicio  ● Diseño aprobado  ● POS operativo  ● SUNAT integrado  ● Go-live  ● Cierre
```

*Figura 1. Cronograma de alto nivel del proyecto (semanas). Cada bloque representa la duración estimada de la fase o del conjunto de Sprints indicados.*

---

### 2.5.5 Interesados (Stakeholders)

| Interesado | Rol en el proyecto | Interés principal |
|------------|-------------------|-------------------|
| **Dueño / Propietario (Chilalo Shot)** | Cliente y patrocinador; Product Owner en Scrum | Maximizar rentabilidad; cumplimiento SUNAT; sistema simple y útil |
| **Empleado / Vendedor** | Usuario final del POS y consultas de inventario | Facilidad de uso; ventas rápidas; menos carga manual |
| **Clientes de la licorería** | Beneficiarios indirectos | Atención ágil; productos disponibles; comprobantes cuando los requieran |
| **SUNAT** | Ente regulador | Cumplimiento de facturación electrónica según normativa |
| **Equipo de desarrollo** | Construcción del producto | Requerimientos claros; feedback oportuno; entregas en tiempo |

---

### 2.5.6 Supuestos

- El Dueño o alguien de su confianza estará disponible para reuniones de seguimiento al menos una vez por semana y para revisar los entregables en los plazos acordados.
- La conexión a internet en el establecimiento será suficiente para el uso del sistema web y la sincronización con el OSE de SUNAT. Los cortes eventuales quedarán cubiertos por el modo offline del POS.
- El proveedor OSE que se contrate mantendrá sus APIs estables y compatibles con la normativa de SUNAT durante el periodo del proyecto.
- Los servicios cloud en tier gratuito (Render, Supabase/Neon) serán suficientes para el volumen de transacciones de un negocio de 1–2 usuarios con ventas minoristas.
- El equipo de desarrollo tendrá tiempo y condiciones para completar los Sprints en los plazos definidos según el plan.

---

### 2.5.7 Restricciones

- **Presupuesto:** Limitado a un rango de USD 30–150 en hardware opcional; el software y los servicios se apoyan en opciones gratuitas o de muy bajo costo.
- **Plazo:** 14–15 semanas desde el inicio del desarrollo hasta el go-live, sin margen para extensiones significativas.
- **Recursos humanos:** Equipo de desarrollo de 1–3 personas; cliente con 1–2 personas disponibles para operación y validación.
- **Alcance técnico:** No se incluyen integraciones con contabilidad o ERP externos ni aplicación móvil nativa para clientes en la primera entrega.

---

### 2.5.8 Factores Críticos de Éxito (FCE)

1. **Cumplimiento de requisitos:** Entregar las funcionalidades acordadas en el EAP (POS, inventario, SUNAT, promociones, reportes, IA básica) sin desviaciones de alcance que comprometan el valor para el cliente.
2. **Gestión eficaz del tiempo:** Respetar los Sprints de 2 semanas y los hitos del cronograma (diseño aprobado, POS operativo, integración SUNAT, go-live). Los retrasos en módulos críticos impactan directamente el retorno de inversión.
3. **Comunicación fluida:** Reuniones regulares con el Product Owner y uso de la matriz de comunicaciones para informes y decisiones oportunas.
4. **Calidad del modelado:** Validar el modelo de datos y el diseño por módulo antes de codificar. Un modelo deficiente es mucho más costoso de corregir una vez que hay código escrito.
5. **Adopción por el usuario:** Capacitación y documentación suficientes para que el Dueño y el Vendedor puedan usar el sistema con confianza desde el primer día en producción.

---

### 2.5.9 Riesgos

Se usa el esquema **Causa – Riesgo – Impacto** para describir los principales riesgos del proyecto:

| Causa | Riesgo | Impacto |
|-------|--------|---------|
| Enfermedad o indisponibilidad prolongada de un miembro del equipo de desarrollo | Retraso en uno o más Sprints; entregables del módulo afectado se atrasan | Fecha de go-live se desplaza; posible reducción temporal de alcance |
| Cambios en APIs del OSE o en requisitos SUNAT durante el proyecto | Necesidad de ajustar integración de facturación electrónica | Retrabajo en el módulo SUNAT; posible retraso de 1–2 semanas |
| Falta de disponibilidad del Dueño para validar entregables | Aceptación retrasada; feedback tardío sobre usabilidad o requisitos | Iteraciones adicionales; riesgo de desalineación entre producto y expectativas |
| Cortes de internet frecuentes o prolongados en el establecimiento | Imposibilidad de emitir comprobantes en tiempo real; desconfianza en el sistema | Mitigación: modo offline y cola de comprobantes; se documenta uso con datos móviles de respaldo |
| Límites o indisponibilidad del tier gratuito de hosting o base de datos | Caída del servicio o imposibilidad de desplegar actualizaciones | Migración a plan de pago bajo o cambio de proveedor; se mantienen alternativas (Railway, Neon) identificadas |

---

### 2.5.10 Matriz de Comunicaciones

Define quién recibe qué información, con qué frecuencia y por cuál canal.

| Interesado | Información | Formato | Frecuencia | Responsable | Canal |
|------------|-------------|---------|------------|-------------|--------|
| Dueño / Cliente (Chilalo Shot) | Informes de avance; estado de entregables | PDF / reunión | Semanal | Gerente de proyecto / Scrum Master | Correo electrónico; reunión virtual |
| Equipo del proyecto | Seguimiento de tareas; impedimentos | Reunión | Semanal (Daily/ Sprint) | Scrum Master | Presencial / virtual |
| Patrocinador (Dueño) | Informes de hitos; decisión de go-live | PDF | Al cierre de cada hito (aprox. mensual) | Gerente de proyecto | Email; reunión |
| Equipo de desarrollo | Tareas del Sprint; definición de "hecho" | Plataforma / tablero | Diario (Sprint) | Product Owner / Scrum Master | Gestor de proyectos (ej. Jira, Trello, Notion) |
| Usuario final (Vendedor) | Capacitación; novedades del POS | Sesión / guía | Al incorporar módulo; según necesidad | Equipo de desarrollo | Presencial / videollamada; manual de usuario |
| OSE / Proveedor SUNAT | Consultas técnicas de integración | Documentación / correo | Según necesidad | Desarrollador backend | Email; documentación API |

---

**Documento elaborado por:** [Nombre del Estudiante]
**Fecha:** Enero 2026
**Versión:** 1.0
