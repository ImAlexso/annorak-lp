# 03 — Preguntas y respuestas de defensa

## 1. ¿Qué diferencia esto de usar GitHub + Cursor manualmente?

GitHub + Cursor manualmente puede funcionar para una persona o un equipo pequeño, pero no garantiza gobierno empresarial.

Mi propuesta añade:

- contexto compartido
- planes versionados
- run records
- detección de drift
- control de solapes
- budgets
- audit trail
- coste atribuible por tarea/proyecto
- modos degradados
- governance por riesgo

No sustituyo GitHub ni Cursor. Los convierto en parte de un proceso gobernado.

## 2. ¿Qué pasa si Cursor no permite exportar sesiones?

No dependo de exportar sesiones.

Persisto estado reconstruible:

- plan aprobado
- base_commit
- contexto usado
- decisiones explícitas
- archivos tocados
- tests ejecutados
- errores encontrados
- riesgos pendientes
- siguiente paso

No porto la memoria interna del agente. Hago su trabajo reconstruible.

## 3. ¿Eso sustituye el reasoning interno del agente?

No.

Y no lo prometo.

Lo que capturo es evidencia operacional:

- inputs relevantes
- contexto seleccionado
- plan
- decisiones explícitas
- diff
- tests
- resultado
- coste
- riesgos

Para handoff y auditoría de proceso, eso es más estable que depender de memoria privada del agente.

## 4. ¿Qué pasa si Cursor no da tokens por tarea?

El Token Ledger usa niveles de confianza.

Tipos de medición:

- estimated
- imputed
- billing_correlated
- runtime_measured
- gateway_measured

Si no hay granularidad fina, se empieza con estimación y metadata obligatoria.

Si hay analytics o billing, se ingieren.

Si hace falta control financiero fuerte y técnicamente es viable, se estudia gateway BYOK.

No prometo precisión donde la fuente no existe.

## 5. ¿Cómo funciona el gateway BYOK?

Solo sería una fase avanzada.

La idea sería:

Cursor o el runtime usa una clave o endpoint configurado por Annorak.

La llamada pasa por un gateway interno.

El gateway registra:

- proyecto
- tarea
- usuario
- agente
- modelo
- tokens
- coste
- presupuesto

Después reenvía la llamada al proveedor real.

Pero no asumo que sea viable para todas las funciones de Cursor sin validación.

## 6. ¿El Integration Agent resuelve conflictos?

No.

No lo vendería como resolución automática de conflictos semánticos.

Lo presentaría como Integration Assistant o Merge Risk Analyzer.

Su función es:

- detectar PRs solapadas
- revisar run records
- comparar diffs
- revisar tests
- proponer orden de merge
- marcar riesgos
- recomendar rebase o replan
- escalar a humano en zonas críticas

En conflictos complejos decide una persona.

## 7. ¿Las ramas y PRs solucionan conflictos?

No.

Las ramas y PRs canalizan el conflicto, pero no lo eliminan.

Git detecta conflictos textuales, pero puede no detectar conflictos semánticos.

Por eso añado:

- base_commit obligatorio
- planned_files vs touched_files
- drift checks
- static analysis
- tests afectados
- revisión de imports/dependencias
- Integration Assistant
- revisión humana en zonas críticas

## 8. ¿Qué es drift?

Drift es la diferencia entre el contexto sobre el que el agente planificó y el estado real actual del repo.

Ejemplo:

El agente planifica desde el commit A.

Mientras trabaja, main cambia.

Si esos cambios afectan a los mismos módulos, el plan puede quedar desactualizado.

Por eso se compara base_commit contra main antes de PR o merge.

## 9. ¿Qué es drift invisible?

Es cuando no hay un conflicto textual evidente, pero el cambio introduce efectos no previstos.

Ejemplos:

- refactor no declarado
- cambio de dependencia
- cambio de import compartido
- modificación de contrato interno
- code smell nuevo
- cambio funcional no mencionado en el plan

Se detecta con planned_files vs touched_files, static analysis, tests afectados, revisión de dependencias y revisión humana.

## 10. ¿No es demasiada burocracia?

No si se aplica por riesgo.

La governance debe ser adaptable.

Ejemplos:

- documentación: flujo ligero
- bug pequeño: plan breve + PR
- lógica de negocio: plan aprobado + tests
- auth/seguridad/infra: aprobación fuerte + reviewer senior
- cambios cross-module: revisión de integración

No se controla igual un README que autenticación o infraestructura.

## 11. ¿Por qué GitHub y base de datos?

Porque tienen responsabilidades distintas.

GitHub guarda conocimiento versionable:

- código
- planes
- decisions
- rules
- skills
- PRs
- diffs
- checks

La base de datos guarda estado operativo:

- ejecuciones
- costes
- métricas
- solapes
- budgets
- locks
- dashboards

GitHub es mejor para historial y revisión.

La DB es mejor para consultas, métricas y estados vivos.

## 12. ¿Qué pasa si falla un adapter?

El sistema entra en modo degradado.

Si falla Cursor:

- trabajo manual
- run record mínimo
- PR normal

Si falla Usage Adapter:

- coste estimated
- confidence bajo

Si falla Integration Assistant:

- checklist manual de solape/drift

Si falla GitHub API:

- proceso manual siguiendo plantilla
- registro del incidente

La idea es perder automatización, no trazabilidad mínima.

## 13. ¿Qué componente es imprescindible?

El núcleo mínimo es:

- Template Registry
- plan-first workflow
- run record
- GitHub PR flow
- Token Ledger con confidence_level

Lo demás puede madurar por fases.

## 14. ¿Por qué no guardar todo en GitHub?

Porque no todo es conocimiento versionable.

GitHub es bueno para código, planes, decisiones, diffs y revisión.

Pero no es ideal para:

- métricas operativas
- locks activos
- presupuestos
- alertas
- dashboards
- agregados de coste
- estados vivos

Por eso se separa GitHub y base de datos.

## 15. ¿Por qué no guardar todo en base de datos?

Porque perderíamos las ventajas naturales de GitHub:

- historial
- ramas
- PRs
- diffs
- review
- checks
- auditoría técnica

Los artefactos que afectan al proyecto deben versionarse junto al repo.

## 16. ¿Cómo haces rollback?

Aprovechando GitHub y PRs.

Mecanismos:

- revert PR
- rollback plan para cambios críticos
- incident record si rompe CI/main
- forced human review
- replan obligatorio si drift alto
- bloqueo si toca zonas críticas fuera de plan

No prometo evitar todos los fallos. Prometo que sean recuperables y auditables.

## 17. ¿Quién mantiene plantillas y skills?

Cada plantilla debe tener:

- owner
- versión
- estado de madurez
- métricas de uso
- ciclo de revisión

Estados posibles:

- experimental
- validated
- deprecated

Las métricas de coste, drift, errores y PRs rechazadas ayudan a decidir cuándo mejorar una plantilla o skill.

## 18. ¿Cómo sabes que una plantilla es buena?

Por métricas.

Ejemplos:

- bajo coste medio por tarea
- pocos drift warnings
- pocos archivos fuera de plan
- menor tiempo de onboarding
- menos PRs rechazadas
- menos conflictos por módulo
- menor intervención humana en tareas estándar

## 19. ¿Cómo se evita que repo-map quede obsoleto?

No se evita solo con disciplina manual.

Debe haber validación automática:

- generación en CI
- check de repo-map
- advertencias si cambian módulos críticos
- notificación a owner
- required check si cambia estructura sensible

## 20. ¿Por qué context discovery y no solo RAG?

Porque el código tiene estructura.

Para código, suele ser más fiable:

- rutas
- símbolos
- imports
- dependencias
- tests
- CODEOWNERS
- PRs recientes

RAG lo usaría como apoyo para conocimiento textual:

- documentación
- decisiones históricas
- notas de arquitectura
- contexto de cliente

## 21. ¿Cómo escalas con muchos agentes?

No dejando que todos trabajen libremente.

Se escala con:

- tareas pequeñas
- branches cortas
- base_commit
- detección de solapes
- cola de integración
- governance por riesgo
- Integration Assistant
- métricas de congestión
- límites de presupuesto

## 22. ¿Qué pasa si hay colas largas de integración?

Se prioriza por riesgo, impacto y dependencia.

- PRs bajo riesgo entran rápido.
- PRs solapadas entran en cola.
- PRs críticas requieren revisión reforzada.
- PRs con drift alto requieren replan.
- PRs bloqueantes se priorizan.

## 23. ¿Cómo controlas el coste antes de que se dispare?

Con Budget Guard.

Ejemplos:

- budget por proyecto
- budget por tarea
- alerta al 70%
- aprobación extra al 90%
- bloqueo o escalado al 100%
- límite de reintentos
- límite de contexto
- política de modelo por riesgo

## 24. ¿Qué pasa si los proveedores cambian precios?

El Token Ledger usa una tabla de precios por provider/model con validez temporal.

Así se puede:

- atribuir coste por periodo
- comparar modelos
- actualizar tarifas
- recalcular estimaciones si procede
- mantener histórico

## 25. ¿Qué diferencia hay entre coste medido y estimado?

Coste medido:

- viene de runtime, analytics, billing o gateway
- tiene mayor confianza

Coste estimado:

- se infiere por usuario/modelo/periodo/logs disponibles
- sirve para control aproximado
- tiene confidence bajo

La propuesta no oculta esa diferencia.

## 26. ¿Qué es confidence_level?

Es el nivel de confianza del dato de coste.

Valores:

- estimated
- imputed
- billing_correlated
- runtime_measured
- gateway_measured

Así el dashboard no finge precisión donde no existe.

## 27. ¿Qué pasa si el agente toca archivos fuera de plan?

Se marca como scope deviation.

Según riesgo:

- warning
- revalidación del plan
- bloqueo del PR
- revisión humana
- replan obligatorio

Si toca zonas críticas, no debería avanzar sin aprobación.

## 28. ¿Cómo se evita que el Integration Assistant sea otro punto de fallo?

Con modo degradado.

Si no está disponible:

- checklist manual de solape/drift
- reviewer humano
- CI/static analysis obligatorios

El sistema no depende totalmente de él.

## 29. ¿Cómo se justifica construir esto?

Porque el coste de no gobernar agentes aumenta con la escala.

Sin gobierno aparecen:

- conflictos
- retrabajo
- pérdida de contexto
- costes opacos
- decisiones no auditables
- dependencia de chats privados
- difícil handoff entre desarrolladores
- poca capacidad para comparar modelos/proveedores

## 30. ¿Qué parte no automatizarías?

No automatizaría completamente:

- auth
- seguridad
- datos sensibles
- infraestructura crítica
- resolución de conflictos semánticos complejos
- aprobación final de PRs críticos
- cambios cross-cutting de alto impacto

Ahí el agente asiste, pero decide una persona.

## 31. ¿Qué es audit trail?

La cadena reconstruible de una ejecución:

issue -> plan -> aprobación -> ejecución -> run record -> diff -> tests -> coste -> PR -> merge

Sirve para saber:

- qué se hizo
- quién aprobó
- con qué contexto
- qué cambió
- qué validaciones pasaron
- cuánto costó
- cómo revertir

## 32. ¿Cuál es el mayor riesgo de tu propuesta?

Prometer más integración de la que Cursor permite.

Por eso diseño con:

- adapters
- modos degradados
- estado reconstruible
- confidence_level en costes
- validación técnica previa

## 33. ¿Qué validarías primero?

Primero validaría:

- APIs reales de Cursor
- capacidades de Plan Mode/CLI/headless/Cloud Agents o equivalentes
- analytics/usage disponible
- BYOK/gateway viable o no
- automatización con GitHub API
- export/import de sesiones
- logs o usage exportable

## 34. ¿Qué entregaría como primera fase real?

No un MVP como entrega de la prueba.

Como fase futura:

- una plantilla representativa
- estructura .agent-workspace
- planes versionados
- run records
- flujo issue -> plan -> branch -> PR
- coste estimado
- detección básica de solape

## 35. ¿Cuál es la frase final?

No vendo autonomía total. Vendo control operativo sobre la autonomía: planes, contexto explícito, límites de alcance, validación, rollback, trazabilidad y coste con nivel de confianza.

## 36. ¿Billing correlated es lo mismo que runtime measured?

No.

billing_correlated significa que cruzo la información de facturación o analytics disponible con usuarios, periodos, modelos o metadatos internos.

runtime_measured significa que el runtime o gateway entrega usage real asociado a una ejecución concreta.

billing_correlated es mejor que una estimación pura, pero no debe presentarse como medición exacta por run.

**Mensaje clave:** No presento coste correlacionado o imputado como si fuera coste medido.
