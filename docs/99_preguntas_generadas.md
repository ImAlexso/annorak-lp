# 99 — Preguntas generadas

Preguntas de defensa oral generadas desde `data/defense_questions.json`.

## Q001 — ¿Qué diferencia esto de usar GitHub + Cursor manualmente?

GitHub + Cursor manualmente puede servir para una persona, pero no garantiza contexto compartido, planes versionados, run records, budgets, audit trail, detección de drift ni coste atribuible por tarea o proyecto.

**Mensaje clave:** No sustituyo GitHub ni Cursor. Los convierto en parte de un proceso gobernado.

## Q002 — ¿Qué pasa si Cursor no permite exportar sesiones?

No dependo de exportar sesiones. Persisto estado reconstruible: plan aprobado, base_commit, contexto usado, decisiones explícitas, archivos tocados, tests ejecutados, errores, riesgos y siguiente paso.

**Mensaje clave:** No porto la memoria interna del agente. Hago su trabajo reconstruible.

## Q003 — ¿Eso sustituye el reasoning interno del agente?

No. Capturo evidencia operacional: inputs relevantes, contexto seleccionado, plan, decisiones explícitas, diff, tests, resultado, coste y riesgos. No prometo capturar chain-of-thought privada.

**Mensaje clave:** Para handoff y auditoría de proceso, la evidencia operacional es más estable que depender de memoria privada.

## Q004 — ¿Qué pasa si Cursor no da tokens por tarea?

El Token Ledger usa niveles de confianza: estimated, billing_correlated, runtime_measured y gateway_measured. Si no hay granularidad fina, se empieza con estimación y metadata obligatoria.

**Mensaje clave:** No prometo precisión donde la fuente no existe.

## Q005 — ¿Cómo funcionaría un gateway BYOK?

Solo como fase avanzada. El runtime usaría una clave o endpoint controlado por Annorak. El gateway mediría tokens, aplicaría budgets, registraría coste y reenviaría al proveedor. No asumo que sea viable para todas las funciones de Cursor sin validación.

**Mensaje clave:** Gateway es opción de control fuerte, no requisito inicial.

## Q006 — ¿El Integration Assistant resuelve conflictos?

No. Detecta PRs solapadas, revisa run records, compara diffs, revisa tests, propone orden de merge, marca riesgos y escala a humano en zonas críticas.

**Mensaje clave:** Reduce el espacio de revisión; no sustituye el criterio humano.

## Q007 — ¿Las ramas y PRs solucionan conflictos?

No. Las ramas y PRs canalizan el conflicto, pero Git solo detecta conflictos textuales. Por eso añado drift checks, planned_files vs touched_files, static analysis, tests afectados y revisión humana en zonas críticas.

**Mensaje clave:** No prometo eliminar conflictos; prometo detectarlos antes y gestionarlos mejor.

## Q008 — ¿Qué es drift?

Drift es la diferencia entre el contexto sobre el que el agente planificó y el estado actual del repo. Si main cambia desde el base_commit y afecta al módulo trabajado, el plan puede quedar desactualizado.

**Mensaje clave:** El plan debe revalidarse si cambia el contexto base.

## Q009 — ¿Qué es drift invisible?

Es un cambio no previsto que no genera conflicto textual evidente pero puede afectar funcionalidad: refactors no declarados, cambios de imports, dependencias nuevas, contratos internos modificados o code smells.

**Mensaje clave:** Se detecta con planned vs touched files, static analysis, tests afectados y revisión de dependencias.

## Q010 — ¿No es demasiada burocracia?

No si la governance es adaptable. Documentación usa flujo ligero; bugs pequeños usan plan breve; lógica de negocio requiere plan y tests; auth, seguridad o infra requieren aprobación fuerte.

**Mensaje clave:** No aplico el mismo proceso a un README que a autenticación.

## Q011 — ¿Por qué GitHub y base de datos?

GitHub guarda conocimiento versionable: código, planes, decisions, rules, skills, PRs, diffs y checks. La base de datos guarda estado operativo: ejecuciones, costes, métricas, solapes, budgets y dashboards.

**Mensaje clave:** GitHub para historia y revisión; DB para operación y métricas.

## Q012 — ¿Qué pasa si falla un adapter?

El sistema entra en modo degradado. Si falla Cursor, trabajo manual con run record mínimo. Si falla usage, coste estimated. Si falla Integration Assistant, checklist manual de solape/drift.

**Mensaje clave:** Se pierde automatización, no proceso ni trazabilidad mínima.

## Q013 — ¿Qué componente es imprescindible?

El núcleo mínimo es Template Registry, plan-first workflow, run record, GitHub PR flow y Token Ledger con confidence_level.

**Mensaje clave:** Lo demás puede madurar por fases.

## Q014 — ¿Por qué no guardar todo en GitHub?

Porque GitHub no es ideal para métricas operativas, locks activos, presupuestos, alertas, dashboards o agregados de coste. Es mejor para artefactos versionables.

**Mensaje clave:** No todo estado vivo debe versionarse en Git.

## Q015 — ¿Por qué no guardar todo en base de datos?

Porque perderíamos ramas, PRs, diffs, reviews y auditoría técnica natural de GitHub. Los artefactos que afectan al proyecto deben versionarse junto al repo.

**Mensaje clave:** La DB no debe reemplazar a GitHub.

## Q016 — ¿Cómo haces rollback?

Con PRs y Git como base: revert PR, rollback plan en cambios críticos, incident record si rompe CI/main, forced human review y replan obligatorio si drift alto.

**Mensaje clave:** No evito todos los fallos; hago que sean recuperables y auditables.

## Q017 — ¿Quién mantiene plantillas y skills?

Cada plantilla debe tener owner, versión, estado de madurez y métricas de uso. Las métricas de coste, drift, errores y PRs rechazadas alimentan revisiones periódicas.

**Mensaje clave:** Las plantillas son activos vivos, no carpetas estáticas.

## Q018 — ¿Cómo sabes que una plantilla es buena?

Por métricas: bajo coste medio por tarea, pocos drift warnings, pocos archivos fuera de plan, menor tiempo de onboarding, menos PRs rechazadas y menos conflictos por módulo.

**Mensaje clave:** La calidad de plantilla se mide por uso real.

## Q019 — ¿Cómo se evita que repo-map quede obsoleto?

Con validación automática: generación en CI, check de repo-map, advertencias si cambian módulos críticos, notificación a owner y required check si cambia estructura sensible.

**Mensaje clave:** No se deja a disciplina manual.

## Q020 — ¿Por qué context discovery y no solo RAG?

Porque el código tiene estructura. Para código uso rutas, símbolos, imports, dependencias, tests y CODEOWNERS. RAG lo dejo como apoyo para documentación, decisiones históricas y contexto textual.

**Mensaje clave:** Para código, recuperación determinista y análisis estructural; para texto, RAG como apoyo.

## Q021 — ¿Cómo escalas con muchos agentes?

No dejando que todos trabajen libremente. Se escala con tareas pequeñas, branches cortas, base_commit, detección de solapes, cola de integración, governance por riesgo y límites por módulo.

**Mensaje clave:** Escalar agentes exige controlar concurrencia, riesgo y coste.

## Q022 — ¿Qué pasa si hay colas largas de integración?

Se prioriza por riesgo, impacto y dependencia. PRs de bajo riesgo entran rápido; PRs solapadas entran en cola; PRs críticas requieren revisión reforzada; PRs con drift alto requieren replan.

**Mensaje clave:** La cola no es FIFO simple; se prioriza por riesgo e impacto.

## Q023 — ¿Cómo controlas el coste antes de que se dispare?

Con Budget Guard: budget por proyecto y tarea, alerta al 70%, aprobación extra al 90%, bloqueo o escalado al 100%, límite de reintentos, límite de contexto y política de modelo por riesgo.

**Mensaje clave:** El coste no solo se mide; condiciona ejecución.

## Q024 — ¿Qué pasa si los proveedores cambian precios?

El Token Ledger usa una tabla de precios por provider/model con validez temporal. Permite atribuir coste por periodo, comparar modelos y mantener histórico.

**Mensaje clave:** El sistema es proveedor-agnóstico.

## Q025 — ¿Cuál es el mayor riesgo de tu propuesta?

Prometer más integración de la que Cursor permite. Por eso diseño con adapters, modos degradados, estado reconstruible y confidence_level en costes.

**Mensaje clave:** El diseño asume incertidumbre técnica y la gestiona.

## Q026 — ¿No estás convirtiendo GitHub en un data lake de telemetría?

No. .agent-workspace es pointers-only. GitHub guarda planes, decisiones y punteros verificables. Run records crudos, sesiones, snapshots, drift raw y coste viven en DB/Object Store.

**Mensaje clave:** GitHub guarda artefactos versionables; la DB guarda operación viva.

## Q027 — ¿Cómo sincronizas GitHub y la DB?

Con webhooks persistidos mediante inbox pattern, idempotencia por delivery_id, event log, reconciliación periódica contra GitHub API, polling de respaldo y replay.

**Mensaje clave:** El webhook acelera; la reconciliación garantiza.

## Q028 — ¿Un adapter garantiza que puedes cambiar Cursor por otro runtime?

No. Un adapter encapsula integración, pero no inventa capacidades. Si falta headless, usage o export, el modelo operativo degrada a observado o estimated.

**Mensaje clave:** Adapters encapsulan capacidades; no las crean.

## Q029 — ¿Qué es el modo observado?

Es cuando el runtime no permite orquestación programática completa. El humano dispara el agente y la plataforma observa GitHub, PRs, checks, run record mínimo y coste estimado/imputado.

**Mensaje clave:** Si no puedo orquestar, observo y mantengo trazabilidad mínima.

## Q030 — ¿Qué campos mínimos exige un run record?

run_id, task_id, user_id, agent_profile_id, runtime_id, model_id, provider_id, repo, base_sha, started_at, status, mode y plan_ref.

**Mensaje clave:** Sin metadata mínima no hay atribución ni auditabilidad.

## Q031 — ¿Qué pasa si falta metadata mínima?

El run queda quarantined. No entra en métricas definitivas ni coste medido y puede bloquear merge si afecta a zonas críticas, salvo override humano justificado.

**Mensaje clave:** Modo degradado no significa sin control.

## Q032 — ¿Qué diferencia hay entre agent_id y agent_profile_id?

agent_profile_id es la configuración versionada: prompt, tools y policy. agent_id es la instancia lógica/efímera de agente en una ejecución concreta.

**Mensaje clave:** Perfil versiona configuración; agent_id identifica instancia.

## Q033 — ¿Cómo evitas que drift detection genere ruido?

Con tolerancias, allowlists, globs, generated files permitidos, formatters tolerados, scoring por riesgo y bloqueo solo en rutas críticas o cambios no autorizados.

**Mensaje clave:** Drift no es binario; se gobierna por riesgo.

## Q034 — ¿Cómo priorizas la cola de integración?

No uso FIFO simple. Priorizo por risk_score, SLO restante, tier de cliente, criticidad del módulo, dependencias y aging para evitar starvation.

**Mensaje clave:** Gobernar concurrencia es priorizar explícitamente.

## Q035 — ¿Cómo defiendes coste por tarea si no hay usage granular?

Distingo coste macro fiable, coste estimado, coste imputado y coste medido. Nunca presento imputado como medido y reconcilio mensualmente contra factura real.

**Mensaje clave:** El coste exacto por tarea solo existe si la fuente da granularidad.
