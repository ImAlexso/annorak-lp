# Annorak Agent Governance Platform

Repositorio de preparación para la defensa técnica de Annorak Intelligence Group.

## 1. Tesis central

No se propone crear otro IDE ni sustituir Cursor.

La propuesta es diseñar una capa de gobierno empresarial sobre Cursor y GitHub para que varios agentes y desarrolladores puedan trabajar sobre proyectos grandes sin perder contexto, control, trazabilidad ni coste atribuible.

Cursor actúa como runtime inicial de agentes.

GitHub mantiene el código y el conocimiento versionable.

El orquestador coordina plantillas, planes, permisos, solapes, integración, presupuestos y costes.

La base de datos guarda telemetría, ejecuciones, estados vivos, métricas, budgets y coste normalizado.

## 2. Frase principal de defensa

No construyo mejores agentes; construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste.

## 3. Frase técnica

No porto la memoria interna del agente: hago su trabajo reconstruible, auditable y atribuible a una tarea, un proyecto y un coste.

## 4. Lectura del problema

Annorak ya usa agentes dentro de Cursor. El problema no es simplemente usar IA para programar.

El problema real es escalar ese uso dentro de una empresa:

- muchos proyectos
- varias personas trabajando en paralelo
- varios agentes sobre el mismo repositorio
- proveedores de IA cambiantes
- coste por tokens
- necesidad de trazabilidad
- necesidad de handoff entre desarrolladores
- riesgo de conflictos, drift y cambios fuera de plan

Los tres problemas del enunciado forman una cadena común:

template -> project -> task -> plan -> agent run -> diff/PR -> tests -> cost

## 5. Solución propuesta

Crear una plataforma interna de Agent Governance formada por:

1. Template Registry
   Arranque de proyectos desde plantillas versionadas.

2. Project Agent Workspace
   Espacio persistente dentro del proyecto para guardar contexto reconstruible.

3. Plan-first workflow
   Ningún cambio relevante se ejecuta sin plan previo y aprobación según riesgo.

4. Context Discovery
   El agente no lee todo el repo. Se le entrega contexto relevante según la tarea.

5. Drift and Conflict Control
   Detección de solapes, drift, archivos fuera de plan y conflictos potenciales.

6. Integration Assistant
   No resuelve mágicamente conflictos, pero ayuda a detectar riesgos, ordenar merges y escalar a humano.

7. Token Ledger
   Registro proveedor-agnóstico del coste por proyecto, tarea, persona, agente y modelo.

8. Budget Guard
   Control de consumo mediante presupuestos, alertas y límites por tarea/proyecto.

9. Degraded Operation
   Modos manuales/controlados cuando falle Cursor, GitHub API, usage o algún adapter.

10. Audit Trail
   Reconstrucción de qué se hizo, quién lo aprobó, con qué contexto, qué cambió, qué tests pasaron y cuánto costó.

## 6. Principios de diseño

### 6.1 Cursor es runtime, no fuente de verdad

Cursor es el primer entorno soportado porque Annorak lo usa actualmente, pero la propuesta no debe depender de que Cursor exponga todas sus APIs, sesiones o métricas internas.

Por eso se plantea una capa de adapters:

- CursorAdapter
- GitHubAdapter
- LLMUsageAdapter
- AgentRuntimeAdapter

Si Cursor cambia o se incorpora otro runtime en el futuro, se cambia el adapter, no toda la plataforma.

### 6.2 GitHub guarda conocimiento versionable

GitHub debe guardar:

- código
- planes
- run records
- decisiones
- rules
- skills
- project-context
- repo-map
- PRs
- diffs
- checks

La base de datos debe guardar:

- ejecuciones
- telemetría
- costes
- locks o solapes activos
- budgets
- métricas
- estados vivos

### 6.3 No se promete memoria interna portable

No se asume que Cursor permita exportar/importar sesiones completas de agente.

Por eso la propuesta no depende de portar la memoria interna del agente. Se guarda estado reconstruible:

- plan aprobado
- base_commit
- contexto usado
- archivos previstos
- archivos realmente tocados
- decisiones tomadas
- comandos ejecutados
- tests ejecutados
- errores encontrados
- riesgos pendientes
- siguiente paso recomendado
- coste asociado
- enlace a PR, diff y checks

## 7. Template Registry

El Template Registry permite arrancar proyectos desde plantillas versionadas.

Cada plantilla puede contener:

- template.yaml
- scaffold
- rules
- skills
- docs
- github-config
- project-context inicial
- repo-map inicial o generable

Flujo:

Seleccionar plantilla -> rellenar datos de cliente/proyecto/stack -> generar estructura -> crear repo en GitHub -> aplicar configuración inicial -> cargar rules, skills y contexto -> crear issues iniciales -> proyecto listo.

Justificación:

Una plantilla no reutiliza solo código. Reutiliza conocimiento operativo:

- estructura
- convenciones
- reglas
- skills
- configuración GitHub
- decisiones repetibles
- contexto inicial para agentes

Alternativas descartadas:

- Copiar proyectos anteriores manualmente: rápido, pero inconsistente.
- Crear repos vacíos y dejar que el agente infiera todo: barato al inicio, pero caro en tokens y riesgo.
- Guardar rules y skills fuera del repo: peor versionado y peor handoff.

Riesgos:

- plantillas obsoletas
- repo-map desactualizado
- skills que dejan de representar buenas prácticas

Mitigación:

- versionado semántico
- estados: experimental, validated, deprecated
- owners por plantilla
- validación en CI
- drift detection
- métricas por plantilla

## 8. Project Agent Workspace

Cada proyecto tendría un espacio persistente dentro del repo:

.agent-workspace/
  project-context.md
  repo-map.json
  plans/
  run-records/
  decisions/
  sessions-summary/
  risk-policies/
  integration-notes/

Objetivo:

Que el estado relevante del trabajo no viva solo en el chat privado de una persona con Cursor.

Lo que se persiste no es la mente del agente, sino evidencia operacional suficiente para que otro desarrollador pueda continuar.

## 9. Plan-first workflow

Flujo propuesto:

issue/tarea -> context discovery -> plan generado -> revisión/aprobación humana -> branch por tarea -> ejecución con agente -> run record -> PR -> CI/tests -> review -> merge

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

Esto reduce el riesgo antes de tocar código.

## 10. Niveles de autonomía

No todos los agentes ni tareas deben tener el mismo nivel de permiso.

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

## 11. Governance adaptable

No se aplica la misma burocracia a todo.

Ejemplos:

- documentación: flujo ligero
- bug pequeño: plan breve + PR
- lógica de negocio: plan aprobado + tests
- auth/seguridad/infra: aprobación fuerte + reviewer senior
- cambios cross-module: revisión de integración

Esto evita convertir la plataforma en un cuello de botella.

## 12. Context Discovery

El agente no debe leer todo el repo ni depender solo de RAG.

Para código se prioriza recuperación determinista y análisis estructural:

- rutas
- símbolos
- grep/ripgrep
- imports
- dependencias
- tests relacionados
- CODEOWNERS
- PRs recientes
- ADRs/decisiones técnicas

Para conocimiento textual se usa RAG como apoyo:

- documentación
- decisiones históricas
- contexto de cliente
- notas de arquitectura

Frase clave:

Para código priorizo recuperación determinista y análisis estructural; para conocimiento textual uso RAG como apoyo.

## 13. Conflictos, solapes y drift

No se promete que ramas, PRs o locks eliminen conflictos.

Git detecta conflictos textuales, pero no siempre conflictos semánticos.

Por eso se plantea un modelo en tres capas.

### Prevenir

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

### Detectar

Antes de PR o merge:

- comprobar si main cambió desde base_commit
- detectar drift en paths/módulos afectados
- comparar planned_files vs touched_files
- ejecutar linters
- ejecutar static analysis
- ejecutar tests afectados
- revisar imports/dependencias nuevas
- detectar refactors no declarados
- detectar cambios cross-cutting

### Resolver

Integration Assistant / Merge Risk Analyzer.

No se presenta como un agente que resuelve mágicamente conflictos semánticos.

Su función es:

- detectar PRs solapadas
- revisar run records
- comparar diffs
- revisar tests
- proponer orden de merge
- marcar riesgos
- recomendar rebase o replan
- escalar a humano si hay riesgo alto

## 14. Fallback, recovery y rollback

La propuesta asume que pueden fallar Cursor, GitHub API, adapters o usage.

Por eso se definen modos degradados.

Modo normal:
Runtime, GitHub y usage disponibles.

Modo degradado de agente:
Cursor falla o no hay run completo. Se permite trabajo manual con run record mínimo.

Modo degradado de coste:
No hay usage granular. Se registra coste estimated.

Modo degradado de integración:
Integration Assistant no disponible. Se fuerza checklist manual de solape/drift.

Modo degradado de GitHub API:
Si GitHub API falla, el proceso se puede ejecutar manualmente siguiendo plantillas.

Mecanismos:

- forced human approval
- manual diff review
- bloqueo si falta metadata
- replan obligatorio si drift alto
- revert por PR si falla main
- incident record si una ejecución rompe CI/main
- retry controlado con límite de coste
- rollback plan para cambios críticos

## 15. Token Ledger

El Token Ledger registra coste proveedor-agnóstico.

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

No se asume que Cursor dé granularidad exacta por tarea.

Tipos de medición:

- estimated
- billing_correlated
- runtime_measured
- gateway_measured

Niveles de captura:

Nivel 1:
Estimación + metadata obligatoria.

Nivel 2:
Ingesta de analytics/billing si Cursor o el proveedor lo permite.

Nivel 3:
Gateway/proxy BYOK si técnicamente es viable y Annorak necesita control financiero fuerte.

No se promete precisión perfecta desde el día uno.

## 16. Budget Guard

El coste no solo se mide. Condiciona ejecución.

Políticas posibles:

- budget por proyecto
- budget por tarea
- alerta al 70%
- aprobación extra al 90%
- bloqueo/corte al 100% o escalado humano
- política de modelos según tarea/riesgo
- límite de reintentos
- límite de contexto

Ejemplo:

- tareas simples: modelo barato
- tareas complejas: modelo estándar
- tareas críticas o bloqueadas: modelo premium solo con justificación

## 17. Audit Trail

Cada cambio relevante debe poder reconstruirse:

issue -> plan -> aprobación -> ejecución -> run record -> diff -> tests -> coste -> PR -> merge

Esto permite explicar:

- qué se hizo
- quién lo aprobó
- con qué contexto
- qué validaciones pasaron
- cuánto costó
- qué riesgos quedaron
- cómo revertirlo

## 18. Métricas

No se mide solo coste.

Métricas útiles:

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

- Si un template genera muchas tareas caras, revisar contexto/rules.
- Si un skill produce muchos PRs rechazados, reescribir skill.
- Si un módulo genera muchos conflictos, mejorar repo-map o boundaries.
- Si hay mucho drift, endurecer checks.
- Si una tarea consume demasiado, revisar modelo/contexto.

No se promete mejora automática mágica. Se generan señales para que los owners actúen.

## 20. Fases de implantación

No se plantea construir un MVP como entrega principal de la prueba. Se menciona como roadmap o validación futura.

Fase 0 — Validación técnica:

- validar APIs reales de Cursor
- validar Plan Mode/CLI/headless/Cloud Agents o equivalentes
- validar analytics/usage disponible
- validar BYOK/gateway
- validar automatización con GitHub API
- validar límites de export/import de sesión
- validar logs o usage exportable

Fase 1 — Diseño operativo:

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

Fase 2 — Piloto controlado:

- una plantilla representativa
- un proyecto piloto
- planes versionados
- run records
- coste estimado
- detección básica de solape
- flujo issue -> plan -> branch -> PR
- revisión de overhead real

Fase 3 — Plataforma interna:

- portal
- dashboards
- token ledger real
- context builders avanzados
- integration assistant
- budget guard
- comparativa de proveedores/modelos
- feedback loop de templates/skills
- métricas de efectividad

## 21. Vulnerabilidades asumidas

- Cursor puede no exponer APIs suficientes.
- No se puede garantizar portabilidad de memoria interna.
- Coste por tarea puede empezar como estimación.
- Conflictos semánticos no se resuelven automáticamente.
- Los adapters pueden fallar.
- Los locks pueden generar deadlocks si no tienen TTL.
- Governance puede generar overhead.
- repo-map puede quedar desactualizado.
- Integration Assistant reduce trabajo, no sustituye criterio humano.

## 22. Qué no prometo

No prometo:

- agentes autónomos perfectos
- memoria interna portable
- coste exacto desde el primer día
- resolución automática de conflictos semánticos
- integración perfecta con Cursor sin validación
- mejora automática de plantillas sin ownership humano

## 23. Qué sí propongo

Sí propongo:

- contexto explícito
- planes aprobables
- run records
- audit trail
- drift detection
- fallback manual
- rollback
- coste con confidence_level
- governance por riesgo
- feedback loop para mejorar plantillas y skills

## 24. Cierre

La propuesta acepta que los agentes fallan, que Cursor puede ser opaco y que los proveedores cambian.

Por eso el foco no es autonomía total.

El foco es control operativo sobre la autonomía:

- planes
- contexto explícito
- límites de alcance
- validación
- rollback
- trazabilidad
- coste con nivel de confianza

Frase final:

No vendo autonomía total. Vendo control operativo sobre la autonomía: planes, contexto explícito, límites de alcance, validación, rollback, trazabilidad y coste con nivel de confianza.
