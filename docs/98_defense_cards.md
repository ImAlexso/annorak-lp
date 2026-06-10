# 98 — Defense Cards

Tarjetas rápidas para repasar decisiones, riesgos, mitigaciones y roadmap.

# Decisiones arquitectónicas

## D001 — Diseñar una plataforma de Agent Governance, no un nuevo IDE ni un sustituto de Cursor.

**Por qué:** La prueba no consiste en crear otro editor, sino en escalar el uso de agentes en empresa con control, trazabilidad y coste.

**Alternativa descartada:** Crear un IDE, plugin o wrapper directo de Cursor.

**Por qué no:** Duplicaría capacidades existentes y desviaría el foco del problema empresarial real.

**Línea de defensa:** No construyo mejores agentes; construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste.

## D002 — Tratar Cursor como el primer Agent Runtime soportado, no como fuente de verdad ni como única opción.

**Por qué:** Cursor es el entorno mencionado en la prueba, pero la plataforma debe resistir cambios de APIs, pricing, modelos o capacidades.

**Alternativa descartada:** Diseñar todo como Cursor-only.

**Por qué no:** Sería más rápido inicialmente, pero frágil ante cambios en Cursor o adopción de otros runtimes como VS Code Copilot, Claude Code o GitHub Agents.

**Línea de defensa:** Cursor ejecuta agentes; la plataforma conserva los artefactos críticos fuera del runtime.

## D003 — Usar adapters para runtimes de agentes, GitHub y usage/costes.

**Por qué:** Permite aislar integraciones externas y cambiar una pieza sin rediseñar el core.

**Alternativa descartada:** Integrar directamente contra APIs concretas desde el orquestador.

**Por qué no:** Acopla demasiado la plataforma a herramientas externas y dificulta la evolución.

**Línea de defensa:** El adapter traduce una intención interna a la API o mecanismo concreto de cada herramienta.

## D004 — Guardar conocimiento versionable en GitHub.

**Por qué:** GitHub ya ofrece historial, ramas, diffs, PRs, checks y revisión.

**Alternativa descartada:** Guardar planes, rules, skills y decisions solo en base de datos.

**Por qué no:** Se pierde versionado natural junto al código y se crea una fuente paralela difícil de auditar.

**Línea de defensa:** GitHub es la fuente de verdad para artefactos que deben versionarse y revisarse.

## D005 — Guardar estado operativo en una base de datos del orquestador.

**Por qué:** Costes, métricas, locks, budgets, alertas y ejecuciones necesitan consultas, dashboards y estados vivos.

**Alternativa descartada:** Guardar absolutamente todo en GitHub.

**Por qué no:** GitHub no es ideal para telemetría, presupuestos, locks temporales o agregaciones de coste.

**Línea de defensa:** GitHub guarda conocimiento versionable; la DB guarda operación viva.

## D006 — Persistir estado reconstruible, no memoria interna del agente.

**Por qué:** No se puede asumir export/import robusto de sesiones de Cursor, VS Code o cualquier otro runtime.

**Alternativa descartada:** Depender de exportar chats o sesiones del agente.

**Por qué no:** Puede no estar soportado, puede romperse y puede no servir como base empresarial.

**Línea de defensa:** No porto la mente del agente; hago su trabajo reconstruible.

## D007 — Registrar el Agent Run Execution Context en cada ejecución.

**Por qué:** No basta con saber la rama. Hay que saber dónde y cómo ejecutó realmente el agente.

**Alternativa descartada:** Registrar solo task_id y branch.

**Por qué no:** No permite auditar si el cambio ocurrió en local, worktree, cloud, VM o GitHub-hosted.

**Línea de defensa:** No solo quiero saber qué rama cambió; quiero saber dónde, con qué runtime, desde qué commit, con qué permisos y con qué modelo.

## D008 — Usar worktrees o entornos aislados para ejecuciones de agentes cuando sea posible.

**Por qué:** Permiten que varios agentes trabajen sobre ramas distintas sin pisar el working directory principal.

**Alternativa descartada:** Permitir que todos los agentes trabajen sobre la misma carpeta local.

**Por qué no:** Aumenta riesgo de mezclar cambios, romper el estado local del dev o dificultar rollback.

**Línea de defensa:** Branch es la línea de cambios; worktree es la carpeta física donde esa rama se ejecuta.

## D009 — Distinguir entre runtime, branch y execution_location.

**Por qué:** Un agente puede ejecutar en local, worktree, remote SSH, cloud agent o GitHub-hosted.

**Alternativa descartada:** Asumir que todo ocurre en el IDE local.

**Por qué no:** Cursor/VS Code/Copilot/Claude pueden trabajar en distintos entornos y eso afecta trazabilidad y control.

**Línea de defensa:** Runtime es la herramienta; branch es la línea Git; worktree/location es dónde se modifican realmente los archivos.

## D010 — Aplicar un workflow plan-first.

**Por qué:** Permite revisar intención, contexto, riesgos y alcance antes de que el agente toque código.

**Alternativa descartada:** Permitir ejecución directa del agente.

**Por qué no:** Más rápido, pero menos controlable en proyectos grandes y zonas críticas.

**Línea de defensa:** Primero plan, luego aprobación proporcional al riesgo, después ejecución.

## D011 — Usar governance adaptable por riesgo.

**Por qué:** Evita burocracia innecesaria en tareas simples y refuerza control en zonas críticas.

**Alternativa descartada:** Un único proceso para todos los cambios.

**Por qué no:** Ralentiza cambios simples o deja demasiado libres los críticos.

**Línea de defensa:** No aplico el mismo proceso a documentación que a autenticación o infraestructura.

## D012 — Priorizar recuperación determinista para código y RAG como apoyo textual.

**Por qué:** El código tiene estructura: rutas, símbolos, imports, tests y dependencias suelen ser más fiables que embeddings puros.

**Alternativa descartada:** Usar RAG para todo el contexto.

**Por qué no:** Puede recuperar fragmentos semánticamente parecidos pero técnicamente irrelevantes.

**Línea de defensa:** Para código priorizo recuperación determinista y análisis estructural; para conocimiento textual uso RAG como apoyo.

## D013 — Añadir Context Explainability en planes y run records.

**Por qué:** Sin memoria interna portable, hay que explicar operacionalmente qué contexto se usó y por qué.

**Alternativa descartada:** Guardar solo el plan final.

**Por qué no:** No es suficiente para auditoría, post-mortem o handoff.

**Línea de defensa:** No guardo chain-of-thought privada; guardo justificación operacional.

## D014 — Tratar locks como detección de solape, no como garantía de prevención.

**Por qué:** Los agentes pueden tocar archivos no previstos y los conflictos semánticos no siempre son textuales.

**Alternativa descartada:** Vender locks por path como solución de conflictos.

**Por qué no:** Sería poco realista.

**Línea de defensa:** No elimino conflictos; los hago visibles antes y los gestiono mejor.

## D015 — Definir Integration Assistant como analizador de riesgo, no como decisor final.

**Por qué:** Los conflictos semánticos complejos requieren criterio humano.

**Alternativa descartada:** Automatizar resolución de conflictos con un agente.

**Por qué no:** Puede generar falsa confianza y errores difíciles de detectar.

**Línea de defensa:** El Integration Assistant reduce el espacio de revisión, pero no sustituye al humano.

## D016 — Usar Token Ledger con confidence_level.

**Por qué:** La precisión de coste depende de la telemetría disponible en Cursor, runtime, proveedor o gateway.

**Alternativa descartada:** Prometer coste exacto por tarea desde el inicio.

**Por qué no:** Puede ser imposible si Cursor o proveedor no exponen esa granularidad.

**Línea de defensa:** No prometo precisión donde la fuente no existe.

## D017 — Añadir Budget Guard.

**Por qué:** El coste no debe medirse solo al final; debe condicionar la ejecución.

**Alternativa descartada:** Usar el ledger solo como contabilidad posterior.

**Por qué no:** No evita sobrecostes durante el trabajo.

**Línea de defensa:** El coste no solo se mide; condiciona ejecución.

## D018 — Diseñar modos degradados.

**Por qué:** Adapters, APIs o agentes pueden fallar.

**Alternativa descartada:** Asumir que todas las integraciones funcionan siempre.

**Por qué no:** No es realista en una plataforma empresarial.

**Línea de defensa:** Si falla automatización, degradamos a proceso manual controlado sin perder trazabilidad mínima.

## D019 — Definir rollback, recovery e incident records como parte del flujo.

**Por qué:** Los agentes pueden romper CI, main o introducir cambios no previstos.

**Alternativa descartada:** Confiar en que PR y CI sean suficientes.

**Por qué no:** No cubre recuperación operacional ni aprendizaje post-mortem.

**Línea de defensa:** No evito todos los fallos; hago que sean recuperables y auditables.

## D020 — Medir calidad de plantillas mediante métricas de uso real.

**Por qué:** Una plantilla buena debe reducir coste, drift, errores y tiempo de onboarding.

**Alternativa descartada:** Validar plantillas solo por revisión manual inicial.

**Por qué no:** No captura rendimiento real en proyectos.

**Línea de defensa:** Las plantillas son activos vivos que deben medirse y mejorarse.

## D021 — Usar métricas como feedback para mejorar templates, skills y repo-map.

**Por qué:** El sistema debe aprender operacionalmente de coste, drift, errores y rechazos.

**Alternativa descartada:** Recolectar métricas solo para dashboards.

**Por qué no:** No cierra el ciclo de mejora.

**Línea de defensa:** El feedback loop no sustituye owners; les da evidencia para mejorar.

## D022 — Construir un Audit Trail completo por cambio relevante.

**Por qué:** En proyectos de cliente hay que explicar qué se hizo, quién aprobó, con qué contexto, qué cambió, qué tests pasaron y cuánto costó.

**Alternativa descartada:** Confiar solo en el historial de Git.

**Por qué no:** Git muestra cambios, pero no siempre plan, contexto, riesgo, coste o aprobación operacional.

**Línea de defensa:** Git dice qué cambió; el audit trail explica por qué, con qué contexto, quién lo aprobó y cuánto costó.

## D023 — Template Registry debe reutilizar conocimiento operativo, no solo scaffold.

**Por qué:** El valor está en capturar estructura, rules, skills, docs, GitHub config, project-context y repo-map inicial.

**Alternativa descartada:** Plantillas como simple boilerplate de código.

**Por qué no:** No resuelve contexto, reglas ni calidad de trabajo de agentes.

**Línea de defensa:** Una plantilla no reutiliza solo código; reutiliza conocimiento operativo.

## D024 — Todo flujo automatizado debe tener equivalente manual mínimo.

**Por qué:** La plataforma debe seguir funcionando aunque fallen runtimes, adapters, APIs o usage.

**Alternativa descartada:** Bloquear operación cuando falla una integración.

**Por qué no:** Inaceptable en operación empresarial.

**Línea de defensa:** Perdemos automatización, no trazabilidad mínima.

## D025 — Usar GitHub como fuente de artefactos versionables y DB/Object Store para telemetría cruda.

**Por qué:** Evita contaminar el repo con run records crudos, sesiones, snapshots y logs de agentes.

**Alternativa descartada:** Guardar todo dentro de .agent-workspace.

**Por qué no:** Convierte GitHub en un data lake, degrada diffs y genera ruido en PRs.

**Línea de defensa:** GitHub guarda artefactos revisables; la DB guarda operación viva.

## D026 — Sincronizar GitHub y DB mediante inbox pattern, idempotencia, event log y reconciliación periódica.

**Por qué:** Los webhooks pueden fallar, llegar duplicados o llegar fuera de orden.

**Alternativa descartada:** Confiar solo en webhooks en tiempo real.

**Por qué no:** No es robusto para una plataforma empresarial.

**Línea de defensa:** El webhook acelera; la reconciliación garantiza.

## D027 — Distinguir Orchestrated Mode y Observed Mode según capacidades reales del runtime.

**Por qué:** Un adapter no puede inventar headless, usage granular o export de sesión.

**Alternativa descartada:** Prometer un único modo operativo para todos los runtimes.

**Por qué no:** Sería falso si Cursor/Codex/Claude Code no exponen las mismas capacidades.

**Línea de defensa:** Adapters encapsulan capacidades; no las inventan.

## D028 — Definir run record mínimo obligatorio con estado quarantined si falta metadata crítica.

**Por qué:** Sin campos mínimos no hay atribución, audit trail ni coste defendible.

**Alternativa descartada:** Permitir ejecuciones sin metadata mínima.

**Por qué no:** Convierte el modo degradado en un coladero.

**Línea de defensa:** Sin run_id, task_id, base_sha y responsable no hay auditabilidad suficiente.

## D029 — Separar agent_id, agent_profile_id, runtime_id, model_id, provider_id, run_id, user_id y task_id.

**Por qué:** Token Ledger y audit trail requieren atribución precisa de persona, tarea, runtime, modelo y ejecución.

**Alternativa descartada:** Usar un único agent_id genérico.

**Por qué no:** Mezcla perfil, instancia, modelo y proveedor; debilita auditoría y coste.

**Línea de defensa:** task_id agrupa trabajo; run_id identifica ejecución; agent_profile_id versiona configuración; runtime/model/provider explican cómo se ejecutó.

## D030 — Modelar drift como score con tolerancias, allowlists, globs y bloqueos por zona crítica.

**Por qué:** planned_files vs touched_files es demasiado binario y genera ruido con formatters/refactors.

**Alternativa descartada:** Bloquear cualquier archivo fuera de plan.

**Por qué no:** Sería burocrático y poco realista.

**Línea de defensa:** Drift no es binario; se calcula y se gobierna por riesgo.

## D031 — Usar scheduling de integración por riesgo, SLO, cliente, módulo, dependencias y aging.

**Por qué:** Una cola FIFO puede convertirse en cuello de botella o bloquear tareas críticas.

**Alternativa descartada:** Integrar PRs por orden de llegada.

**Por qué no:** No respeta criticidad, dependencias ni prioridad de cliente.

**Línea de defensa:** Gobernar concurrencia no es bloquear; es priorizar con reglas explícitas.

## D032 — Distinguir coste macro, estimado, imputado y medido, con cierre contable mensual.

**Por qué:** confidence_level no basta si no se reconcilia contra factura real.

**Alternativa descartada:** Mostrar estimaciones por tarea sin reconciliación.

**Por qué no:** Puede inducir a error financiero.

**Línea de defensa:** El coste exacto por tarea solo existe si la fuente da usage granular; si no, lo etiqueto como estimado o imputado.

## D033 — Definir Integration Risk Score cuantificable.

**Por qué:** Si el Integration Assistant no tiene criterios medibles, suena a humo.

**Alternativa descartada:** Que el agente revise conflictos de forma cualitativa.

**Por qué no:** No es auditable ni defendible.

**Línea de defensa:** El Integration Assistant no decide por magia; calcula riesgo y escala.

# Riesgos

## R001 — Cursor no expone APIs suficientes para sesiones, runs o usage granular.

**Impacto:** Alto

**Por qué importa:** Si la plataforma depende de datos que Cursor no expone, el diseño se vuelve frágil.

**Mitigación:** Tratar Cursor como runtime, no como fuente de verdad. Usar adapters, estado reconstruible, captura de coste por niveles y modos degradados.

**Línea de defensa:** No dependo de que Cursor exponga todo. Persisto artefactos propios y estables alrededor del trabajo del agente.

## R002 — No se puede portar la memoria interna del agente.

**Impacto:** Medio

**Por qué importa:** Otro desarrollador podría no heredar todo el razonamiento o contexto implícito de una sesión previa.

**Mitigación:** Persistir estado reconstruible: plan, contexto usado, base_commit, decisiones, archivos tocados, tests, riesgos y siguiente paso.

**Línea de defensa:** No porto la mente del agente. Hago su trabajo reconstruible.

## R003 — Conflictos semánticos no detectados por Git.

**Impacto:** Alto

**Por qué importa:** Dos PRs pueden no tener conflicto textual y aun así romper una regla funcional común.

**Mitigación:** Drift checks, planned_files vs touched_files, static analysis, tests afectados, revisión de dependencias e Integration Assistant.

**Línea de defensa:** Git detecta conflictos textuales. Mi propuesta añade mecanismos para detectar riesgos semánticos y escalar a humano.

## R004 — Coste por tarea impreciso.

**Impacto:** Medio

**Por qué importa:** Si Cursor o el proveedor no dan usage granular, no se puede atribuir coste exacto a una tarea desde el día uno.

**Mitigación:** Usar confidence_level: estimated, billing_correlated, runtime_measured, gateway_measured.

**Línea de defensa:** No prometo precisión donde la fuente no existe. Hago explícito el nivel de confianza del dato.

## R005 — Governance excesiva ralentiza al equipo.

**Impacto:** Medio

**Por qué importa:** Si todo requiere el mismo nivel de aprobación, el sistema puede convertirse en burocracia.

**Mitigación:** Aplicar perfiles Light, Standard y Strict según riesgo del cambio.

**Línea de defensa:** No aplico el mismo proceso a un README que a autenticación o infraestructura.

## R006 — repo-map, plantillas, rules o skills quedan obsoletos.

**Impacto:** Medio

**Por qué importa:** El agente puede recibir contexto incorrecto y tomar malas decisiones.

**Mitigación:** Owners, versionado, estados de madurez, validación en CI, drift detection y métricas por plantilla.

**Línea de defensa:** Las plantillas no son carpetas estáticas. Son activos operativos que deben medirse y mantenerse.

## R007 — Adapters fallan o se desincronizan.

**Impacto:** Alto

**Por qué importa:** Si falla CursorAdapter, GitHubAdapter o UsageAdapter, se puede perder automatización o trazabilidad parcial.

**Mitigación:** Definir modos degradados y fallback manual controlado.

**Línea de defensa:** La plataforma debe degradar a proceso manual controlado, no romperse.

## R008 — Integration Assistant se interpreta como resolución automática de conflictos.

**Impacto:** Medio

**Por qué importa:** Vender resolución automática de conflictos semánticos sería poco realista.

**Mitigación:** Definirlo como Merge Risk Analyzer: detecta, prioriza, recomienda y escala a humano.

**Línea de defensa:** El Integration Assistant reduce el espacio de revisión; no sustituye el criterio humano.

## R009 — Feedback loop sin ownership real.

**Impacto:** Medio

**Por qué importa:** Las métricas no mejoran plantillas por sí solas si nadie es responsable.

**Mitigación:** Asignar owners a templates/skills y revisar métricas de coste, drift, errores y PRs rechazadas.

**Línea de defensa:** El feedback loop no automatiza mágicamente la mejora; genera señales accionables para owners.

## R010 — Colas largas de integración con muchos agentes.

**Impacto:** Medio

**Por qué importa:** Muchos PRs concurrentes pueden crear congestión y ralentizar al equipo.

**Mitigación:** Tareas pequeñas, branches cortas, priorización por riesgo, detección de solapes, límites por módulo y cola de integración.

**Línea de defensa:** Escalar no significa dejar a todos los agentes trabajar libremente; significa controlar concurrencia, riesgo y coste.

## R011 — Contaminación del repo por telemetría de agentes.

**Impacto:** Alto

**Por qué importa:** .agent-workspace puede crecer rápido y generar ruido en PRs, diffs y revisiones.

**Mitigación:** Hacer .agent-workspace pointers-only y mover run records crudos, snapshots y sesiones a DB/Object Store.

**Línea de defensa:** GitHub no es data lake; GitHub guarda artefactos versionables y punteros.

## R012 — Desincronización GitHub ↔ DB.

**Impacto:** Alto

**Por qué importa:** Webhooks pueden fallar, duplicarse o llegar fuera de orden.

**Mitigación:** Inbox pattern, idempotencia, event log, reconciliación periódica, polling y replay.

**Línea de defensa:** No confío solo en webhooks; reconcilio contra GitHub como red de seguridad.

## R013 — Adapters vistos como portabilidad completa.

**Impacto:** Medio

**Por qué importa:** Un adapter no puede inventar capacidades que el runtime no ofrece.

**Mitigación:** Distinguir Orchestrated Mode y Observed Mode.

**Línea de defensa:** Adapters encapsulan capacidades; no las crean.

## R014 — Modo degradado sin run record mínimo suficiente.

**Impacto:** Alto

**Por qué importa:** Sin campos mínimos no hay audit trail ni atribución de coste/persona/tarea.

**Mitigación:** Schema obligatorio, estado quarantined y bloqueo/review en zonas críticas.

**Línea de defensa:** Modo degradado no significa sin control.

## R015 — Drift detection demasiado ruidoso.

**Impacto:** Medio

**Por qué importa:** planned_files vs touched_files puede generar falsos positivos con formatters, generated files o refactors.

**Mitigación:** Drift score con tolerancias, allowlists, globs y bloqueos por rutas críticas.

**Línea de defensa:** Drift no es binario; se gobierna por riesgo.

## R016 — Coste por tarea no reconciliado contra factura real.

**Impacto:** Medio

**Por qué importa:** Estimaciones o imputaciones pueden no cuadrar con coste real del proveedor.

**Mitigación:** Monthly cost closing y clasificación estimated/imputed/measured.

**Línea de defensa:** No presento coste imputado como medido.

# Roadmap

## Fase 0 — Validación técnica

**Objetivo:** Confirmar qué capacidades reales existen antes de prometer integración profunda.

**Acciones:**

- validar APIs reales de Cursor
- validar Plan Mode, CLI, headless o Cloud Agents si aplica
- validar analytics/usage disponible
- validar si existe granularidad útil por usuario, modelo o run
- validar BYOK/gateway y sus límites
- validar automatización con GitHub API
- validar si se puede exportar/importar sesión o solo generar artefactos externos
- validar si se pueden obtener logs o usage exportable

**Criterios de éxito:**

- separar capacidades confirmadas de supuestos
- definir qué queda en integración real y qué queda en fallback
- confirmar si el coste empieza como estimated o puede ser runtime_measured

**Riesgo principal:** Descubrir que Cursor no expone capacidades suficientes para automatizar todo lo deseado.

**Mitigación:** Mantener el diseño basado en estado reconstruible, GitHub y modos degradados.

## Fase 1 — Diseño operativo

**Objetivo:** Definir el modelo de trabajo antes de construir plataforma.

**Acciones:**

- modelo de datos común
- estructura .agent-workspace
- formato de plan
- formato de run record
- formato de context snapshot
- plantillas base
- niveles de autonomía
- perfiles de governance
- política de coste y budgets
- workflow de aprobación
- estrategia de drift y merge
- lifecycle de templates y skills
- modos degradados

**Criterios de éxito:**

- el flujo puede explicarse de extremo a extremo
- cada artefacto tiene propietario y ubicación
- se sabe qué va en GitHub y qué va en DB
- se sabe qué automatizar y qué escalar a humano

**Riesgo principal:** Diseñar demasiado proceso y generar overhead.

**Mitigación:** Aplicar governance adaptable por riesgo.

## Fase 1.5 — Endurecimiento operativo

**Objetivo:** Cerrar huecos de operación empresarial antes de escalar la plataforma.

**Acciones:**

- definir GitHub vs DB source-of-truth
- hacer .agent-workspace pointers-only
- definir run record mínimo
- normalizar identidad y atribución
- implementar inbox pattern para eventos
- añadir reconciliación GitHub ↔ DB
- definir drift policy con tolerancias
- definir scheduling de integración
- definir cost closing mensual
- definir Integration Risk Score

**Criterios de éxito:**

- GitHub no contiene telemetría cruda
- cada run tiene metadata mínima
- cada coste tiene confidence_level
- cada PR tiene risk score o revisión equivalente
- webhooks pueden fallar sin perder trazabilidad
- los modos orquestado y observado están documentados

**Riesgo principal:** Aumentar complejidad operativa.

**Mitigación:** Aplicar el endurecimiento por riesgo y mantener fallback manual controlado.

## Fase 2 — Piloto controlado

**Objetivo:** Probar la tesis con alcance limitado, sin venderlo como producto final.

**Acciones:**

- una plantilla representativa
- un proyecto piloto
- plans versionados
- run records
- context discovery básico
- coste estimated
- detección básica de solape
- flujo issue -> plan -> branch -> PR
- checklist manual de drift
- revisión de overhead real

**Criterios de éxito:**

- se puede hacer handoff entre desarrolladores usando run records
- se puede reconstruir una ejecución sin leer el chat original
- se puede atribuir coste aunque sea estimated
- se detectan desviaciones de scope básicas
- el equipo no percibe overhead excesivo en tareas simples

**Riesgo principal:** El piloto se vuelva demasiado manual o demasiado pesado.

**Mitigación:** Limitar alcance y medir fricción real.

## Fase 3 — Plataforma interna

**Objetivo:** Convertir el proceso validado en plataforma interna escalable.

**Acciones:**

- Annorak Portal
- dashboards
- Token Ledger persistente
- Budget Guard
- context builders avanzados
- Integration Assistant
- comparativa de proveedores/modelos
- feedback loop de templates/skills
- métricas de eficacia
- alertas de drift y coste
- cola de integración por riesgo

**Criterios de éxito:**

- coste visible por proyecto/tarea/persona/agente
- plantillas mejoran a partir de métricas
- drift y solapes son visibles antes del merge
- la governance se adapta por riesgo
- existen modos degradados documentados

**Riesgo principal:** Complejidad operacional de la plataforma.

**Mitigación:** Mantener el núcleo simple y activar controles avanzados solo donde el riesgo lo justifique.
