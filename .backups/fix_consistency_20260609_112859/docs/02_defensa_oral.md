# 02 — Guion de defensa oral

## 1. Apertura

Mi interpretación de la prueba es que Annorak no está pidiendo crear un chatbot ni sustituir Cursor.

Annorak ya trabaja con agentes en Cursor. El problema real es cómo escalar ese uso dentro de una empresa con muchos proyectos, muchas personas, varios agentes trabajando en paralelo y costes asociados al consumo de tokens.

Por eso mi propuesta es una capa de gobierno empresarial sobre Cursor y GitHub.

Cursor sería el runtime inicial donde los agentes ejecutan.

GitHub sería la fuente principal del código y del conocimiento versionable.

El orquestador coordinaría plantillas, planes, permisos, solapes, integración, presupuestos y costes.

La frase central de la propuesta es:

No construyo mejores agentes; construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste.

## 2. Por qué no basta con usar Cursor manualmente

Si cada desarrollador usa Cursor por separado, puede ser muy productivo individualmente.

Pero a nivel empresa aparecen problemas:

- el contexto vive en chats privados
- los planes no son compartidos
- otro desarrollador no puede retomar fácilmente una tarea
- varias personas o agentes pueden tocar el mismo módulo
- los costes se acumulan sin atribución clara
- las reglas de proyecto se aplican de forma inconsistente
- el conocimiento operativo queda en personas, no en sistema

Por eso la propuesta no intenta mejorar el modelo de IA.

Intenta gobernar el proceso de desarrollo asistido por IA.

## 3. Los tres problemas como un único sistema

El enunciado habla de tres problemas:

1. arranque automatizado de proyectos,
2. colaboración con agentes sobre el mismo repo,
3. coste por tokens por proyecto.

Yo los interpreto como partes de una misma cadena:

template -> project -> task -> plan -> agent run -> diff/PR -> tests -> cost

La plantilla crea el proyecto.

El proyecto contiene tareas.

Las tareas tienen planes.

Los agentes ejecutan esos planes.

Las ejecuciones generan cambios, PRs, validaciones y costes.

## 4. Primer bloque: Template Registry

Para el arranque automatizado propongo un Template Registry.

Cada plantilla representaría un tipo de proyecto repetible.

Por ejemplo:

- PowerApp sobre CRM
- proyecto SPFx
- app self-hosted
- integración API
- dashboard interno

Pero una plantilla no sería solo una carpeta base.

Una plantilla incluiría:

- scaffold del proyecto
- rules para agentes
- skills reutilizables
- documentación inicial
- configuración GitHub
- project-context inicial
- repo-map inicial o generable

La idea es que Annorak no reutilice solo código, sino conocimiento operativo.

El flujo sería:

seleccionar plantilla -> rellenar cliente/proyecto/stack -> generar estructura -> crear repo GitHub -> aplicar configuración -> cargar rules y skills -> crear issues iniciales -> proyecto listo.

Esto evita copiar proyectos anteriores manualmente y evita dejar que el agente tenga que inferir desde cero cómo funciona cada tipo de proyecto.

## 5. Segundo bloque: Project Agent Workspace

Para la colaboración multiagente propongo que cada proyecto tenga un Project Agent Workspace dentro del repo.

La estructura sería algo como:

.agent-workspace/
- project-context.md
- repo-map.json
- plans/
- decisions/
- risk-policies/
- pointers/

No asumo que Cursor permita exportar o importar la sesión completa de un agente.

Por eso no prometo portar la memoria interna del agente.

Lo que propongo es persistir estado reconstruible.

Ese estado incluiría:

- task_id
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

Otro desarrollador no necesita heredar “la mente” del agente.

Necesita reconstruir qué se hizo, por qué se hizo, con qué contexto, qué queda pendiente y qué riesgos existen.

## 6. Context Explainability

Para reforzar el handoff, cada plan debería incluir una explicación operativa.

No me refiero a guardar chain-of-thought privada o razonamiento interno completo.

Me refiero a guardar justificación útil:

- por qué el agente seleccionó esos archivos
- qué contexto usó
- qué alternativas descartó
- qué supuestos hizo
- qué información faltaba
- qué nivel de confianza tenía
- qué riesgos detectó

Esto permite auditoría y revisión sin depender de la conversación privada del agente.

## 7. Plan-first workflow

El flujo de trabajo sería plan-first.

Es decir, el agente no ejecuta cambios relevantes directamente.

Primero genera un plan.

Ese plan se revisa y se aprueba según el nivel de riesgo.

Luego trabaja en una rama.

Después genera run record, abre PR, pasan checks y se revisa antes de mergear.

El flujo completo sería:

issue -> context discovery -> plan -> aprobación -> branch -> ejecución -> run record -> PR -> CI/tests -> review -> merge

Esto no elimina todos los riesgos, pero permite revisar antes de que el agente impacte código.

## 8. Niveles de autonomía

No todos los agentes ni todas las tareas deben tener el mismo nivel de autonomía.

Planteo niveles:

Nivel 0:
solo lectura y análisis.

Nivel 1:
propone plan.

Nivel 2:
modifica en branch aislada.

Nivel 3:
ejecuta tests/checks y abre PR.

Nivel 4:
zonas críticas requieren humano.

Zonas críticas serían:

- auth
- seguridad
- datos sensibles
- permisos
- infraestructura
- integraciones críticas
- costes
- cambios cross-cutting

Esto evita tratar igual un cambio de documentación que un cambio de autenticación.

## 9. Governance adaptable

Una preocupación razonable es que esto genere demasiada burocracia.

Por eso la governance debe ser adaptable.

Ejemplos:

Documentación:
flujo ligero.

Bug pequeño:
plan breve, branch y PR.

Lógica de negocio:
plan aprobado, tests obligatorios y review.

Auth, seguridad o infraestructura:
aprobación fuerte y reviewer senior.

Cambios cross-module:
revisión de integración y drift checks.

La clave es adaptar el control al riesgo.

## 10. Context Discovery

Antes de planificar, el agente no debería leer todo el repo ni depender solo de RAG.

Para código priorizo recuperación determinista y análisis estructural:

- rutas
- símbolos
- grep/ripgrep
- imports
- dependencias
- tests relacionados
- CODEOWNERS
- PRs recientes
- ADRs y decisiones técnicas

Para conocimiento textual sí usaría RAG como apoyo:

- documentación
- decisiones históricas
- notas de arquitectura
- contexto de cliente

La frase que resume esto es:

Para código priorizo recuperación determinista y análisis estructural; para conocimiento textual uso RAG como apoyo.

## 11. Conflictos, solapes y drift

No diría que branches, PRs o locks eliminan conflictos.

Los canalizan.

Git detecta conflictos textuales, pero no siempre conflictos semánticos.

Por ejemplo, dos agentes pueden tocar archivos distintos y aun así romper una regla funcional común.

Por eso propongo tres capas.

Primera capa: prevenir.

Antes de ejecutar, el plan declara paths y módulos previstos, base_commit y posibles zonas afectadas. El sistema detecta solapes con tareas activas y puede aplicar locks lógicos con TTL.

Segunda capa: detectar.

Antes de PR o merge, se compara:

- main actual contra base_commit
- planned_files contra touched_files
- cambios previstos contra cambios reales
- imports y dependencias nuevas
- tests afectados
- linters y static analysis

Si el agente toca archivos no declarados, se marca como desviación de scope.

Tercera capa: resolver.

Aquí entra el Integration Assistant o Merge Risk Analyzer.

No lo vendo como agente que resuelve mágicamente conflictos semánticos.

Su función es reducir el espacio de revisión:

- detectar PRs solapadas
- revisar run records
- comparar diffs
- revisar tests
- proponer orden de merge
- recomendar rebase o replan
- escalar a humano si el riesgo es alto

En zonas críticas decide una persona.

## 12. Coste por tokens

Para el coste propongo un Token Ledger proveedor-agnóstico.

Cada ejecución debería registrar:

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

No asumo que Cursor dé granularidad exacta por tarea.

Por eso defino tipos de medición:

- estimated
- billing_correlated
- runtime_measured
- gateway_measured

Si no hay usage granular, empiezo con estimación y metadata obligatoria.

Si Cursor o un proveedor expone analytics/billing, se ingiere.

Si Annorak necesita control financiero fuerte y técnicamente es viable, se podría estudiar gateway/proxy BYOK.

La clave es no prometer precisión perfecta desde el día uno.

## 13. Budget Guard

El coste no solo se mide.

También debe condicionar ejecución.

Por ejemplo:

- budget por proyecto
- budget por tarea
- alerta al 70%
- aprobación extra al 90%
- bloqueo o escalado al 100%
- límite de reintentos
- límite de contexto
- política de modelos por riesgo

Esto convierte el coste en control financiero, no solo en contabilidad posterior.

Además, el coste puede servir como métrica de calidad.

Si una plantilla consume muchos tokens para tareas simples, quizá le falta contexto, rules, skills o un repo-map mejor.

## 14. Fallback y modos degradados

La plataforma no puede depender de que todas las integraciones funcionen siempre.

Por eso propongo modos degradados.

Si falla Cursor:
se permite trabajo manual con run record mínimo.

Si no hay usage granular:
se registra coste estimated con confidence bajo.

Si falla Integration Assistant:
se usa checklist manual de solape y drift.

Si falla GitHub API:
se puede seguir el proceso manualmente con plantillas.

El objetivo es que se pierda automatización, pero no el proceso ni la trazabilidad mínima.

## 15. Audit Trail

Cada cambio relevante debe poder reconstruirse:

issue -> plan -> aprobación -> ejecución -> run record -> diff -> tests -> coste -> PR -> merge

Esto permite responder:

- qué se hizo
- quién lo aprobó
- con qué contexto
- sobre qué commit
- qué cambió
- qué tests pasaron
- cuánto costó
- qué riesgos quedaron
- cómo revertirlo

Ese audit trail es especialmente importante en proyectos de cliente o entornos regulados.

## 16. Fases

No planteo que el entregable sea un MVP.

Lo planteo como roadmap.

Fase 0:
validar capacidades reales de Cursor, GitHub API, usage, BYOK/gateway y límites de exportación de sesiones.

Fase 1:
diseñar modelo operativo, estructura .agent-workspace, plantillas, niveles de autonomía, formato de plan y run record.

Fase 2:
piloto controlado con una plantilla representativa, un proyecto piloto, planes versionados, run records, coste estimado y flujo issue -> plan -> branch -> PR.

Fase 3:
plataforma interna con portal, dashboards, token ledger real, context builders avanzados, integration assistant, budget guard y feedback loop.

## 17. Vulnerabilidades asumidas

La propuesta no oculta sus límites.

Asumo que:

- Cursor puede no exponer APIs suficientes
- no se puede garantizar portabilidad de memoria interna
- el coste por tarea puede empezar como estimación
- los conflictos semánticos no se resuelven automáticamente
- los adapters pueden fallar
- los locks pueden generar deadlocks si no tienen TTL
- la governance puede generar overhead
- el repo-map puede quedar desactualizado
- Integration Assistant reduce trabajo, pero no sustituye criterio humano

## 18. Cierre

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

La frase final sería:

No vendo autonomía total. Vendo control operativo sobre la autonomía: planes, contexto explícito, límites de alcance, validación, rollback, trazabilidad y coste con nivel de confianza.

## 19. Ajuste importante: GitHub no es un data lake de agentes

Un matiz importante de mi propuesta es que `.agent-workspace` no debe almacenar telemetría cruda, sesiones completas ni snapshots pesados.

GitHub debe guardar lo versionable:

- planes
- decisiones
- rules
- skills
- project-context
- repo-map
- punteros verificables

El detalle operativo debe vivir en DB u object storage:

- run records crudos
- sesiones resumidas
- coste/tokens
- snapshots
- drift/conflicts
- integration logs

Esto evita contaminar el repo y mantiene GitHub como fuente de verdad técnica, no como almacén de logs.

La frase de defensa sería:

GitHub guarda artefactos revisables; la DB guarda operación viva. Si mezclo ambos, pierdo claridad, performance y auditabilidad.

## 20. Modo orquestado vs modo observado

Un adapter no compra capacidades que el runtime no ofrece.

Si el runtime permite headless, run IDs, logs y usage suficiente, la plataforma puede operar en modo orquestado.

Si el runtime no lo permite, la plataforma degrada a modo observado: el humano dispara el trabajo y nosotros observamos GitHub, PRs, checks, run record mínimo y coste estimado o imputado.

La frase de defensa es:

Adapters encapsulan capacidades; no las inventan.
