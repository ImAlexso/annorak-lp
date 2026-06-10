# Lectura guiada — Annorak Agent Governance Platform

## 0. Idea general

La prueba técnica de Annorak no va realmente de programar un MVP ni de crear otro IDE. Va de demostrar que sabemos pensar cómo una empresa puede usar agentes de IA para desarrollo software sin que aquello se convierta en un caos.

Annorak ya usa o quiere usar agentes en entornos como Cursor. Esos agentes pueden leer código, proponer planes, generar cambios, ejecutar tareas y ayudar a los desarrolladores. El problema aparece cuando esto deja de ser una persona usando un asistente y pasa a ser una empresa con varios proyectos, varios desarrolladores, varios agentes, varios modelos y costes por tokens.

La idea central de la propuesta es esta:

No construyo mejores agentes. Construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste.

Dicho de forma más simple:

Annorak no necesita otro Cursor. Necesita una capa de gobierno sobre Cursor, GitHub y otros posibles runtimes de agentes.

---

## 1. Qué pide realmente la prueba

La prueba pide resolver tres problemas.

El primer problema es el arranque automatizado de proyectos. Annorak trabaja con proyectos distintos: Power Pages, SharePoint Framework, aplicaciones self-hosted y otros stacks. Crear cada proyecto manualmente o copiar uno anterior no escala bien. Se arrastran errores, decisiones antiguas, configuraciones inconsistentes y conocimiento tribal.

El segundo problema es la colaboración con agentes sobre el mismo repositorio. No hablamos de un único desarrollador con un único agente. Hablamos de varios desarrolladores y agentes trabajando en paralelo sobre proyectos grandes. Ahí aparecen problemas de contexto, solapes, ramas, conflictos, drift, revisiones, aprobación humana y trazabilidad.

El tercer problema es el coste. Si los agentes consumen tokens y pueden usar modelos/proveedores distintos, Annorak necesita saber cuánto cuesta cada proyecto, tarea, persona, agente o modelo. Pero además hay una dificultad: no siempre el runtime o proveedor dará granularidad exacta por tarea. Por eso la propuesta no puede vender coste exacto desde el día uno. Tiene que vender un sistema honesto de atribución con niveles de confianza.

Por tanto, todo el proyecto se puede resumir así:

template → project → task → plan → agent run → diff/PR → tests → cost

---

## 2. Tesis de la propuesta

La tesis no es “vamos a automatizar todo”.

La tesis es:

No vendo autonomía total. Vendo control operativo sobre la autonomía.

Eso significa que aceptamos que los agentes pueden fallar, tocar archivos que no debían, consumir más tokens de lo previsto, trabajar con contexto incompleto o generar cambios que luego haya que revisar.

La propuesta no niega esos riesgos. Los convierte en parte del diseño.

Cada acción importante de un agente debería tener:

- una tarea asociada,
- un plan,
- un contexto usado,
- una rama o entorno de ejecución,
- un responsable humano,
- un registro de ejecución,
- un PR,
- validaciones,
- coste atribuido,
- nivel de confianza,
- y capacidad de rollback o revisión.

Esto cambia la conversación.

No estamos diciendo: “los agentes programan solos”.

Estamos diciendo: “si los agentes programan, la empresa necesita saber qué hicieron, por qué, dónde, con qué coste y cómo revisarlo”.

---

## 3. Concepto clave: runtime, modelo y proveedor

Una confusión importante es mezclar runtime, modelo y proveedor.

El runtime es el entorno donde trabaja el agente. Puede ser Cursor, Codex, Claude Code, VS Code Copilot, un agente cloud o un runner propio.

El modelo es el cerebro que genera o razona. Puede ser GPT, Claude, Gemini, Grok u otro.

El proveedor es quien ofrece ese modelo o servicio: OpenAI, Anthropic, Google, xAI, Azure, etc.

Esto importa porque Annorak podría usar Cursor hoy con Anthropic y mañana otro runtime con otro proveedor. Si nuestra arquitectura depende demasiado de Cursor, se vuelve frágil.

Por eso la propuesta dice:

Cursor es runtime, no fuente de verdad.

Cursor ejecuta agentes, pero los artefactos críticos deben vivir fuera de Cursor: en GitHub, DB y Object Store.

---

## 4. Problema 1: arranque automatizado de proyectos

La solución propuesta es un Template Registry con Templates-as-Code.

Una plantilla no debe ser solo una carpeta con código base. En un contexto de agentes, una plantilla debe preparar también el conocimiento operativo que el agente necesita para trabajar bien.

Una plantilla madura tendría:

- template.yaml,
- scaffold,
- rules,
- skills,
- docs,
- github-config,
- project-context inicial,
- repo-map inicial o generable.

El template.yaml es el manifiesto de la plantilla. Define nombre, versión, owner, estado, parámetros y tipo de proyecto.

El scaffold es la estructura base del proyecto: carpetas, archivos, configuración inicial y boilerplate.

Las rules son reglas que los agentes deben seguir. Por ejemplo: no tocar auth sin aprobación, no cambiar infra sin plan aprobado, no añadir dependencias sin justificar, ejecutar tests antes del PR.

Los skills son procedimientos reutilizables para tareas repetidas. No son magia. Son guías operativas. Por ejemplo: cómo añadir un endpoint, cómo modificar un webpart de SPFx, cómo actualizar documentación o cómo añadir tests.

Los docs ayudan a humanos y agentes. Incluyen arquitectura, cómo levantar el proyecto, convenciones y decisiones iniciales.

github-config incluye PR templates, issue templates, branch protection, CODEOWNERS, labels y workflows base.

project-context es un resumen inicial para que el agente entienda el tipo de proyecto, objetivos, zonas críticas y reglas de trabajo.

repo-map es un mapa estructural del repositorio: módulos, rutas, criticidad, owners y tests relacionados.

La frase para defender esto es:

En un proyecto clásico, una plantilla puede ser solo scaffold. En un proyecto trabajado por agentes, la plantilla debe incluir también contexto, reglas y configuración operativa.

---

## 5. Por qué las plantillas no son un añadido gratuito

No hemos metido templates “porque sí”. Es uno de los tres problemas principales de la prueba.

La decisión importante es ampliar el concepto de plantilla.

Si solo copias carpetas, arrancas rápido pero no gobiernas nada. Si añades rules, skills, project-context y repo-map, el proyecto nace preparado para que humanos y agentes trabajen con menos improvisación.

Esto reduce tokens, reduce redescubrimiento de contexto, reduce inconsistencias y mejora onboarding.

También hay un riesgo: las plantillas pueden quedar obsoletas.

Por eso deben tener owner, versión, estado y métricas.

Estados posibles:

- experimental,
- validated,
- deprecated.

Y métricas:

- coste medio por tarea,
- drift recurrente,
- PRs rechazadas,
- errores repetidos,
- tiempo de onboarding,
- conflictos por módulo.

Una plantilla no es una carpeta muerta. Es un activo operativo vivo.

---

## 6. Problema 2: colaboración multiagente

El segundo problema es el más importante y el más delicado.

Si varios agentes trabajan sobre el mismo repo, no basta con decir “usamos ramas y PRs”. Git detecta conflictos textuales, pero no siempre detecta conflictos semánticos.

Dos agentes pueden tocar archivos distintos y aun así romper una funcionalidad común.

Por eso proponemos un flujo plan-first.

El flujo sería:

issue/tarea → context discovery → plan generado → aprobación según riesgo → branch/worktree/runtime → agent run → run record → PR → CI/tests → Integration Risk Score → review → merge → coste

La clave es que el agente no empieza tocando código relevante directamente. Primero genera un plan.

Ese plan debe declarar:

- objetivo,
- contexto usado,
- archivos o módulos previstos,
- riesgos,
- tests esperados,
- supuestos,
- información faltante,
- nivel de confianza.

Luego se aprueba según el riesgo.

No se controla igual documentación que autenticación, datos, seguridad o infraestructura.

---

## 7. Niveles de autonomía

No todos los agentes ni todas las tareas deben tener el mismo nivel de libertad.

La propuesta usa niveles de autonomía.

Nivel 0: solo lectura. El agente analiza, resume o explica.

Nivel 1: propone un plan, pero no toca código.

Nivel 2: modifica código en una rama aislada.

Nivel 3: ejecuta tests/checks y abre PR.

Nivel 4: zonas críticas requieren humano.

Zonas críticas:

- auth,
- seguridad,
- datos sensibles,
- permisos,
- infraestructura,
- costes,
- integraciones críticas,
- cambios cross-cutting.

Esto evita tanto la parálisis como el descontrol.

La frase clave:

No aplico el mismo proceso a un README que a autenticación o infraestructura.

---

## 8. Context Discovery

Antes de planificar, el agente necesita contexto. Pero no debe leer todo el repo ni depender solo de RAG.

Para código, priorizamos recuperación determinista y análisis estructural.

Esto significa usar:

- rutas,
- símbolos,
- grep/ripgrep,
- imports,
- dependencias,
- tests relacionados,
- CODEOWNERS,
- PRs recientes,
- ADRs,
- decisions,
- repo-map.

Para documentación histórica o conocimiento textual, RAG puede ayudar.

La frase que hay que recordar es:

Para código priorizo recuperación determinista y análisis estructural; para conocimiento textual uso RAG como apoyo.

Por qué:

El código tiene estructura. Una búsqueda por símbolos, imports o tests suele ser más fiable que recuperar fragmentos semánticamente parecidos mediante embeddings.

---

## 9. Project Agent Workspace

Cada repo tiene un .agent-workspace, pero aquí tuvimos que corregir una idea importante.

La versión madura NO convierte .agent-workspace en un almacén de logs.

La regla dura es:

.agent-workspace es pointers-only.

Eso significa que GitHub guarda:

- plans,
- decisions,
- risk-policies,
- project-context,
- repo-map,
- pointers.

Y NO guarda:

- run records crudos,
- sesiones completas,
- snapshots pesados,
- telemetría,
- coste bruto,
- logs largos.

El detalle operativo vive en DB/Object Store.

La frase de defensa:

GitHub guarda artefactos versionables; la DB/Object Store guarda operación viva.

Esto evita que GitHub se convierta en un data lake de telemetría de agentes.

---

## 10. Run record: qué es y dónde vive

Un run record es el registro de una ejecución concreta de agente.

No es lo mismo que un plan.

El plan dice lo que el agente pretende hacer.

El run record dice qué ocurrió en una ejecución.

Debe incluir:

- run_id,
- task_id,
- user_id,
- agent_profile_id,
- runtime_id,
- model_id,
- provider_id,
- repo,
- base_sha,
- started_at,
- status,
- mode,
- plan_ref.

En GitHub solo guardamos summary o punteros verificables.

El raw run record vive en DB/Object Store.

Si falta metadata mínima, el run queda quarantined.

Eso significa que no entra en métricas definitivas y puede bloquear merge si afecta zonas críticas.

La frase:

Sin run_id, task_id, base_sha y responsable no hay auditabilidad suficiente.

---

## 11. Estado reconstruible vs memoria interna del agente

No prometemos exportar o importar la memoria interna de Cursor, Codex o Claude Code.

Eso sería una promesa peligrosa.

Lo que prometemos es estado reconstruible.

Estado reconstruible significa que otro desarrollador puede entender:

- qué tarea era,
- qué plan se aprobó,
- qué contexto se usó,
- desde qué commit partió,
- qué se tocó,
- qué tests pasaron,
- qué errores aparecieron,
- qué riesgos quedaron,
- cuánto costó,
- qué PR lo contiene.

Esto no reproduce la mente del agente. Reproduce operacionalmente su trabajo.

La frase:

No porto la mente del agente; hago su trabajo reconstruible, auditable y atribuible.

---

## 12. GitHub vs DB/Object Store

Esta separación es clave.

GitHub guarda lo versionable y revisable:

- código,
- planes aprobados,
- decisions resumidas,
- rules,
- skills,
- project-context,
- repo-map,
- pointers,
- PRs,
- diffs,
- checks.

DB guarda operación viva:

- runs,
- coste,
- usage,
- drift raw,
- locks,
- solapes,
- budgets,
- cola de integración,
- estado operativo,
- audit trail operativo.

Object Store guarda cosas pesadas:

- snapshots,
- artefactos grandes,
- cold storage.

La frase:

Git dice qué cambió. El audit trail explica por qué, con qué contexto, quién lo aprobó y cuánto costó.

---

## 13. Modelo de consistencia GitHub ↔ DB

Como GitHub y DB guardan cosas distintas, hay que sincronizarlos.

No se puede confiar solo en webhooks.

Los webhooks pueden fallar, duplicarse o llegar fuera de orden.

Por eso usamos:

- inbox pattern,
- idempotencia,
- event log,
- reconciliación periódica,
- polling de respaldo,
- replay.

El inbox pattern significa que primero guardas el evento recibido y luego lo procesas. Así no pierdes eventos si algo falla durante el procesamiento.

La idempotencia significa que si llega el mismo evento dos veces, procesarlo dos veces no rompe nada.

La reconciliación periódica significa comparar cada cierto tiempo GitHub y DB para detectar diferencias.

La frase:

El webhook acelera; la reconciliación garantiza.

---

## 14. Adapters

Un adapter traduce una intención interna del orquestador a una herramienta concreta.

Ejemplo:

El orquestador dice: crea una rama para esta tarea.

GitHubAdapter lo traduce a una llamada de GitHub API.

El orquestador dice: lanza un agente para este plan.

CursorAdapter o CodexAdapter lo traduce a lo que el runtime permita.

Pero un adapter no inventa capacidades.

Si Cursor no da headless, no podemos fingir que lo da.

Si no hay usage granular, no podemos vender coste medido por run.

Si no hay export de sesión, no podemos prometer memoria portable.

La frase:

Adapters encapsulan capacidades; no las inventan.

---

## 15. Modos operativos: orchestrated vs observed

Como no todos los runtimes ofrecen las mismas capacidades, definimos dos modos.

Orchestrated Mode:

El runtime permite ejecución programática, run IDs, logs y/o usage suficiente. El orquestador puede lanzar, registrar y medir con más precisión.

Observed Mode:

El runtime no permite orquestación completa. El humano dispara el trabajo y la plataforma observa GitHub, PRs, checks, run record mínimo y coste estimado/imputado.

Esto es muy importante porque evita vender humo.

Si el runtime no permite controlar todo, no decimos que lo controlamos. Decimos que degradamos el modelo operativo.

La frase:

Si no puedo orquestar, observo y mantengo trazabilidad mínima.

---

## 16. Branch, worktree y execution location

Una branch es una línea de cambios en Git.

Un worktree es una carpeta física separada del mismo repo, normalmente con otra branch checked out.

Execution location es dónde se ejecutan realmente los cambios:

- local workspace,
- local worktree,
- remote SSH,
- cloud agent,
- GitHub-hosted.

No basta con saber la branch. También queremos saber dónde y cómo trabajó el agente.

Por eso cada run debería registrar:

- runtime_type,
- execution_location,
- workspace_id,
- branch,
- base_sha,
- user_id,
- provider_id,
- model_id.

La frase:

Branch es la línea de cambios; worktree/location es dónde se modifican realmente los archivos.

---

## 17. Drift

Drift es la diferencia entre lo que el agente planeó y lo que realmente ocurre o el estado real del repo.

Puede haber drift porque main cambió desde base_sha.

Puede haber drift porque el agente tocó archivos no previstos.

Puede haber drift porque un formatter cambió archivos generados.

No todo drift es igual.

Por eso drift no es binario.

Tolerado sin alerta:

- formatters,
- generated files,
- lockfiles permitidos,
- cambios semánticamente vacíos.

Aceptable con log:

- archivos dentro del módulo planificado aunque no estuvieran listados uno a uno.

Requiere replan:

- módulo no declarado,
- cambio de interfaz pública,
- nuevas dependencias,
- cambio cross-cutting.

Bloquea PR:

- auth, infra, migrations, permisos o datos sensibles sin autorización,
- borrado fuera de plan,
- drift alto contra base_sha.

La frase:

Drift no es binario; se gobierna por riesgo.

---

## 18. Integration Assistant

El Integration Assistant no es un agente mágico que resuelve conflictos.

Es un analizador de riesgo de integración.

Analiza:

- PRs solapadas,
- diffs,
- run records,
- tests,
- CODEOWNERS,
- paths críticos,
- dependencias,
- drift,
- blast radius.

Luego propone:

- orden de merge,
- rebase,
- replan,
- revisión humana,
- bloqueo en casos críticos.

No decide solo en zonas sensibles.

La frase:

El Integration Assistant reduce el espacio de revisión; no sustituye al criterio humano.

---

## 19. Integration Risk Score

Para que el Integration Assistant no suene a humo, usamos un score cuantificable.

Factores:

- blast radius,
- critical paths touched,
- drift score,
- dependencies affected,
- test coverage delta,
- agent confidence.

Umbrales:

- menor de 0.3: candidato a flujo rápido,
- entre 0.3 y 0.7: review humano,
- mayor de 0.7: bloqueo + replan.

No es perfecto, pero es auditable.

La frase:

El Integration Assistant no decide por intuición; calcula riesgo y escala.

---

## 20. Cola de integración

Si muchos agentes abren PRs, puede aparecer congestión.

Una cola FIFO no basta.

La prioridad debería considerar:

- risk_score,
- SLO restante,
- tier de cliente,
- criticidad del módulo,
- dependencias,
- aging.

Aging evita starvation: una tarea no puede quedarse eternamente abajo.

Si entran más tareas de las que se pueden integrar, hay que aplicar backpressure.

La frase:

Gobernar concurrencia no es bloquear; es priorizar con reglas explícitas.

---

## 21. Problema 3: coste por tokens

El coste se resuelve con Token Ledger.

Cada ejecución registra:

- project_id,
- task_id,
- user_id,
- agent_id,
- agent_profile_id,
- runtime_id,
- provider_id,
- model_id,
- input_tokens,
- output_tokens,
- cached_tokens,
- estimated_cost,
- timestamp,
- confidence_level.

Pero no prometemos coste exacto desde el día uno.

Tipos de coste:

macro: factura real del proveedor por periodo.

estimated: estimación basada en tokens/precios previstos.

imputed: reparto aproximado de coste macro cuando no hay granularidad.

measured: usage real por run si el runtime/proveedor lo permite.

La frase:

No presento coste imputado como coste medido.

---

## 22. Budget Guard

El coste no solo se mide al final.

El coste debe condicionar ejecución.

Budget Guard permite:

- budget por proyecto,
- budget por tarea,
- alerta al 70%,
- aprobación extra al 90%,
- bloqueo o escalado al 100%,
- política de modelos por riesgo,
- límite de reintentos,
- límite de contexto.

Ejemplo:

Modelo barato para tareas simples.

Modelo premium solo si la tarea lo justifica.

La frase:

El coste no solo se mide; condiciona ejecución.

---

## 23. Cierre contable mensual

El Token Ledger debe cuadrar contra la factura real.

Por eso existe Monthly Cost Closing.

Proceso:

- tomar factura real del proveedor,
- sumar coste measured/imputed/estimated por periodo,
- calcular delta,
- reconciliar,
- guardar histórico por proveedor, modelo, periodo y proyecto.

Esto evita que el dashboard financiero sea solo una estimación bonita.

La frase:

El coste macro se cierra contra factura; el coste por tarea se etiqueta por nivel de confianza.

---

## 24. Audit trail

El audit trail completo sería:

issue → plan → aprobación → agent run → run summary/pointer → raw run record → diff → tests → cost → PR → merge

Esto permite responder:

- qué se hizo,
- quién lo aprobó,
- con qué contexto,
- sobre qué commit,
- qué cambió,
- qué tests pasaron,
- cuánto costó,
- qué riesgos quedaron,
- cómo revertirlo.

Este punto es especialmente importante en proyectos de cliente.

La frase:

No basta con generar código; hay que poder explicar y defender el cambio.

---

## 25. Rollback y recovery

La propuesta no dice que evitaremos todos los errores.

Dice que los errores deben ser recuperables y auditables.

Mecanismos:

- revert PR,
- rollback plan en cambios críticos,
- incident record,
- forced human approval,
- replan por drift alto,
- quarantine si falta metadata,
- manual diff review,
- fallback si falla un adapter.

La frase:

No evito todos los fallos; hago que sean recuperables y auditables.

---

## 26. Governance adaptable

Uno de los riesgos es crear demasiada burocracia.

Por eso la governance debe ser adaptable.

Light:

- documentación,
- cambios menores,
- fixes simples.

Standard:

- lógica de negocio,
- features medianas,
- tests obligatorios,
- run record completo.

Strict:

- auth,
- seguridad,
- datos,
- permisos,
- infraestructura,
- integraciones críticas.

La frase:

Más control donde hay más riesgo; menos fricción donde el cambio es simple.

---

## 27. Qué es núcleo y qué es mejora futura

Núcleo mínimo:

- Template Registry,
- plan-first workflow,
- GitHub PR flow,
- run record mínimo,
- GitHub vs DB/Object Store,
- Token Ledger con confidence_level,
- Budget Guard básico.

Endurecimiento operativo:

- pointers-only,
- inbox pattern,
- reconciliación,
- quarantined,
- drift score,
- integration queue,
- cost closing.

Mejoras futuras:

- Integration Assistant avanzado,
- análisis semántico fuerte,
- ML sobre drift,
- heatmaps,
- feedback loop automatizado,
- gateway BYOK universal si es viable.

Esto es importante para no vender todo como fase uno.

La frase:

El núcleo prueba la tesis; lo avanzado madura por fases.

---

## 28. Limitaciones y cómo las acotamos

No controlamos todo el runtime.

Acotación: modos orquestado y observado.

No tenemos coste exacto por tarea desde el día uno.

Acotación: measured, imputed, estimated y cierre contable.

No exportamos memoria interna del agente.

Acotación: estado reconstruible.

GitHub no debe guardar telemetría cruda.

Acotación: pointers-only.

Los webhooks no son fiables por sí solos.

Acotación: inbox pattern, idempotencia y reconciliación.

Drift puede generar ruido.

Acotación: tolerancias, allowlists y score.

Integration Assistant no debe decidir solo.

Acotación: score + revisión humana.

Adapters no garantizan portabilidad total.

Acotación: encapsulan capacidades disponibles y degradan si faltan.

---

## 29. Preguntas peligrosas y respuestas cortas

¿Qué pasa si Cursor no permite exportar sesiones?

No dependo de eso. Persisto estado reconstruible: plan, contexto usado, decisiones, archivos tocados, tests, riesgos, PR y run record operativo en DB.

¿Qué pasa si Cursor no da tokens por tarea?

Uso confidence_level. Si no hay granularidad, el coste es estimated o imputed. Si hay usage real, es measured. Nunca presento imputado como medido.

¿GitHub no se llena de basura?

No, porque .agent-workspace es pointers-only. GitHub guarda artefactos versionables y punteros. DB/Object Store guarda telemetría cruda.

¿Un adapter permite cambiar Cursor por cualquier cosa?

No. Un adapter encapsula capacidades, pero no las inventa. Si faltan capacidades, se degrada a modo observado.

¿El Integration Assistant resuelve conflictos?

No. Calcula riesgo, detecta solapes, recomienda orden/replan y escala a humano.

¿No es demasiada burocracia?

No si se aplica por riesgo. No se controla igual documentación que auth o infraestructura.

¿Cómo se evita que una plantilla quede obsoleta?

Con owner, versionado, estados de madurez, CI, métricas y feedback loop.

¿Qué componente es imprescindible?

Template Registry, plan-first workflow, GitHub PR flow, run record mínimo y Token Ledger con confidence_level.

---

## 30. Cierre para leer en voz alta

Mi propuesta parte de una premisa: los agentes de IA no eliminan la necesidad de ingeniería, gobierno y trazabilidad. La aumentan.

Si una empresa usa agentes en proyectos grandes, con varios desarrolladores y distintos modelos, el problema deja de ser “cómo genero código más rápido” y pasa a ser “cómo controlo el trabajo que se genera”.

Por eso no propongo crear otro IDE ni sustituir Cursor. Propongo una capa de Agent Governance sobre GitHub y runtimes de agentes.

Esta capa permite arrancar proyectos con plantillas que no solo reutilizan código, sino también reglas, contexto y conocimiento operativo. Permite que los agentes trabajen con planes, contexto explícito, límites de alcance, revisión humana y PRs. Permite distinguir entre GitHub como fuente de artefactos versionables y DB/Object Store como lugar para operación viva. Permite medir coste con distintos niveles de confianza y cerrarlo contra factura real. Y permite aceptar que no todos los runtimes dan las mismas capacidades, por lo que el sistema puede trabajar en modo orquestado o modo observado.

La propuesta no vende autonomía total. Vende control operativo sobre la autonomía.

No digo que los agentes no fallen. Digo que si fallan, podremos saber qué hicieron, con qué contexto, quién lo aprobó, cuánto costó, qué riesgo generó y cómo revertirlo.

Esa es la diferencia entre usar agentes como herramienta individual y convertirlos en una capacidad empresarial gobernable.
