# 01 — Propuesta completa

# Annorak Agent Governance Platform

## 1. Tesis

No propongo crear otro IDE ni sustituir Cursor.

Cursor seguiría siendo el entorno donde los agentes ejecutan trabajo de desarrollo. GitHub seguiría siendo la fuente principal del código. Lo que propongo es una capa interna de gobierno empresarial sobre Cursor y GitHub.

El objetivo no es vender autonomía total de agentes. El objetivo es que el trabajo de los agentes sea:

- planificado
- trazable
- revisable
- recuperable
- integrable
- atribuible a una tarea/proyecto
- medible en coste
- gobernado por niveles de riesgo

Frase central:

No construyo mejores agentes; construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste.

Frase técnica:

No porto la memoria interna del agente: hago su trabajo reconstruible, auditable y atribuible a una tarea, un proyecto y un coste.

## 2. Lectura estratégica del problema

Annorak ya usa agentes en Cursor. Por tanto, el problema no es simplemente “usar IA para programar”.

El problema es escalar ese uso en un contexto empresarial:

- varios proyectos grandes
- varios desarrolladores
- varios agentes trabajando sobre el mismo repo
- proveedores/modelos cambiantes
- necesidad de continuidad entre personas
- riesgo de solapes y conflictos
- coste real por tokens
- necesidad de trazabilidad y auditoría

Los tres problemas del enunciado forman una cadena común:

template -> project -> task -> plan -> agent run -> diff/PR -> tests -> cost

La propuesta trata los tres bloques como parte de una misma plataforma de Agent Governance:

1. Template Registry para arrancar proyectos.
2. Project Agent Workspace y workflow plan-first para colaboración.
3. Token Ledger y Budget Guard para coste.

## 3. Principios de diseño

### 3.1. Cursor es runtime, no fuente de verdad

Cursor es el primer runtime soportado porque Annorak lo usa actualmente, pero la plataforma no debe depender de que Cursor exponga todas sus APIs, sesiones, métricas internas o capacidades futuras.

Para evitar lock-in excesivo se plantea una capa de adapters.

Ejemplo:

AgentRuntimeAdapter:
- CursorAdapter
- FutureCopilotAdapter
- ClaudeCodeAdapter
- CustomLLMRunnerAdapter

El orquestador habla con una interfaz interna común. Cada adapter traduce esa intención al sistema externo concreto.

Si Cursor cambia, no se rediseña toda la plataforma. Se adapta la capa de integración.

### 3.2. GitHub guarda conocimiento versionable

GitHub debe guardar aquello que conviene versionar, revisar y auditar:

- código
- plans
- run record summaries/pointers
- decisions
- rules
- skills
- project-context
- repo-map
- PRs
- diffs
- checks

La base de datos del orquestador debe guardar estado operativo:

- ejecuciones
- telemetría
- locks/solapes
- métricas
- budgets
- costes
- estados vivos

Justificación:

GitHub ya resuelve historial, ramas, diff, PR, review y auditoría técnica. La base de datos resuelve consultas operativas, dashboards, costes y estados temporales.

### 3.3. No se asume memoria interna portable

No asumo que Cursor permita exportar/importar sesiones completas de agente de forma robusta.

Por tanto, no prometo continuidad literal de la memoria interna del agente. Prometo estado reconstruible.

Eso significa guardar evidencia operacional suficiente para continuar, auditar y recuperar el trabajo.

## 4. Arquitectura lógica

Componentes principales:

### 4.1. Annorak Portal

Interfaz interna para:

- crear proyectos desde plantillas
- consultar tareas
- revisar planes
- aprobar o rechazar ejecuciones
- ver riesgos
- consultar costes
- consultar budgets
- ver estado de integración

### 4.2. Orchestrator Core

Coordina:

- plantillas
- tareas
- planes
- permisos
- solapes
- drift
- integración
- budgets
- audit trail
- estados de ejecución

### 4.3. Template Registry

Repositorio de plantillas versionadas.

Cada template incluye estructura, rules, skills, documentación y configuración GitHub.

### 4.4. GitHub Adapter

Opera sobre GitHub:

- crear repos
- crear issues
- crear branches
- abrir PRs
- leer diffs
- consultar checks
- aplicar branch protection
- gestionar CODEOWNERS

### 4.5. Agent Runtime Adapter

Abstrae el runtime de agentes.

Cursor es el primer runtime, pero no se diseña la plataforma como Cursor-only.

### 4.6. LLM/Usage Adapter

Normaliza fuentes de uso y coste:

- estimación
- analytics
- billing
- logs
- gateway/proxy si fuera viable
- usage por proveedor/modelo

### 4.7. Token Ledger

Contabilidad proveedor-agnóstica de tokens y costes.

Incluye nivel de confianza de la medición.

### 4.8. Orchestrator DB

Guarda estado operativo:

- ejecuciones
- métricas
- solapes
- budgets
- usage normalizado
- estados vivos
- alertas

## 5. Problema 1 — Arranque automatizado de proyectos

### 5.1. Solución

Crear un Template Registry con Templates-as-Code.

Cada plantilla contiene:

- template.yaml
- scaffold
- rules
- skills
- docs
- github-config
- project-context inicial
- repo-map inicial o generable

Ejemplo conceptual:

templates/powerapp-crm/
- template.yaml
- scaffold/
- rules/
- skills/
- docs/
- github-config/
- project-context.md
- repo-map.seed.json

### 5.2. Flujo

seleccionar plantilla
-> rellenar datos de cliente/proyecto/stack
-> generar scaffold
-> crear repo GitHub
-> aplicar branch protection, PR templates y CODEOWNERS
-> cargar rules, skills y project-context
-> crear issues iniciales
-> proyecto listo

### 5.3. Justificación

Una plantilla no reutiliza solo código. Reutiliza conocimiento operativo:

- estructura
- convenciones
- rules
- skills
- configuración GitHub
- decisiones repetibles
- contexto inicial para agentes

Esto reduce variabilidad entre proyectos y evita que cada equipo arranque desde conocimiento tribal.

### 5.4. Alternativas descartadas

Copiar proyectos anteriores manualmente:

- rápido al principio
- inconsistente
- arrastra decisiones antiguas
- difícil de auditar

Crear repos vacíos y dejar que el agente infiera todo:

- parece flexible
- aumenta tokens
- aumenta riesgo
- obliga al agente a redescubrir conocimiento repetible

Guardar rules/skills fuera del repo:

- peor versionado
- peor handoff
- menos trazabilidad
- más dependencia de herramientas externas

### 5.5. Riesgos

Las plantillas pueden quedarse obsoletas.

El repo-map puede no representar el estado real.

Los skills pueden dejar de reflejar buenas prácticas.

### 5.6. Mitigación

- versionado semántico
- estados: experimental, validated, deprecated
- owner por plantilla
- validación en CI
- drift detection
- métricas por plantilla
- revisión periódica basada en uso real

### 5.7. Idea diferencial

El coste medio por tarea/proyecto sirve como señal de calidad de la plantilla.

Si una plantilla consume demasiados tokens para tareas simples, probablemente falta contexto, faltan rules, los skills son pobres o el repo-map no guía bien al agente.

## 6. Problema 2 — Desarrollo colaborativo multiagente

### 6.1. Solución

Cada proyecto tendría un Project Agent Workspace dentro del repo.

Estructura:

.agent-workspace/
- project-context.md
- repo-map.json
- plans/
- pointers/
- decisions/
- risk-policies/

### 6.2. Estado reconstruible

Aclaración importante: GitHub no guarda el run record crudo. En el repo se guardan planes, decisiones resumidas y punteros verificables. El detalle operativo del run vive en DB/Object Store.


No se intenta portar la memoria interna del agente.

Se persiste estado reconstruible mediante summary/punteros en GitHub y detalle operativo en DB/Object Store:

- task_id
- plan aprobado
- base_commit
- contexto usado
- archivos/módulos previstos
- archivos realmente tocados
- decisiones tomadas
- comandos ejecutados
- tests ejecutados
- errores encontrados
- riesgos pendientes
- siguiente paso recomendado
- coste asociado
- enlace a PR/diff/checks

### 6.3. Justificación

Otro desarrollador no necesita heredar “la mente” del agente anterior.

Necesita reconstruir:

- qué se intentaba hacer
- qué se hizo
- por qué se hizo
- con qué contexto
- qué falta
- qué riesgos quedan
- cómo continuar
- cómo revertir

## 7. Context Explainability

Para compensar la pérdida de memoria interna, cada plan debe incluir explicación operativa.

Debe indicar:

- por qué seleccionó esos archivos
- qué contexto usó
- qué alternativas descartó
- qué supuestos hizo
- qué información le faltaba
- nivel de confianza
- riesgos del plan

Esto no pretende capturar chain-of-thought privada ni razonamiento interno completo.

Pretende guardar justificación operacional suficiente para auditoría, handoff y revisión humana.

## 8. Plan-first workflow

Flujo:

issue/tarea
-> context discovery
-> plan generado
-> revisión/aprobación humana
-> branch por tarea
-> ejecución con agente
-> run record
-> PR
-> CI/tests
-> review
-> merge

El agente declara antes de actuar:

- objetivo
- contexto usado
- paths previstos
- riesgos
- estrategia
- tests esperados
- supuestos
- información faltante
- nivel de confianza

### Por qué

El agente no debe tocar código relevante sin declarar primero qué va a hacer.

El plan permite revisar antes del impacto.

## 9. Niveles de autonomía

No todos los agentes ni tareas deben tener el mismo permiso.

Nivel 0:
Solo lectura y análisis.

Nivel 1:
Propone plan.

Nivel 2:
Modifica en branch aislada.

Nivel 3:
Ejecuta tests/checks y abre PR.

Nivel 4:
Zonas críticas requieren humano.

Zonas críticas:

- auth
- seguridad
- datos sensibles
- permisos
- infraestructura
- integraciones críticas
- costes
- cambios cross-cutting

## 10. Governance adaptable

No se aplica el mismo nivel de control a todas las tareas.

Ejemplos:

Documentación:
- flujo ligero
- review simple

Bug pequeño:
- plan breve
- branch
- PR

Lógica de negocio:
- plan aprobado
- tests obligatorios
- review

Auth, seguridad o infra:
- aprobación fuerte
- reviewer senior
- checks reforzados

Cambios cross-module:
- revisión de integración
- drift checks
- posible cola de merge

### Justificación

Esto evita que la governance se convierta en burocracia innecesaria.

El control se ajusta al riesgo.

## 11. Context Discovery / Context Builders

El agente no debe leer todo el repo ni depender solo de RAG.

Proceso de descubrimiento:

1. leer project-context.md
2. leer repo-map.json
3. cargar rules/skills relevantes
4. buscar rutas/símbolos con métodos deterministas
5. analizar imports/dependencias
6. localizar tests relacionados
7. revisar CODEOWNERS
8. revisar PRs recientes
9. revisar ADRs/decisions
10. usar RAG solo para documentación histórica o conocimiento textual

Frase clave:

Para código priorizo recuperación determinista y análisis estructural; para conocimiento textual uso RAG como apoyo.

### Justificación

En código, rutas, símbolos, imports, tests y dependencias suelen ser más fiables que recuperación semántica pura.

Para documentación, decisiones históricas y conocimiento textual, RAG aporta valor.

### Riesgo

repo-map y documentación pueden quedar desactualizados.

### Mitigación

- generación automática en CI
- validación de repo-map
- notificación a owner si hay drift
- regeneración por script/githook
- required check si cambia estructura crítica

## 12. Conflictos, solapes y drift

No prometo que branches, PRs o locks eliminen conflictos.

Solo los canalizan.

Git detecta conflictos textuales, pero no siempre conflictos semánticos.

### 12.1. Prevención

Antes de ejecutar:

- el plan declara paths/módulos previstos
- base_commit obligatorio
- detección de solape con tareas activas
- locks lógicos con TTL
- locks no absolutos
- warning si hay PRs concurrentes en módulos cercanos

Si el agente toca archivos no declarados:

- se marca desviación de scope
- puede requerir revalidación
- puede bloquear PR si toca zonas críticas

### 12.2. Detección

Antes de PR o merge:

- comprobar si main cambió desde base_commit
- detectar drift en paths/módulos afectados
- comparar planned_files vs touched_files
- ejecutar linters
- ejecutar static analysis
- ejecutar tests afectados
- revisar imports/dependencias nuevas
- CodeQL/Semgrep si aplica
- detectar refactors no declarados
- detectar cambios cross-cutting

### 12.3. Resolución

Integration Assistant / Merge Risk Analyzer.

No se presenta como agente que resuelve mágicamente conflictos semánticos.

Función:

- detectar PRs solapadas
- revisar run records
- comparar diffs
- revisar tests
- proponer orden de merge
- marcar riesgos
- recomendar rebase/replan
- escalar a humano si hay riesgo alto

Humano decide siempre en:

- auth
- seguridad
- datos
- infra
- permisos
- conflictos semánticos complejos

### 12.4. Cola de integración

PRs bajo riesgo:
- entrada rápida

PRs solapadas:
- cola

PRs críticas:
- aprobación reforzada

PRs con drift alto:
- replan

## 13. Fallback, recovery y rollback

La propuesta no puede depender de que todos los adapters/agentes funcionen siempre.

### 13.1. Modos degradados

Modo normal:
- runtime, GitHub y usage disponibles

Modo degradado de agente:
- Cursor falla o no hay run completo
- trabajo manual
- run record mínimo obligatorio

Modo degradado de coste:
- no hay usage granular
- coste estimated
- confidence bajo

Modo degradado de integración:
- Integration Assistant no disponible
- checklist manual de solape/drift
- reviewer humano

Modo degradado de GitHub API:
- GitHub API falla
- repo/branch/PR manual
- seguir plantilla
- registrar incidente

### 13.2. Mecanismos

- forced human approval
- manual diff review
- bloqueo de ejecución si falta metadata
- bloqueo si no hay task_id/project_id
- replan obligatorio si drift alto
- revert automático por PR si falla main
- incident record si una ejecución rompe CI/main
- modo manual si falla Cursor Adapter
- modo degraded si falla Usage Adapter
- retry controlado con límite de coste
- rollback plan para cambios críticos

## 14. Problema 3 — Coste por tokens

### 14.1. Solución

Token Ledger proveedor-agnóstico.

Cada ejecución registra:

- project_id
- task_id
- user_id
- agent_id
- provider
- model
- input_tokens
- output_tokens
- cached_tokens
- estimated_cost
- timestamp
- confidence_level

### 14.2. No asumir precisión perfecta

No asumo que Cursor dé granularidad exacta por tarea.

Tipos de medición:

- estimated
- billing_correlated
- runtime_measured
- gateway_measured

### 14.3. Captura por niveles

Nivel 1 — Estimación + metadata obligatoria:

Cada ejecución debe estar etiquetada con:

- project_id
- task_id
- agent_run_id

Si no hay usage fino, se estima por usuario/modelo/periodo/logs disponibles.

Nivel 2 — Analytics/Billing:

Si Cursor Enterprise/API expone usage por usuario/modelo/run, se ingiere y se cruza con proyecto/tarea.

Nivel 3 — Gateway/proxy BYOK:

Si Cursor permite claves/endpoints propios y Annorak necesita control financiero fuerte, las llamadas pasan por gateway interno.

El gateway:

- mide tokens
- aplica budgets
- registra coste
- reenvía al proveedor

No se asume viable para todas las funciones de Cursor sin validación.

## 15. Budget Guard

El coste no solo se mide. Condiciona ejecución.

Políticas:

- budget por proyecto
- budget por tarea
- alerta al 70%
- aprobación extra al 90%
- bloqueo/corte al 100% o escalado humano
- política de modelos según tarea/riesgo
- límite de reintentos
- límite de contexto

Ejemplo:

Tareas simples:
- modelo barato

Tareas complejas:
- modelo estándar

Tareas bloqueadas o críticas:
- modelo premium solo con justificación

## 16. Audit Trail

Cada cambio relevante debe poder reconstruirse:

issue
-> plan
-> aprobación
-> ejecución
-> run record
-> diff
-> tests
-> coste
-> PR
-> merge

Justificación:

En proyectos de cliente, especialmente regulados, no basta con generar código.

Hay que poder explicar:

- qué se hizo
- quién lo aprobó
- con qué contexto
- qué validaciones pasaron
- cuánto costó
- qué riesgos quedaron
- cómo revertir

## 17. Fases de implantación

No planteo construir un MVP como entregable principal de la prueba.

Lo planteo como roadmap/fase futura.

### Fase 0 — Validación técnica

- validar APIs reales de Cursor
- validar Plan Mode/CLI/headless/Cloud Agents o equivalentes
- validar analytics/usage disponible
- validar BYOK/gateway
- validar automatización con GitHub API
- validar límites de export/import de sesión
- validar posibilidad de obtener logs o usage exportable

### Fase 1 — Diseño operativo

- modelo de datos común
- estructura .agent-workspace
- plantillas base
- niveles de autonomía
- política de coste/budgets
- workflow de aprobación
- estrategia de drift/merge
- formato de run record
- formato de plan
- lifecycle de templates/skills

### Fase 2 — Piloto controlado

- una plantilla representativa
- un proyecto piloto
- planes versionados
- run record summaries/pointers
- coste estimado
- detección básica de solape
- flujo issue -> plan -> branch -> PR
- revisión de overhead real

### Fase 3 — Plataforma interna

- portal
- dashboards
- token ledger real
- context builders avanzados
- integration assistant
- budget guard
- comparativa de proveedores/modelos
- feedback loop de templates/skills
- métricas de efectividad

## 18. Métricas de eficacia

No medir solo coste.

Métricas:

- coste por tarea aceptada
- coste por PR mergeada
- tokens por tipo de tarea
- ratio de PRs rechazadas
- ratio de drift
- número de archivos fuera de plan
- conflictos por módulo
- tiempo de onboarding por plantilla
- errores recurrentes por plantilla
- coste medio por template
- calidad del repo-map
- tiempo issue -> PR
- tiempo PR -> merge
- intervención humana por nivel de riesgo
- cambios en templates derivados de métricas

## 19. Feedback loop

Los datos del sistema mejoran la plataforma.

Ejemplos:

Si un template genera muchas tareas caras:
- revisar contexto/rules

Si un skill produce muchos PRs rechazados:
- reescribir skill

Si un módulo genera muchos conflictos:
- mejorar repo-map o boundaries

Si hay mucho drift:
- endurecer plan-first o checks

Si una tarea consume demasiado:
- revisar modelo/contexto

No se promete que el sistema mejore plantillas automáticamente sin intervención humana.

Genera señales para que los owners actúen.

## 20. Vulnerabilidades asumidas

- Cursor puede no exponer APIs suficientes.
- No se puede garantizar portabilidad de memoria interna.
- Coste por tarea puede empezar como estimación.
- Conflictos semánticos no se resuelven automáticamente.
- Los adapters pueden fallar.
- Los locks pueden generar deadlocks si no tienen TTL.
- Governance puede generar overhead.
- repo-map puede quedar desactualizado.
- Integration Assistant puede reducir trabajo, no sustituir criterio humano.

## 21. Respuestas preparadas

### ¿Qué pasa si Cursor no permite exportar sesiones?

No dependo de eso.

Persisto estado reconstruible:

- plan
- contexto usado
- decisiones
- archivos tocados
- tests
- riesgos
- siguiente paso

### ¿Qué pasa si Cursor no da tokens por tarea?

Por eso defino medición con confidence_level:

- estimated
- billing_correlated
- runtime_measured
- gateway_measured

No prometo precisión perfecta desde el día uno.

### ¿El Integration Agent resuelve conflictos?

No.

Reduce el espacio de revisión, detecta solapes, prioriza riesgos y propone orden/resolución.

En cambios complejos decide un humano.

### ¿Qué diferencia esto de usar GitHub + Cursor manualmente?

GitHub + Cursor manualmente no garantiza:

- contexto compartido
- planes versionados
- run record summaries/pointers
- budgets
- audit trail
- detección de drift
- coste atribuible por tarea/proyecto

### ¿No es demasiada burocracia?

No si se aplica por perfiles de riesgo.

No se aplica el mismo control a documentación que a auth, datos, seguridad o infraestructura.

### ¿Qué componente es imprescindible?

El núcleo mínimo es:

- Template Registry
- plan-first workflow
- run record
- GitHub PR flow
- Token Ledger con confidence_level

Lo demás puede madurar por fases.

## 22. Cierre

No prometo agentes autónomos perfectos.

Propongo un sistema que acepta que los agentes fallan, que Cursor puede ser opaco y que los proveedores cambian.

Por eso diseño gobernanza:

- contexto explícito
- planes aprobables
- límites de alcance
- detección de drift
- validación
- fallback
- rollback
- auditoría
- coste con nivel de confianza

Frase final:

No vendo autonomía total. Vendo control operativo sobre la autonomía: planes, contexto explícito, límites de alcance, validación, rollback, trazabilidad y coste con nivel de confianza.

## 23. Endurecimiento operativo: GitHub, DB y ejecución real

Esta capa corrige una vulnerabilidad importante de la propuesta: GitHub no debe convertirse en un data lake de telemetría de agentes.

### 23.1. Regla dura: `.agent-workspace` es pointers-only

`.agent-workspace` no guarda run records crudos, sesiones, snapshots ni telemetría pesada.

GitHub guarda:

- planes aprobados
- decisiones resumidas
- project-context
- repo-map
- rules
- skills
- punteros verificables: run_id, hashes, PR refs

DB/Object Store guarda:

- run records crudos
- usage/coste
- snapshots
- sesiones resumidas
- drift/conflict raw data
- integration logs
- eventos
- audit trail operativo

Esto evita contaminar el repo y mantiene GitHub como fuente de verdad versionable, no como almacén de logs.

### 23.2. Tabla GitHub vs DB

| Entidad | GitHub | DB/Object Store | Retención/compactación |
|---|---|---|---|
| Plantillas, prompts, agent profiles | Source versionable | Cache/read-model | Infinita en Git |
| Plans aprobados | Source versionable | Índice/estado | Infinita en Git; DB solo punteros |
| Run records | Summary firmado opcional | Source operativo | DB caliente 90d -> cold storage |
| Sessions summary | No en repo | Source operativo | TTL 30-90d |
| Integration notes | Resumen en PR/commit | Detalle operativo | Git solo decisión final |
| Snapshots de código | No en repo | Object store por hash | LRU + deduplicación |
| Drift/conflictos | No en repo | Source operativo | Raw 30d; agregado tras cierre |
| Coste/tokens | No en repo | Source financiero | Raw 90d; rollups mensuales |
| Audit trail | Hash-chain anchor/tag | Append-only | Particionado e inmutable |

### 23.3. Modelo de consistencia GitHub ↔ DB

Source of truth:

- código, plan, profile, rules y skills: GitHub
- run, coste, drift, cola, budgets y audit operativo: DB

Sincronización:

- GitHub webhooks: push, PR, check_run, review
- cada evento se persiste antes de procesarse usando inbox pattern
- idempotencia por `(source, delivery_id)` y `event_hash`
- procesar dos veces el mismo evento debe ser no-op
- reconciliación periódica cada 15 minutos usando GitHub API contra DB
- si falla un webhook, polling de respaldo con cursor/since/ETag
- replay desde event log para reconstruir read models

No se garantiza orden exacto de webhooks. Por eso el procesamiento debe ser idempotente y resolverse por `sha`, `pr_number`, timestamp y estado final observable.

### 23.4. Adapters: encapsulan integración, no compran capacidades

Un adapter puede:

- autenticar
- refrescar tokens
- mapear modelos
- normalizar logs si existen
- adaptar formato de usage si existe
- gestionar paginación y errores

Un adapter no puede inventar:

- headless si el runtime no lo ofrece
- telemetría por run si no existe
- export de sesión si el runtime no lo permite
- gateway universal si el proveedor/runtime no lo soporta

Por eso existen dos modos operativos:

**Orchestrated Mode**

El runtime permite ejecución programática, run IDs, logs y/o usage suficiente. El orquestador puede lanzar, registrar y medir con mayor precisión.

**Observed Mode**

El runtime no permite orquestación completa. El humano dispara el trabajo y la plataforma observa GitHub, PRs, checks, run record mínimo y coste estimado/imputado.

La frase honesta es: el adapter no garantiza portabilidad completa del workflow; encapsula capacidades disponibles y degrada explícitamente cuando faltan.

### 23.5. Run record mínimo obligatorio

Campos mínimos:

- run_id
- task_id
- user_id
- agent_profile_id
- runtime_id
- model_id
- provider_id
- repo
- base_sha
- started_at
- status
- mode: full/degraded
- plan_ref

Validación:

- schema validation
- foreign keys contra task, user, agent_profile, runtime, model y provider
- si falta campo obligatorio: estado `quarantined`

Efecto de `quarantined`:

- no entra en métricas definitivas
- no entra en coste medido
- bloquea merge del PR asociado si afecta a zonas críticas
- exige override humano justificado para continuar

En modo degradado el mínimo sigue siendo obligatorio: `run_id`, `task_id`, `base_sha`, `user_id`, `repo`, `plan_ref` y `mode`.

### 23.6. Identidad y atribución

Definiciones:

- `task_id`: unidad de trabajo de negocio
- `run_id`: ejecución única generada por la plataforma
- `user_id`: humano responsable
- `agent_profile_id`: configuración versionada del agente: prompt, tools, policy
- `agent_id`: instancia lógica/efímera del agente en una ejecución
- `runtime_id`: entorno de ejecución: cursor, codex, claude-code, vscode-copilot
- `provider_id`: proveedor de modelo: openai, anthropic, google, xai
- `model_id`: modelo normalizado usado
- `execution_location`: local, local_worktree, remote_ssh, cloud_agent, github_hosted
- `workspace_id`: ruta local, worktree path, VM, cloud run ID o repo URL

Relación:

`task_id` agrupa muchos `run_id`.

Cada `run_id` vincula:

- user_id
- agent_profile_id
- agent_id
- runtime_id
- provider_id
- model_id
- execution_location
- base_sha
- branch/worktree

Esto hace defendible Token Ledger y audit trail.

### 23.7. Drift no binario

No basta con `planned_files` vs `touched_files`.

Política:

Tolerado sin alerta:

- formatters
- generated files
- lockfiles permitidos
- snapshots autorizados
- cambios semánticamente vacíos

Aceptable con log:

- archivos dentro del módulo planificado aunque no estuvieran listados uno a uno

Requiere replan:

- módulo no declarado
- cambio de interfaz pública
- nuevas dependencias
- cambio cross-cutting
- umbral de LOC/archivos excedido

Bloquea PR:

- auth, infra, migrations, permisos o datos sensibles tocados sin autorización
- borrado de archivos fuera de plan
- drift alto contra base_sha
- cambios en zonas críticas sin reviewer senior

### 23.8. Cola de integración

La cola no debe ser FIFO simple.

Prioridad efectiva:

`priority = f(risk_score, SLO_remaining, client_tier, module_criticality, dependency_depth, aging)`

Reglas:

- dependencias se resuelven topológicamente
- tareas próximas a incumplir SLO suben prioridad
- aging evita starvation
- PRs críticos requieren aprobación reforzada
- PRs con drift alto requieren replan
- si entrada sostenida > throughput, se aplica backpressure

### 23.9. Coste por tarea

Tipos de coste:

- macro fiable: factura real del proveedor por periodo
- estimado: tokens previstos por precio
- imputado: reparto de coste macro por heurística cuando no hay usage granular
- medido: usage real por run si el runtime/proveedor lo permite

Regla:

Nunca se presenta coste imputado como medido.

Cada cifra lleva `confidence_level`:

- estimated
- imputed
- billing_correlated
- runtime_measured
- gateway_measured

Cierre contable mensual:

- comparar suma de costes imputados/medidos contra factura real
- calcular delta de reconciliación
- distribuir delta según política definida
- mantener histórico por periodo, proveedor y modelo

### 23.10. Integration Risk Score

El Integration Assistant no decide mágicamente.

Calcula un score auditable:

`risk = w1*blast_radius + w2*critical_paths + w3*drift_score + w4*dependencies + w5*test_coverage_delta + w6*agent_confidence`

Umbrales:

- `< 0.3`: candidato a flujo rápido
- `0.3 - 0.7`: review humano
- `> 0.7`: bloqueo + replan

Factores:

- archivos fuera de plan
- módulos tocados
- cambios cross-cutting
- tests afectados
- CODEOWNERS
- auth/data/infra
- drift contra base_sha
- cobertura de tests
- confianza declarada del agente

### 23.11. Slide de limitaciones y cómo las acoto

- No controlamos todo el runtime: si no hay headless/usage, degradamos a modo observado.
- GitHub no es data lake: guarda planes, decisiones y punteros; DB/Object Store guarda telemetría.
- Coste exacto por tarea no está garantizado día 1: se etiqueta como measured, imputed o estimated.
- Webhooks no son fiables por sí solos: inbox pattern, idempotencia, replay y reconciliación.
- Drift no es binario: se usa scoring, allowlists, globs y revisión semántica cuando sea viable.
- Integration Assistant no decide en crítico: calcula riesgo, recomienda y escala.
- Adapters encapsulan capacidades; no inventan headless, usage ni export.
- Audit trail es append-only con hash anchors: verificable, no mutable.
