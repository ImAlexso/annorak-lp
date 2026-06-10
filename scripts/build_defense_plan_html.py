#!/usr/bin/env python3
from pathlib import Path
import json
import html

OUT = Path("study/defense-plan.html")
OUT.parent.mkdir(parents=True, exist_ok=True)

def load_json(path, default):
    p = Path(path)
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8"))

def esc(value):
    return html.escape(str(value if value is not None else ""))

decisions = load_json("data/decisions.json", [])
risks = load_json("data/risks.json", [])
questions = load_json("data/defense_questions.json", [])
proposal = load_json("data/proposal.json", {})

thesis = proposal.get(
    "core_thesis",
    "No construyo mejores agentes; construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste."
)

final_pitch = proposal.get(
    "final_pitch",
    "No vendo autonomía total. Vendo control operativo sobre la autonomía."
)

def card(title, body, defense="", tag="plan"):
    return f"""
    <article class="card searchable" data-search="{esc(title + ' ' + body + ' ' + defense)}">
      <span class="pill">{esc(tag)}</span>
      <h3>{esc(title)}</h3>
      <p>{esc(body)}</p>
      {f'<div class="defense">{esc(defense)}</div>' if defense else ''}
    </article>
    """

def render_decisions():
    chunks = []
    for d in decisions:
        chunks.append(card(
            f"{d.get('id', '')} · {d.get('decision', '')}",
            f"Por qué: {d.get('why', '')}",
            d.get("defense_line", ""),
            "decisión"
        ))
    return "\n".join(chunks)

def render_risks():
    chunks = []
    for r in risks:
        chunks.append(card(
            f"{r.get('id', '')} · {r.get('risk', '')}",
            f"Impacto: {r.get('impact', '')}. Mitigación: {r.get('mitigation', '')}",
            r.get("defense_line", ""),
            "riesgo"
        ))
    return "\n".join(chunks)

def render_questions():
    chunks = []
    for q in questions:
        chunks.append(card(
            f"{q.get('id', '')} · {q.get('question', '')}",
            q.get("answer", ""),
            q.get("key_message", ""),
            "pregunta"
        ))
    return "\n".join(chunks)

html_page = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Annorak Defense Plan</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body {{
      margin: 0;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #eef2ff;
      color: #111827;
    }}
    header {{
      background: linear-gradient(135deg, #111827, #1d4ed8);
      color: white;
      padding: 34px;
    }}
    header h1 {{
      margin: 0 0 12px;
      font-size: 42px;
      letter-spacing: -0.04em;
    }}
    header p {{
      max-width: 1050px;
      line-height: 1.6;
      color: #dbeafe;
    }}
    nav {{
      position: sticky;
      top: 0;
      z-index: 10;
      display: flex;
      gap: 8px;
      overflow-x: auto;
      background: rgba(255,255,255,.92);
      backdrop-filter: blur(10px);
      border-bottom: 1px solid #e5e7eb;
      padding: 10px 18px;
    }}
    nav a {{
      text-decoration: none;
      color: #334155;
      background: white;
      border: 1px solid #e5e7eb;
      border-radius: 999px;
      padding: 9px 13px;
      font-weight: 700;
      white-space: nowrap;
    }}
    main {{
      max-width: 1350px;
      margin: 0 auto;
      padding: 26px;
    }}
    section {{
      margin: 34px 0;
      scroll-margin-top: 80px;
    }}
    h2 {{
      font-size: 32px;
      letter-spacing: -0.04em;
      margin-bottom: 14px;
    }}
    .toolbar {{
      margin: 18px 0;
    }}
    input {{
      width: 100%;
      max-width: 760px;
      padding: 14px 16px;
      border: 1px solid #cbd5e1;
      border-radius: 14px;
      font-size: 15px;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(310px, 1fr));
      gap: 16px;
    }}
    .card {{
      background: white;
      border: 1px solid #e5e7eb;
      border-radius: 20px;
      padding: 18px;
      box-shadow: 0 18px 40px rgba(15,23,42,.10);
    }}
    .card h3 {{
      margin: 10px 0;
      line-height: 1.2;
    }}
    .card p {{
      color: #334155;
      line-height: 1.55;
    }}
    .pill {{
      display: inline-block;
      background: #dbeafe;
      color: #1d4ed8;
      border-radius: 999px;
      padding: 5px 9px;
      font-size: 11px;
      font-weight: 900;
      text-transform: uppercase;
      letter-spacing: .05em;
    }}
    .defense {{
      margin-top: 12px;
      background: #f8fafc;
      border-left: 4px solid #2563eb;
      padding: 12px;
      border-radius: 12px;
      font-weight: 750;
    }}
    .map {{
      background: white;
      border-radius: 20px;
      border: 1px solid #e5e7eb;
      padding: 20px;
      line-height: 1.7;
    }}
    .hidden {{
      display: none;
    }}
  </style>
</head>
<body>
  <header>
    <h1>Annorak Defense Plan</h1>
    <p><strong>Tesis:</strong> {esc(thesis)}</p>
    <p><strong>Pitch:</strong> {esc(final_pitch)}</p>
  </header>

  <nav>
    <a href="#mapa">Mapa</a>
    <a href="#problemas">Tres problemas</a>
    <a href="#conceptos">Qué es cada cosa</a>
    <a href="#casos">Casos de defensa</a>
    <a href="#riesgos-intrinsecos">Riesgos intrínsecos</a>
    <a href="#decisiones">Decisiones</a>
    <a href="#riesgos">Riesgos</a>
    <a href="#preguntas">Preguntas</a>
  </nav>

  <main>
    <div class="toolbar">
      <input id="search" placeholder="Buscar: drift, adapter, GitHub, DB, cost, runtime, worktree...">
    </div>

    <section id="mapa">
      <h2>1. Mapa mental</h2>
      <div class="map searchable">
        <p><strong>Annorak pide tres cosas:</strong> arrancar proyectos desde plantillas, coordinar varios agentes/personas sobre el mismo repo y atribuir coste por tokens.</p>
        <p><strong>Nuestra respuesta:</strong> Template Registry + Plan-first workflow + Token Ledger.</p>
        <p><strong>Principio duro:</strong> GitHub guarda artefactos versionables; DB/Object Store guarda operación viva.</p>
        <p><strong>Defensa clave:</strong> no prometo autonomía total; vendo control operativo sobre autonomía.</p>
      </div>
    </section>

    <section id="problemas">
      <h2>2. Las tres cosas que pide la prueba</h2>
      <div class="grid">
        {card("1. Arranque automatizado", "Template Registry con scaffold, rules, skills, docs, GitHub config, owners, lifecycle y métricas.", "Una plantilla no reutiliza solo código; reutiliza conocimiento operativo.")}
        {card("2. Colaboración multiagente", "Plan-first, Agent Runtime Adapters, workspace pointers-only, run record mínimo, drift policy, integration queue y modos orquestado/observado.", "No hago que los agentes trabajen sin control; hago su trabajo revisable, integrable y recuperable.")}
        {card("3. Coste por tokens", "Token Ledger, Budget Guard, confidence_level, coste macro/estimated/imputed/measured y cierre contable mensual.", "No presento coste imputado como coste medido.")}
      </div>
    </section>

    <section id="conceptos">
      <h2>3. Qué es cada cosa y qué NO es</h2>
      <div class="grid">
        {card("Runtime de agente", "Cursor, Codex, Claude Code o VS Code Copilot. Es donde trabaja el agente.", "No es el modelo. El runtime ejecuta; el modelo razona/genera.")}
        {card("Modelo / proveedor", "Modelo es GPT/Claude/Gemini. Proveedor es OpenAI/Anthropic/Google/Azure.", "Separarlo permite cambiar proveedor sin romper la contabilidad interna.")}
        {card("Branch", "Línea de cambios en Git.", "No dice dónde se ejecutan realmente los cambios.")}
        {card("Worktree", "Carpeta física separada del mismo repo con una rama distinta.", "Permite trabajar en ramas distintas sin pisar el workspace principal.")}
        {card("Execution location", "Local, worktree local, remote SSH, cloud agent o GitHub-hosted.", "No basta con saber la rama; hay que saber dónde y cómo se ejecutó.")}
        {card("Adapter", "Capa que traduce una intención interna a una herramienta externa.", "Encapsula capacidades; no las inventa.")}
        {card("Run record", "Registro de una ejecución concreta. El crudo vive en DB/Object Store; GitHub guarda summary/punteros.", "Sin run_id, task_id, base_sha y responsable no hay auditabilidad suficiente.")}
        {card("Integration Assistant", "Analizador de riesgo de integración.", "No decide por magia; calcula riesgo y escala a humano.")}
      </div>
    </section>

    <section id="casos">
      <h2>4. Casos posibles de defensa</h2>
      <div class="grid">
        {card("Cursor no da usage por tarea", "El coste pasa a estimated/imputed. El coste macro por factura sigue siendo fiable. Se reconcilia mensualmente.", "El coste exacto por tarea solo existe si la fuente da granularidad.")}
        {card("El agente toca archivos fuera de plan", "Se calcula drift score. Formatter/generated se tolera; módulo no declarado requiere replan; auth/infra/datos bloquea.", "Drift no es binario; se gobierna por riesgo.")}
        {card("Dos agentes trabajan en paralelo", "Cada uno tiene base_sha, branch/worktree/location y plan. La cola prioriza por riesgo, SLO, cliente, módulo, dependencias y aging.", "Gobernar concurrencia es priorizar con reglas explícitas.")}
        {card("Falla un webhook de GitHub", "Inbox pattern, idempotencia, event log, polling de respaldo y reconciliación periódica.", "El webhook acelera; la reconciliación garantiza.")}
        {card("Falta metadata mínima", "El run queda quarantined. No entra en métricas definitivas y puede bloquear merge en zonas críticas salvo override justificado.", "Modo degradado no significa sin control.")}
        {card("Plantilla obsoleta", "CI valida repo-map, owners revisan métricas y hay lifecycle experimental/validated/deprecated.", "Las plantillas son activos vivos.")}
      </div>
    </section>

    <section id="riesgos-intrinsecos">
      <h2>5. Riesgos intrínsecos y derivadas</h2>
      <div class="grid">
        {card("Runtime opaco", "Cursor/Codex/Claude Code pueden no dar todas las APIs o telemetría.", "Adapters + modos orquestado/observado + confidence_level.")}
        {card("GitHub contaminado", "Meter telemetría cruda en .agent-workspace haría ruido y degradaría PRs.", ".agent-workspace es pointers-only.")}
        {card("Coste falso", "Si no hay usage granular, no puedes vender coste exacto por tarea.", "macro, estimated, imputed, measured + cierre contable.")}
        {card("Drift invisible", "Cambios sin conflicto textual pueden romper funcionalidad.", "Integration Risk Score + tests + static analysis + revisión humana.")}
        {card("Governance lenta", "Si todo exige el mismo control, matas velocidad.", "Light / Standard / Strict según riesgo.")}
        {card("Cola saturada", "Muchos agentes pueden crear congestión.", "Scheduling por prioridad, SLO, aging, dependencias y backpressure.")}
      </div>
    </section>

    <section id="decisiones">
      <h2>6. Decisiones arquitectónicas</h2>
      <div class="grid">
        {render_decisions()}
      </div>
    </section>

    <section id="riesgos">
      <h2>7. Riesgos documentados</h2>
      <div class="grid">
        {render_risks()}
      </div>
    </section>

    <section id="preguntas">
      <h2>8. Preguntas de defensa</h2>
      <div class="grid">
        {render_questions()}
      </div>
    </section>
  </main>

  <script>
    const search = document.getElementById("search");
    search.addEventListener("input", () => {{
      const q = search.value.toLowerCase().trim();
      document.querySelectorAll(".searchable").forEach(el => {{
        const text = (el.dataset.search + " " + el.innerText).toLowerCase();
        el.classList.toggle("hidden", q && !text.includes(q));
      }});
    }});
  </script>
</body>
</html>
"""

OUT.write_text(html_page, encoding="utf-8")
print(f"Generado: {OUT}")
