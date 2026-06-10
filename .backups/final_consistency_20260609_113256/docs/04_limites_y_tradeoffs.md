# 04 — Límites, vulnerabilidades y trade-offs

## 1. Idea principal

La propuesta no vende una plataforma mágica donde los agentes trabajan solos sin fallar.

Vende una capa de gobierno que acepta límites reales:

- Cursor puede ser opaco.
- Los proveedores pueden cambiar.
- La memoria interna del agente puede no ser portable.
- El coste por tarea puede no ser exacto al inicio.
- Los conflictos semánticos no se resuelven automáticamente.
- La governance puede generar overhead.

Por eso el diseño se basa en:

- adapters
- estado reconstruible
- confidence_level
- modos degradados
- governance por riesgo
- fallback manual
- rollback
- audit trail

## 2. Límite: Cursor puede ser parcialmente opaco

### Problema

No se puede asumir que Cursor exponga todo:

- sesiones completas
- usage por tarea
- control total del runtime
- export/import empresarial de estado
- gateway para todas las funciones
- logs internos completos

### Riesgo

Si la propuesta depende de esas capacidades, se vuelve frágil.

### Decisión

Cursor se trata como runtime inicial, no como fuente de verdad.

### Mitigación

- AgentRuntimeAdapter
- estado reconstruible en GitHub
- Token Ledger por niveles
- validación técnica previa
- modos degradados

### Frase de defensa

No diseño una plataforma que dependa de conocer la memoria interna de Cursor. Diseño una plataforma que persiste artefactos propios y estables alrededor del trabajo del agente.

## 3. Límite: memoria interna no portable

### Problema

No se puede garantizar que la conversación o memoria interna de un agente pueda exportarse e importarse de forma fiable.

### Riesgo

Otro desarrollador podría perder parte del reasoning interno o de pasos intermedios.

### Decisión

No prometo memoria portable. Prometo estado reconstruible.

### Qué se guarda

- plan aprobado
- base_commit
- contexto usado
- archivos previstos
- archivos realmente tocados
- decisiones explícitas
- comandos ejecutados
- tests ejecutados
- errores encontrados
- riesgos pendientes
- siguiente paso
- PR/diff/checks
- coste asociado

### Trade-off

Se pierde parte del razonamiento interno.

Se gana estabilidad, auditabilidad y handoff independiente del chat privado.

### Frase de defensa

No porto la mente del agente. Hago su trabajo reconstruible.

## 4. Límite: conflictos semánticos

### Problema

Git detecta conflictos textuales, pero no siempre conflictos semánticos.

Dos agentes pueden tocar archivos distintos y aun así romper una regla funcional compartida.

### Riesgo

Merge correcto técnicamente, pero incorrecto funcionalmente.

### Decisión

No prometo eliminar conflictos. Prometo detectarlos antes y gestionarlos mejor.

### Mitigaciones

- base_commit obligatorio
- planned_files vs touched_files
- drift checks
- static analysis
- linters
- tests afectados
- revisión de dependencias/imports
- Integration Assistant
- revisión humana en zonas críticas

### Trade-off

No se automatiza todo.

Se reduce el espacio de revisión y se priorizan riesgos.

### Frase de defensa

El Integration Assistant no sustituye al criterio humano. Reduce el espacio de revisión y escala lo crítico.

## 5. Límite: coste por tarea puede ser impreciso

### Problema

Cursor o el proveedor pueden no dar usage granular por tarea, agente o proyecto.

### Riesgo

El coste puede empezar como estimación, no como medición exacta.

### Decisión

Cada coste tiene confidence_level.

Valores:

- estimated
- imputed
- billing_correlated
- runtime_measured
- gateway_measured

### Mitigación

- metadata obligatoria
- project_id
- task_id
- agent_run_id
- cruce con billing/analytics si existe
- gateway BYOK solo si es viable y necesario

### Trade-off

Se empieza con control aproximado.

Se madura hacia medición más precisa si la plataforma lo permite.

### Frase de defensa

No prometo precisión donde la fuente no existe. Hago explícito el nivel de confianza del dato.

## 6. Límite: governance puede generar overhead

### Problema

Si todo requiere plan largo, aprobación y revisión fuerte, el equipo se ralentiza.

### Riesgo

La plataforma se convierte en burocracia.

### Decisión

Governance adaptable por riesgo.

### Perfiles

Light:

- documentación
- cambios menores
- fixes simples
- plan breve
- PR normal

Standard:

- lógica de negocio
- features medianas
- tests obligatorios
- run record completo

Strict:

- auth
- seguridad
- datos
- permisos
- infraestructura
- integraciones críticas
- reviewer senior
- checks reforzados

### Trade-off

Más control en cambios críticos.

Menos fricción en cambios de bajo riesgo.

### Frase de defensa

No aplico el mismo proceso a un README que a autenticación o infraestructura.

## 7. Límite: adapters pueden fallar

### Problema

CursorAdapter, GitHubAdapter o UsageAdapter pueden fallar o quedarse desincronizados.

### Riesgo

Pérdida de automatización, trazabilidad incompleta o interrupción del flujo.

### Decisión

Definir modos degradados.

### Modos degradados

Degraded Agent Mode:

- Cursor no disponible
- trabajo manual
- run record mínimo obligatorio

Degraded Cost Mode:

- no hay usage granular
- coste estimated
- confidence bajo

Degraded Integration Mode:

- Integration Assistant no disponible
- checklist manual de solape/drift

Degraded GitHub API Mode:

- GitHub API no disponible
- proceso manual siguiendo plantilla
- registrar incidente

### Trade-off

Se pierde automatización.

No se pierde proceso ni trazabilidad mínima.

### Frase de defensa

La plataforma debe degradar a proceso manual controlado, no romperse.

## 8. Límite: plantillas y repo-map pueden quedar obsoletos

### Problema

Las plantillas, rules, skills y repo-map pueden no reflejar el estado real del proyecto.

### Riesgo

El agente recibe mal contexto y toma malas decisiones.

### Decisión

Tratar plantillas y repo-map como activos vivos.

### Mitigación

- owners
- versionado
- estados: experimental, validated, deprecated
- CI checks
- drift detection
- regeneración automática
- métricas de uso
- revisión periódica

### Trade-off

Requiere ownership humano.

Evita que la plataforma se pudra.

### Frase de defensa

Las plantillas no son carpetas estáticas. Son activos operativos que deben medirse y mantenerse.

## 9. Límite: feedback loop no es automático mágico

### Problema

Detectar que una plantilla consume mucho no mejora la plantilla automáticamente.

### Riesgo

Se generan métricas, pero nadie actúa.

### Decisión

El feedback loop genera señales accionables para owners.

### Señales

- coste medio alto
- muchos drift warnings
- PRs rechazadas
- errores recurrentes
- conflictos por módulo
- archivos fuera de plan
- alto tiempo de onboarding

### Trade-off

La IA puede sugerir mejoras, pero el ownership sigue siendo humano.

### Frase de defensa

El feedback loop no sustituye a los owners. Les da evidencia para mejorar plantillas y skills.

## 10. Límite: Integration Assistant no debe ser punto único de fallo

### Problema

Si el Integration Assistant no está disponible o falla, la integración no puede depender de él.

### Riesgo

Bloqueo de merges o falsa confianza.

### Decisión

Integration Assistant es ayuda, no autoridad final.

### Mitigación

- checklist manual
- CI obligatoria
- static analysis
- reviewers humanos
- CODEOWNERS
- fallback a proceso GitHub normal

### Trade-off

Menos automatización.

Más resiliencia.

## 11. Límite: escalabilidad operativa

### Problema

Con muchos agentes, personas y PRs, puede haber congestión.

### Riesgo

Colas de integración largas, solapes y overhead.

### Mitigación

- tareas pequeñas
- branches cortas
- priorización por riesgo
- cola de integración
- métricas de congestión
- límites de concurrencia por módulo
- owners por área
- políticas por tipo de cambio

### Frase de defensa

Escalar no significa permitir que todos los agentes trabajen libremente. Significa controlar concurrencia, riesgo y coste.

## 12. Tabla resumen

| Riesgo | Respuesta |
|---|---|
| Cursor no expone APIs suficientes | adapters, validación técnica, modos degradados |
| No hay memoria portable | estado reconstruible |
| Coste no granular | confidence_level |
| Conflictos semánticos | drift checks, static analysis, review humana |
| Governance lenta | perfiles por riesgo |
| Adapters fallan | degraded operation |
| Plantillas obsoletas | owners, versionado, CI, métricas |
| Integration Assistant falla | checklist manual |
| Feedback loop sin acción | ownership explícito |

## 13. Qué no prometo

No prometo:

- agentes autónomos perfectos
- memoria interna portable
- coste exacto desde el primer día
- resolución automática de conflictos semánticos
- integración perfecta con Cursor sin validación
- mejora automática de plantillas sin ownership humano
- eliminación total de overhead

## 14. Qué sí propongo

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
- budget guard
- control operativo sobre autonomía

## 15. Frase final

No vendo autonomía total. Vendo control operativo sobre la autonomía: planes, contexto explícito, límites de alcance, validación, rollback, trazabilidad y coste con nivel de confianza.

## 16. Endurecimiento operativo añadido

### 16.1. GitHub no debe ser data lake

Riesgo:
`.agent-workspace` puede contaminar el repo si guarda run records crudos, snapshots, sesiones o telemetría.

Acotación:
GitHub solo guarda planes, decisiones, contexto y punteros verificables. DB/Object Store guarda detalle operativo.

### 16.2. Source of truth explícito

- Código, planes, rules, skills y profiles: GitHub.
- Runs, coste, drift, locks, cola y audit operativo: DB.
- Snapshots pesados: Object Store.

### 16.3. Consistencia eventual controlada

No asumo que los webhooks sean perfectos.

Uso:

- inbox pattern
- idempotencia por delivery_id
- event log
- reconciliación periódica
- polling de respaldo
- replay

### 16.4. Adapters no compran capacidades

Un adapter encapsula integración, pero no inventa capacidades.

Si no hay headless:
modo observado.

Si no hay usage granular:
coste estimated/imputed.

Si no hay export de sesión:
estado reconstruible desde GitHub, PRs y run record mínimo.

### 16.5. Run record mínimo

Sin run record mínimo, no hay atribución ni auditabilidad suficiente.

Campos no negociables:

- run_id
- task_id
- user_id
- repo
- base_sha
- plan_ref
- runtime_id
- model_id
- status
- mode

Si falta, el run se marca `quarantined`.

### 16.6. Drift no binario

No todo archivo fuera de plan es igual.

Se distingue entre:

- cambios tolerados
- cambios aceptables con log
- cambios que requieren replan
- cambios que bloquean PR

### 16.7. Coste honesto por tarea

Coste exacto por tarea solo existe si hay usage granular.

Si no:

- macro: fiable por factura
- estimado: predicción
- imputado: reparto aproximado
- medido: usage real

Nunca se presenta imputado como medido.

### 16.8. Integration Assistant con score

El Integration Assistant no decide por intuición.

Usa Integration Risk Score basado en:

- blast radius
- paths críticos
- drift
- dependencias
- tests afectados
- CODEOWNERS
- confianza del agente
