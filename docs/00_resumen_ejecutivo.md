# 00 — Resumen ejecutivo

## Tesis central

Annorak no necesita simplemente usar agentes. Eso ya lo hace. El problema real es cómo escalar el uso de agentes de IA dentro de una empresa cuando hay muchos proyectos, muchas personas, varios agentes trabajando en paralelo y coste real asociado a tokens.

Mi propuesta no sustituye Cursor ni crea otro IDE. Propone una plataforma interna de Agent Governance sobre Cursor y GitHub.

Cursor actúa como runtime inicial de agentes.

GitHub mantiene el código y el conocimiento versionable.

El orquestador coordina plantillas, planes, permisos, solapes, integración, budgets y costes.

La base de datos guarda telemetría, ejecuciones, estados vivos, métricas, budgets y coste normalizado.

## Frase central

No construyo mejores agentes; construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste.

## Lectura estratégica

Los tres problemas del enunciado no son tres sistemas separados. Son partes de una misma plataforma interna:

template -> project -> task -> plan -> agent run -> diff/PR -> tests -> cost

La propuesta resuelve:

1. Arranque repetible de proyectos mediante plantillas versionadas.
2. Colaboración multiagente mediante planes, run records, ramas, PRs y control de drift.
3. Coste por tokens mediante Token Ledger proveedor-agnóstico con nivel de confianza.

## Principio clave

No prometo que los agentes no fallen.

Diseño un sistema para que sus acciones sean:

- planificadas
- trazables
- revisables
- recuperables
- integrables
- medibles en coste
- gobernadas por niveles de riesgo

## Solución en una frase

Una capa de gobierno empresarial que convierte el uso individual de agentes en un proceso operativo:

plan -> ejecución controlada -> PR -> validación -> audit trail -> coste atribuible

## Componentes principales

### Template Registry

Sistema de plantillas versionadas para arrancar proyectos desde estructura, rules, skills, documentación y configuración GitHub.

### Project Agent Workspace

Espacio dentro del repo para guardar contexto reconstruible:

- project-context
- repo-map
- plans
- run-records
- decisions
- risk-policies

### Plan-first workflow

Los agentes no ejecutan cambios relevantes sin plan previo y aprobación proporcional al riesgo.

### Context Discovery

El agente no lee todo el repo.

Para código se prioriza recuperación determinista y análisis estructural.

Para documentación y conocimiento textual se usa RAG como apoyo.

### Drift and Conflict Control

Las ramas y PRs no eliminan conflictos. Los canalizan.

El sistema añade detección de solapes, drift, archivos fuera de plan y cambios semánticamente sensibles.

### Token Ledger

Registro del coste por proyecto, tarea, persona, agente, proveedor y modelo.

No se promete precisión perfecta desde el día uno. Cada dato de coste tiene confidence_level.

### Budget Guard

El coste no solo se mide. Condiciona ejecución mediante budgets, alertas, límites y escalado humano.

### Degraded Operation

Si falla Cursor, GitHub API, usage o algún adapter, el sistema degrada a proceso manual controlado sin perder trazabilidad mínima.

## Diferencial

La propuesta no vende automatización total.

Vende control operativo sobre la autonomía:

- contexto explícito
- planes aprobables
- límites de alcance
- detección de drift
- validación
- fallback
- rollback
- audit trail
- coste con nivel de confianza

## Qué no prometo

No prometo:

- agentes autónomos perfectos
- memoria interna portable
- coste exacto desde el primer día
- resolución automática de conflictos semánticos
- integración perfecta con Cursor sin validación
- mejora automática de plantillas sin ownership humano

## Qué sí propongo

Propongo un sistema que permite responder:

- qué agente hizo qué
- con qué plan
- con qué contexto
- sobre qué commit
- qué cambió
- qué tests pasaron
- quién aprobó
- cuánto costó
- qué riesgo queda
- cómo revertirlo

## Frase de cierre

No vendo autonomía total. Vendo control operativo sobre la autonomía: planes, contexto explícito, límites de alcance, validación, rollback, trazabilidad y coste con nivel de confianza.
