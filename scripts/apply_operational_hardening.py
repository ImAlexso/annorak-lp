#!/usr/bin/env python3
from pathlib import Path
import json
import shutil
from datetime import datetime

ROOT = Path(".")
BACKUP_DIR = ROOT / ".backups" / f"hardening_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

FILES_TO_BACKUP = [
    "README.md",
    "docs/01_propuesta_completa.md",
    "docs/02_defensa_oral.md",
    "docs/04_limites_y_tradeoffs.md",
    "data/decisions.json",
    "data/risks.json",
    "data/defense_questions.json",
    "data/roadmap.json",
    "data/proposal.json"
]


def read(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def write(path: str, content: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(content, encoding="utf-8")


def backup_files() -> None:
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    for file_name in FILES_TO_BACKUP:
        src = ROOT / file_name
        if src.exists():
            dst = BACKUP_DIR / file_name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

    print(f"Backup creado en: {BACKUP_DIR}")


def append_once(path: str, marker: str, block: str) -> None:
    file_path = Path(path)
    text = file_path.read_text(encoding="utf-8")

    if marker not in text:
        text = text.rstrip() + "\n\n" + block.strip() + "\n"
        file_path.write_text(text, encoding="utf-8")
        print(f"Actualizado: {path}")
    else:
        print(f"Ya existía marker en: {path}")


def replace_workspace_structure(text: str) -> str:
    old = """.agent-workspace/
- project-context.md
- repo-map.json
- plans/
- run-records/
- decisions/
- sessions-summary/
- risk-policies/
- integration-notes/"""

    new = """.agent-workspace/
- project-context.md
- repo-map.json
- plans/
- decisions/
- risk-policies/
- pointers/"""

    text = text.replace(old, new)

    old_2 = """.agent-workspace/
  project-context.md
  repo-map.json
  plans/
  run-records/
  decisions/
  sessions-summary/
  risk-policies/
  integration-notes/"""

    new_2 = """.agent-workspace/
  project-context.md
  repo-map.json
  plans/
  decisions/
  risk-policies/
  pointers/"""

    text = text.replace(old_2, new_2)
    return text


def update_markdown_files() -> None:
    # 01 propuesta completa
    p = Path("docs/01_propuesta_completa.md")
    text = p.read_text(encoding="utf-8")
    text = text.replace("- run records\n", "- run record summaries/pointers\n")
    text = text.replace("- sessions-summary/\n", "")
    text = text.replace("- integration-notes/\n", "")
    text = replace_workspace_structure(text)
    p.write_text(text, encoding="utf-8")

    hardening_block = """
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
"""
    append_once("docs/01_propuesta_completa.md", "## 23. Endurecimiento operativo", hardening_block)

    # 02 defensa oral
    p = Path("docs/02_defensa_oral.md")
    text = p.read_text(encoding="utf-8")
    text = replace_workspace_structure(text)
    text = text.replace("- run-records/\n", "")
    text = text.replace("- sessions-summary/\n", "")
    text = text.replace("- integration-notes/\n", "")
    p.write_text(text, encoding="utf-8")

    oral_addition = """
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
"""
    append_once("docs/02_defensa_oral.md", "## 19. Ajuste importante: GitHub no es un data lake de agentes", oral_addition)

    # 04 limites
    limits_addition = """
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
"""
    append_once("docs/04_limites_y_tradeoffs.md", "## 16. Endurecimiento operativo añadido", limits_addition)


def load_json_list(path: str) -> list:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save_json(path: str, data) -> None:
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def upsert_by_id(items: list, new_item: dict) -> list:
    item_id = new_item["id"]
    replaced = False

    for idx, item in enumerate(items):
        if item.get("id") == item_id:
            items[idx] = new_item
            replaced = True
            break

    if not replaced:
        items.append(new_item)

    return items


def update_decisions() -> None:
    path = "data/decisions.json"
    items = load_json_list(path)

    new_decisions = [
        {
            "id": "D025",
            "category": "data_ownership",
            "decision": "Usar GitHub como fuente de artefactos versionables y DB/Object Store para telemetría cruda.",
            "why": "Evita contaminar el repo con run records crudos, sesiones, snapshots y logs de agentes.",
            "alternative": "Guardar todo dentro de .agent-workspace.",
            "why_not": "Convierte GitHub en un data lake, degrada diffs y genera ruido en PRs.",
            "business_impact": "Mejora auditabilidad y claridad del repositorio.",
            "technical_impact": ".agent-workspace pasa a ser pointers-only: plans, decisions y referencias a DB/object store.",
            "risk": "Mayor complejidad por separar artefactos y operación.",
            "mitigation": "Definir source of truth por entidad y reconciliación GitHub↔DB.",
            "defense_line": "GitHub guarda artefactos revisables; la DB guarda operación viva."
        },
        {
            "id": "D026",
            "category": "consistency",
            "decision": "Sincronizar GitHub y DB mediante inbox pattern, idempotencia, event log y reconciliación periódica.",
            "why": "Los webhooks pueden fallar, llegar duplicados o llegar fuera de orden.",
            "alternative": "Confiar solo en webhooks en tiempo real.",
            "why_not": "No es robusto para una plataforma empresarial.",
            "business_impact": "Reduce pérdida de trazabilidad y mejora recuperación.",
            "technical_impact": "Persistir eventos raw, procesar idempotente y reconciliar con GitHub API.",
            "risk": "Complejidad operacional adicional.",
            "mitigation": "Event log, delivery_id único, polling de respaldo y replay.",
            "defense_line": "El webhook acelera; la reconciliación garantiza."
        },
        {
            "id": "D027",
            "category": "runtime_modes",
            "decision": "Distinguir Orchestrated Mode y Observed Mode según capacidades reales del runtime.",
            "why": "Un adapter no puede inventar headless, usage granular o export de sesión.",
            "alternative": "Prometer un único modo operativo para todos los runtimes.",
            "why_not": "Sería falso si Cursor/Codex/Claude Code no exponen las mismas capacidades.",
            "business_impact": "Hace honesta la propuesta y evita depender de capacidades no confirmadas.",
            "technical_impact": "El sistema registra mode=full/degraded/observed y confidence_level.",
            "risk": "Métricas menos homogéneas entre runtimes.",
            "mitigation": "Normalizar datos y marcar nivel de confianza.",
            "defense_line": "Adapters encapsulan capacidades; no las inventan."
        },
        {
            "id": "D028",
            "category": "run_record",
            "decision": "Definir run record mínimo obligatorio con estado quarantined si falta metadata crítica.",
            "why": "Sin campos mínimos no hay atribución, audit trail ni coste defendible.",
            "alternative": "Permitir ejecuciones sin metadata mínima.",
            "why_not": "Convierte el modo degradado en un coladero.",
            "business_impact": "Protege auditabilidad y responsabilidad.",
            "technical_impact": "Schema validation y bloqueo/revisión de PRs asociados si el run queda quarantined.",
            "risk": "Puede generar fricción en delivery.",
            "mitigation": "Override humano justificado y aplicar bloqueo fuerte solo en zonas críticas.",
            "defense_line": "Sin run_id, task_id, base_sha y responsable no hay auditabilidad suficiente."
        },
        {
            "id": "D029",
            "category": "identity_attribution",
            "decision": "Separar agent_id, agent_profile_id, runtime_id, model_id, provider_id, run_id, user_id y task_id.",
            "why": "Token Ledger y audit trail requieren atribución precisa de persona, tarea, runtime, modelo y ejecución.",
            "alternative": "Usar un único agent_id genérico.",
            "why_not": "Mezcla perfil, instancia, modelo y proveedor; debilita auditoría y coste.",
            "business_impact": "Hace defendible la responsabilidad y el coste por tarea/proyecto.",
            "technical_impact": "Modelo de identidad normalizado en DB.",
            "risk": "Más metadata que capturar.",
            "mitigation": "Automatizar captura y exigir mínimo manual en degradado.",
            "defense_line": "task_id agrupa trabajo; run_id identifica ejecución; agent_profile_id versiona configuración; runtime/model/provider explican cómo se ejecutó."
        },
        {
            "id": "D030",
            "category": "drift_policy",
            "decision": "Modelar drift como score con tolerancias, allowlists, globs y bloqueos por zona crítica.",
            "why": "planned_files vs touched_files es demasiado binario y genera ruido con formatters/refactors.",
            "alternative": "Bloquear cualquier archivo fuera de plan.",
            "why_not": "Sería burocrático y poco realista.",
            "business_impact": "Reduce falsos positivos sin perder control en zonas críticas.",
            "technical_impact": "Drift policy por riesgo: tolerated, logged, replan_required, blocked.",
            "risk": "Tolerancias mal configuradas pueden ocultar cambios importantes.",
            "mitigation": "CODEOWNERS, paths críticos y revisión humana en high risk.",
            "defense_line": "Drift no es binario; se calcula y se gobierna por riesgo."
        },
        {
            "id": "D031",
            "category": "integration_queue",
            "decision": "Usar scheduling de integración por riesgo, SLO, cliente, módulo, dependencias y aging.",
            "why": "Una cola FIFO puede convertirse en cuello de botella o bloquear tareas críticas.",
            "alternative": "Integrar PRs por orden de llegada.",
            "why_not": "No respeta criticidad, dependencias ni prioridad de cliente.",
            "business_impact": "Mejora throughput y reduce starvation.",
            "technical_impact": "priority = f(risk_score, SLO_remaining, client_tier, module_criticality, dependency_depth, aging).",
            "risk": "Política difícil de calibrar.",
            "mitigation": "Pesos configurables, métricas de cola y backpressure.",
            "defense_line": "Gobernar concurrencia no es bloquear; es priorizar con reglas explícitas."
        },
        {
            "id": "D032",
            "category": "cost_accounting",
            "decision": "Distinguir coste macro, estimado, imputado y medido, con cierre contable mensual.",
            "why": "confidence_level no basta si no se reconcilia contra factura real.",
            "alternative": "Mostrar estimaciones por tarea sin reconciliación.",
            "why_not": "Puede inducir a error financiero.",
            "business_impact": "Permite control financiero honesto.",
            "technical_impact": "Monthly cost closing: factura real vs suma medida/imputada/estimada.",
            "risk": "El coste por tarea puede ser aproximado si no hay usage granular.",
            "mitigation": "No presentar imputado como medido y mantener delta de reconciliación.",
            "defense_line": "El coste exacto por tarea solo existe si la fuente da usage granular; si no, lo etiqueto como estimado o imputado."
        },
        {
            "id": "D033",
            "category": "integration_risk_score",
            "decision": "Definir Integration Risk Score cuantificable.",
            "why": "Si el Integration Assistant no tiene criterios medibles, suena a humo.",
            "alternative": "Que el agente revise conflictos de forma cualitativa.",
            "why_not": "No es auditable ni defendible.",
            "business_impact": "Aumenta confianza en escalado y revisión.",
            "technical_impact": "Score basado en blast radius, critical paths, drift, dependencias, tests y confianza del agente.",
            "risk": "Score imperfecto o mal calibrado.",
            "mitigation": "Pesos configurables y decisión humana en riesgo medio/alto.",
            "defense_line": "El Integration Assistant no decide por magia; calcula riesgo y escala."
        }
    ]

    for decision in new_decisions:
        items = upsert_by_id(items, decision)

    save_json(path, items)


def update_risks() -> None:
    path = "data/risks.json"
    items = load_json_list(path)

    new_risks = [
        {
            "id": "R011",
            "risk": "Contaminación del repo por telemetría de agentes.",
            "impact": "Alto",
            "why_it_matters": ".agent-workspace puede crecer rápido y generar ruido en PRs, diffs y revisiones.",
            "mitigation": "Hacer .agent-workspace pointers-only y mover run records crudos, snapshots y sesiones a DB/Object Store.",
            "defense_line": "GitHub no es data lake; GitHub guarda artefactos versionables y punteros."
        },
        {
            "id": "R012",
            "risk": "Desincronización GitHub ↔ DB.",
            "impact": "Alto",
            "why_it_matters": "Webhooks pueden fallar, duplicarse o llegar fuera de orden.",
            "mitigation": "Inbox pattern, idempotencia, event log, reconciliación periódica, polling y replay.",
            "defense_line": "No confío solo en webhooks; reconcilio contra GitHub como red de seguridad."
        },
        {
            "id": "R013",
            "risk": "Adapters vistos como portabilidad completa.",
            "impact": "Medio",
            "why_it_matters": "Un adapter no puede inventar capacidades que el runtime no ofrece.",
            "mitigation": "Distinguir Orchestrated Mode y Observed Mode.",
            "defense_line": "Adapters encapsulan capacidades; no las crean."
        },
        {
            "id": "R014",
            "risk": "Modo degradado sin run record mínimo suficiente.",
            "impact": "Alto",
            "why_it_matters": "Sin campos mínimos no hay audit trail ni atribución de coste/persona/tarea.",
            "mitigation": "Schema obligatorio, estado quarantined y bloqueo/review en zonas críticas.",
            "defense_line": "Modo degradado no significa sin control."
        },
        {
            "id": "R015",
            "risk": "Drift detection demasiado ruidoso.",
            "impact": "Medio",
            "why_it_matters": "planned_files vs touched_files puede generar falsos positivos con formatters, generated files o refactors.",
            "mitigation": "Drift score con tolerancias, allowlists, globs y bloqueos por rutas críticas.",
            "defense_line": "Drift no es binario; se gobierna por riesgo."
        },
        {
            "id": "R016",
            "risk": "Coste por tarea no reconciliado contra factura real.",
            "impact": "Medio",
            "why_it_matters": "Estimaciones o imputaciones pueden no cuadrar con coste real del proveedor.",
            "mitigation": "Monthly cost closing y clasificación estimated/imputed/measured.",
            "defense_line": "No presento coste imputado como medido."
        }
    ]

    for risk in new_risks:
        items = upsert_by_id(items, risk)

    save_json(path, items)


def update_questions() -> None:
    path = "data/defense_questions.json"
    items = load_json_list(path)

    new_questions = [
        {
            "id": "Q026",
            "question": "¿No estás convirtiendo GitHub en un data lake de telemetría?",
            "answer": "No. .agent-workspace es pointers-only. GitHub guarda planes, decisiones y punteros verificables. Run records crudos, sesiones, snapshots, drift raw y coste viven en DB/Object Store.",
            "key_message": "GitHub guarda artefactos versionables; la DB guarda operación viva."
        },
        {
            "id": "Q027",
            "question": "¿Cómo sincronizas GitHub y la DB?",
            "answer": "Con webhooks persistidos mediante inbox pattern, idempotencia por delivery_id, event log, reconciliación periódica contra GitHub API, polling de respaldo y replay.",
            "key_message": "El webhook acelera; la reconciliación garantiza."
        },
        {
            "id": "Q028",
            "question": "¿Un adapter garantiza que puedes cambiar Cursor por otro runtime?",
            "answer": "No. Un adapter encapsula integración, pero no inventa capacidades. Si falta headless, usage o export, el modelo operativo degrada a observado o estimated.",
            "key_message": "Adapters encapsulan capacidades; no las crean."
        },
        {
            "id": "Q029",
            "question": "¿Qué es el modo observado?",
            "answer": "Es cuando el runtime no permite orquestación programática completa. El humano dispara el agente y la plataforma observa GitHub, PRs, checks, run record mínimo y coste estimado/imputado.",
            "key_message": "Si no puedo orquestar, observo y mantengo trazabilidad mínima."
        },
        {
            "id": "Q030",
            "question": "¿Qué campos mínimos exige un run record?",
            "answer": "run_id, task_id, user_id, agent_profile_id, runtime_id, model_id, provider_id, repo, base_sha, started_at, status, mode y plan_ref.",
            "key_message": "Sin metadata mínima no hay atribución ni auditabilidad."
        },
        {
            "id": "Q031",
            "question": "¿Qué pasa si falta metadata mínima?",
            "answer": "El run queda quarantined. No entra en métricas definitivas ni coste medido y puede bloquear merge si afecta a zonas críticas, salvo override humano justificado.",
            "key_message": "Modo degradado no significa sin control."
        },
        {
            "id": "Q032",
            "question": "¿Qué diferencia hay entre agent_id y agent_profile_id?",
            "answer": "agent_profile_id es la configuración versionada: prompt, tools y policy. agent_id es la instancia lógica/efímera de agente en una ejecución concreta.",
            "key_message": "Perfil versiona configuración; agent_id identifica instancia."
        },
        {
            "id": "Q033",
            "question": "¿Cómo evitas que drift detection genere ruido?",
            "answer": "Con tolerancias, allowlists, globs, generated files permitidos, formatters tolerados, scoring por riesgo y bloqueo solo en rutas críticas o cambios no autorizados.",
            "key_message": "Drift no es binario; se gobierna por riesgo."
        },
        {
            "id": "Q034",
            "question": "¿Cómo priorizas la cola de integración?",
            "answer": "No uso FIFO simple. Priorizo por risk_score, SLO restante, tier de cliente, criticidad del módulo, dependencias y aging para evitar starvation.",
            "key_message": "Gobernar concurrencia es priorizar explícitamente."
        },
        {
            "id": "Q035",
            "question": "¿Cómo defiendes coste por tarea si no hay usage granular?",
            "answer": "Distingo coste macro fiable, coste estimado, coste imputado y coste medido. Nunca presento imputado como medido y reconcilio mensualmente contra factura real.",
            "key_message": "El coste exacto por tarea solo existe si la fuente da granularidad."
        }
    ]

    for question in new_questions:
        items = upsert_by_id(items, question)

    save_json(path, items)


def update_roadmap() -> None:
    path = "data/roadmap.json"
    items = load_json_list(path)

    phase = {
        "phase": "Fase 1.5 — Endurecimiento operativo",
        "goal": "Cerrar huecos de operación empresarial antes de escalar la plataforma.",
        "items": [
            "definir GitHub vs DB source-of-truth",
            "hacer .agent-workspace pointers-only",
            "definir run record mínimo",
            "normalizar identidad y atribución",
            "implementar inbox pattern para eventos",
            "añadir reconciliación GitHub ↔ DB",
            "definir drift policy con tolerancias",
            "definir scheduling de integración",
            "definir cost closing mensual",
            "definir Integration Risk Score"
        ],
        "success_criteria": [
            "GitHub no contiene telemetría cruda",
            "cada run tiene metadata mínima",
            "cada coste tiene confidence_level",
            "cada PR tiene risk score o revisión equivalente",
            "webhooks pueden fallar sin perder trazabilidad",
            "los modos orquestado y observado están documentados"
        ],
        "main_risk": "Aumentar complejidad operativa.",
        "mitigation": "Aplicar el endurecimiento por riesgo y mantener fallback manual controlado."
    }

    if not any(item.get("phase") == phase["phase"] for item in items):
        items.insert(2, phase)

    save_json(path, items)


def update_proposal_json() -> None:
    path = Path("data/proposal.json")
    if not path.exists():
        return

    data = json.loads(path.read_text(encoding="utf-8"))

    data["operational_hardening"] = {
        "github_policy": ".agent-workspace is pointers-only: plans, decisions, risk policies and pointers. Raw run records, sessions, snapshots, telemetry and cost live in DB/Object Store.",
        "consistency_model": "GitHub webhooks persisted through inbox pattern, idempotent processing, periodic reconciliation, fallback polling and replay from event log.",
        "runtime_modes": ["orchestrated", "observed"],
        "run_record_minimum": [
            "run_id",
            "task_id",
            "user_id",
            "agent_profile_id",
            "runtime_id",
            "model_id",
            "provider_id",
            "repo",
            "base_sha",
            "started_at",
            "status",
            "mode",
            "plan_ref"
        ],
        "cost_types": [
            "macro",
            "estimated",
            "imputed",
            "measured"
        ],
        "integration_risk_score": "Weighted score using blast radius, critical paths, drift, dependencies, test coverage delta and agent confidence."
    }

    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    backup_files()
    update_markdown_files()
    update_decisions()
    update_risks()
    update_questions()
    update_roadmap()
    update_proposal_json()
    print("Hardening aplicado correctamente.")


if __name__ == "__main__":
    main()
