#!/usr/bin/env python3
from pathlib import Path
import json
import html
import re

ROOT = Path(".")
OUT_DIR = ROOT / "study"
OUT_FILE = OUT_DIR / "index.html"

DOC_FILES = [
    "docs/00_resumen_ejecutivo.md",
    "docs/01_propuesta_completa.md",
    "docs/02_defensa_oral.md",
    "docs/03_preguntas_y_respuestas.md",
    "docs/04_limites_y_tradeoffs.md",
    "docs/98_defense_cards.md",
    "docs/99_preguntas_generadas.md",
]

DATA_FILES = {
    "proposal": "data/proposal.json",
    "decisions": "data/decisions.json",
    "risks": "data/risks.json",
    "questions": "data/defense_questions.json",
    "roadmap": "data/roadmap.json",
}


def load_text(path: str) -> str:
    p = ROOT / path
    if not p.exists():
        return ""
    return p.read_text(encoding="utf-8")


def load_json(path: str):
    p = ROOT / path
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def md_to_html(md: str) -> str:
    """
    Conversor Markdown mínimo para estudio.
    Suficiente para headings, listas, párrafos y bloques de código.
    """
    lines = md.splitlines()
    out = []
    in_code = False
    code_lines = []
    in_ul = False

    def close_ul():
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    for line in lines:
        raw = line
        stripped = line.strip()

        if stripped.startswith("```"):
            if not in_code:
                close_ul()
                in_code = True
                code_lines = []
            else:
                escaped = html.escape("\n".join(code_lines))
                out.append(f"<pre><code>{escaped}</code></pre>")
                in_code = False
            continue

        if in_code:
            code_lines.append(raw)
            continue

        if not stripped:
            close_ul()
            continue

        if stripped.startswith("#"):
            close_ul()
            level = len(stripped) - len(stripped.lstrip("#"))
            title = stripped[level:].strip()
            level = min(level, 4)
            out.append(f"<h{level}>{html.escape(title)}</h{level}>")
            continue

        if stripped.startswith("- "):
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            item = stripped[2:].strip()
            out.append(f"<li>{inline_md(item)}</li>")
            continue

        close_ul()
        out.append(f"<p>{inline_md(stripped)}</p>")

    close_ul()

    if in_code:
        escaped = html.escape("\n".join(code_lines))
        out.append(f"<pre><code>{escaped}</code></pre>")

    return "\n".join(out)


def inline_md(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    return text


def safe_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def get_file_name(path: str) -> str:
    return Path(path).name


def build_docs_html():
    sections = []

    for path in DOC_FILES:
        text = load_text(path)
        if not text:
            continue

        sections.append(
            f"""
            <article class="doc-card searchable" data-type="doc" data-title="{html.escape(get_file_name(path))}">
              <div class="card-header">
                <span class="pill">doc</span>
                <h3>{html.escape(get_file_name(path))}</h3>
              </div>
              <div class="doc-content">
                {md_to_html(text)}
              </div>
            </article>
            """
        )

    return "\n".join(sections)


def build_html():
    proposal = load_json(DATA_FILES["proposal"]) or {}
    decisions = load_json(DATA_FILES["decisions"]) or []
    risks = load_json(DATA_FILES["risks"]) or []
    questions = load_json(DATA_FILES["questions"]) or []
    roadmap = load_json(DATA_FILES["roadmap"]) or []

    docs_html = build_docs_html()

    thesis = html.escape(proposal.get("core_thesis", "No construyo mejores agentes; construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste."))
    final_pitch = html.escape(proposal.get("final_pitch", "No vendo autonomía total. Vendo control operativo sobre la autonomía."))

    master_mermaid = r"""
flowchart TB
    A["Annorak Agent Governance Platform"]:::title

    A --> B["1. Arranque automatizado"]
    A --> C["2. Colaboración multiagente"]
    A --> D["3. Coste por tokens"]

    B --> B1["Template Registry"]
    B --> B2["Templates-as-Code"]
    B --> B3["Rules / Skills / Docs / GitHub config"]
    B --> B4["Owners + versionado + métricas"]

    C --> C1["Plan-first workflow"]
    C --> C2["Agent Runtime Adapters"]
    C --> C3["Project Agent Workspace"]
    C --> C4["GitHub pointers-only"]
    C --> C5["DB/Object Store operación viva"]
    C --> C6["Run record mínimo"]
    C --> C7["Drift policy"]
    C --> C8["Integration Risk Score"]
    C --> C9["Orchestrated / Observed Mode"]

    D --> D1["Token Ledger"]
    D --> D2["Budget Guard"]
    D --> D3["confidence_level"]
    D --> D4["macro / estimated / imputed / measured"]
    D --> D5["Monthly Cost Closing"]

    A --> E["Principios duros"]
    E --> E1["Cursor/runtime no es fuente de verdad"]
    E --> E2["No porto memoria interna"]
    E --> E3["GitHub no es data lake"]
    E --> E4["Adapters encapsulan; no inventan"]
    E --> E5["Integration Assistant no decide solo"]

    classDef title fill:#111827,color:#fff,stroke:#111827,stroke-width:2px;
    classDef main fill:#dbeafe,stroke:#2563eb,color:#111827;
    classDef sub fill:#ecfccb,stroke:#65a30d,color:#111827;
    classDef warn fill:#fef3c7,stroke:#d97706,color:#111827;
    class B,C,D,E main;
    class B1,B2,B3,B4,C1,C2,C3,C4,C5,C6,C7,C8,C9,D1,D2,D3,D4,D5 sub;
    class E1,E2,E3,E4,E5 warn;
"""

    flow_mermaid = r"""
flowchart LR
    A["Issue / Task"] --> B["Context Discovery"]
    B --> C["Plan"]
    C --> D["Aprobación según riesgo"]
    D --> E["Branch / Worktree / Runtime"]
    E --> F["Agent Run"]
    F --> G["Run Record mínimo"]
    G --> H["PR"]
    H --> I["CI / Tests / Checks"]
    I --> J["Integration Risk Score"]
    J --> K["Review humana"]
    K --> L["Merge"]
    L --> M["Token Ledger"]
    M --> N["Monthly Cost Closing"]

    F --> O["Orchestrated Mode"]
    F --> P["Observed Mode"]

    O --> O1["Runtime permite headless/logs/usage"]
    P --> P1["Humano dispara; plataforma observa GitHub/PRs"]

    classDef main fill:#dbeafe,stroke:#2563eb,color:#111827;
    classDef mode fill:#fef3c7,stroke:#d97706,color:#111827;
    class A,B,C,D,E,F,G,H,I,J,K,L,M,N main;
    class O,P,O1,P1 mode;
"""

    github_db_mermaid = r"""
flowchart TB
    A["Control Plane / Orchestrator"]:::title

    A --> G["GitHub"]
    A --> DB["Orchestrator DB"]
    A --> OS["Object Store"]

    G --> G1["Código"]
    G --> G2["Plans aprobados"]
    G --> G3["Decisions resumidas"]
    G --> G4["Rules / Skills / Profiles"]
    G --> G5["Pointers: run_id + hashes"]

    DB --> D1["Run records crudos"]
    DB --> D2["Coste / usage"]
    DB --> D3["Locks / solapes"]
    DB --> D4["Drift raw + scores"]
    DB --> D5["Integration queue"]
    DB --> D6["Audit operativo"]

    OS --> O1["Snapshots por hash"]
    OS --> O2["Artefactos pesados"]
    OS --> O3["Cold storage"]

    G -. "webhooks" .-> A
    A -. "inbox + idempotencia" .-> DB
    A -. "reconciliación periódica" .-> G

    classDef title fill:#111827,color:#fff,stroke:#111827,stroke-width:2px;
    classDef box fill:#dbeafe,stroke:#2563eb,color:#111827;
    classDef data fill:#ecfccb,stroke:#65a30d,color:#111827;
    class A title;
    class G,DB,OS box;
    class G1,G2,G3,G4,G5,D1,D2,D3,D4,D5,D6,O1,O2,O3 data;
"""

    html_page = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Annorak Defense Study App</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
  <style>
    :root {{
      --bg: #0f172a;
      --panel: #111827;
      --card: #ffffff;
      --muted: #64748b;
      --text: #111827;
      --soft: #f8fafc;
      --blue: #2563eb;
      --green: #16a34a;
      --amber: #d97706;
      --red: #dc2626;
      --border: #e5e7eb;
      --shadow: 0 18px 45px rgba(15, 23, 42, 0.12);
    }}

    * {{
      box-sizing: border-box;
    }}

    body {{
      margin: 0;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #eef2ff;
      color: var(--text);
    }}

    header {{
      background: radial-gradient(circle at top left, #1d4ed8, #111827 48%);
      color: white;
      padding: 34px 28px 28px;
    }}

    header h1 {{
      margin: 0;
      font-size: clamp(28px, 5vw, 52px);
      letter-spacing: -0.04em;
    }}

    header p {{
      max-width: 1000px;
      color: #dbeafe;
      line-height: 1.65;
      font-size: 16px;
    }}

    .hero-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px;
      margin-top: 24px;
    }}

    .hero-card {{
      background: rgba(255,255,255,0.1);
      border: 1px solid rgba(255,255,255,0.16);
      border-radius: 18px;
      padding: 16px;
      backdrop-filter: blur(8px);
    }}

    .hero-card strong {{
      display: block;
      font-size: 24px;
      margin-bottom: 4px;
    }}

    nav {{
      position: sticky;
      top: 0;
      z-index: 20;
      background: rgba(255,255,255,0.92);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      padding: 10px 20px;
      display: flex;
      gap: 8px;
      overflow-x: auto;
    }}

    nav button {{
      border: 1px solid var(--border);
      background: white;
      color: #334155;
      padding: 10px 14px;
      border-radius: 999px;
      cursor: pointer;
      white-space: nowrap;
      font-weight: 650;
    }}

    nav button.active {{
      background: var(--blue);
      color: white;
      border-color: var(--blue);
    }}

    main {{
      max-width: 1380px;
      margin: 0 auto;
      padding: 28px;
    }}

    .toolbar {{
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
      align-items: center;
      margin-bottom: 20px;
    }}

    input[type="search"] {{
      flex: 1;
      min-width: 260px;
      padding: 14px 16px;
      border-radius: 14px;
      border: 1px solid var(--border);
      font-size: 15px;
      box-shadow: var(--shadow);
    }}

    .tab {{
      display: none;
    }}

    .tab.active {{
      display: block;
    }}

    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(310px, 1fr));
      gap: 18px;
    }}

    .card, .doc-card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 22px;
      padding: 20px;
      box-shadow: var(--shadow);
    }}

    .card-header {{
      display: flex;
      gap: 10px;
      align-items: start;
      margin-bottom: 12px;
    }}

    .card-header h3 {{
      margin: 0;
      line-height: 1.25;
    }}

    .pill {{
      display: inline-flex;
      align-items: center;
      border-radius: 999px;
      padding: 5px 9px;
      font-size: 12px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: .04em;
      background: #dbeafe;
      color: #1d4ed8;
      flex-shrink: 0;
    }}

    .pill.risk {{
      background: #fee2e2;
      color: #b91c1c;
    }}

    .pill.decision {{
      background: #dcfce7;
      color: #166534;
    }}

    .pill.question {{
      background: #fef3c7;
      color: #92400e;
    }}

    .muted {{
      color: var(--muted);
      font-size: 14px;
    }}

    .section-title {{
      margin: 8px 0 16px;
      font-size: 28px;
      letter-spacing: -0.03em;
    }}

    .diagram {{
      background: white;
      border: 1px solid var(--border);
      border-radius: 22px;
      padding: 18px;
      margin-bottom: 20px;
      box-shadow: var(--shadow);
      overflow-x: auto;
    }}

    .mermaid {{
      min-width: 760px;
    }}

    details {{
      border-top: 1px solid var(--border);
      padding-top: 12px;
      margin-top: 12px;
    }}

    summary {{
      cursor: pointer;
      font-weight: 800;
      color: #334155;
    }}

    .doc-content {{
      max-height: 620px;
      overflow: auto;
      padding-right: 8px;
    }}

    .doc-content h1,
    .doc-content h2 {{
      border-bottom: 1px solid var(--border);
      padding-bottom: 8px;
      margin-top: 22px;
    }}

    .doc-content p,
    .doc-content li {{
      line-height: 1.65;
    }}

    pre {{
      background: #0f172a;
      color: #e5e7eb;
      padding: 14px;
      border-radius: 14px;
      overflow: auto;
    }}

    code {{
      background: #f1f5f9;
      padding: 2px 5px;
      border-radius: 6px;
    }}

    pre code {{
      background: transparent;
      padding: 0;
    }}

    .flashcard {{
      min-height: 280px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .flash-answer {{
      display: none;
      margin-top: 16px;
      padding: 14px;
      background: #f8fafc;
      border-radius: 14px;
      border: 1px dashed #cbd5e1;
    }}

    .flash-answer.visible {{
      display: block;
    }}

    .btn {{
      border: 0;
      background: var(--blue);
      color: white;
      padding: 10px 13px;
      border-radius: 12px;
      cursor: pointer;
      font-weight: 800;
    }}

    .btn.secondary {{
      background: #334155;
    }}

    .btn.ghost {{
      background: white;
      color: #334155;
      border: 1px solid var(--border);
    }}

    .kpi {{
      font-size: 34px;
      font-weight: 900;
      letter-spacing: -0.05em;
    }}

    .hidden {{
      display: none !important;
    }}

    .footer-note {{
      margin-top: 32px;
      color: var(--muted);
      text-align: center;
    }}

    @media (max-width: 900px) {{
      .hero-grid {{
        grid-template-columns: 1fr;
      }}
      main {{
        padding: 18px;
      }}
    }}
  </style>
</head>
<body>
  <header>
    <h1>Annorak Defense Study App</h1>
    <p>{thesis}</p>
    <p><strong>Pitch final:</strong> {final_pitch}</p>

    <div class="hero-grid">
      <div class="hero-card">
        <strong>{len(decisions)}</strong>
        decisiones arquitectónicas
      </div>
      <div class="hero-card">
        <strong>{len(risks)}</strong>
        riesgos documentados
      </div>
      <div class="hero-card">
        <strong>{len(questions)}</strong>
        preguntas de defensa
      </div>
    </div>
  </header>

  <nav>
    <button class="active" data-tab="dashboard">Dashboard</button>
    <button data-tab="diagrams">Diagramas</button>
    <button data-tab="decisions">Decisiones</button>
    <button data-tab="risks">Riesgos</button>
    <button data-tab="questions">Preguntas</button>
    <button data-tab="flashcards">Repaso</button>
    <button data-tab="docs">Documentos</button>
  </nav>

  <main>
    <div class="toolbar">
      <input id="search" type="search" placeholder="Buscar en toda la app: drift, cost, adapter, GitHub, DB, run record...">
      <button class="btn ghost" onclick="clearSearch()">Limpiar</button>
    </div>

    <section id="dashboard" class="tab active">
      <h2 class="section-title">Visión de estudio</h2>
      <div class="grid">
        <div class="card searchable" data-type="summary">
          <span class="pill">tesis</span>
          <h3>No construyo mejores agentes</h3>
          <p>Construyo el sistema que permite que muchos agentes trabajen con muchas personas sin perder contexto, control, trazabilidad ni coste.</p>
        </div>
        <div class="card searchable" data-type="summary">
          <span class="pill">problema 1</span>
          <h3>Arranque automatizado</h3>
          <p>Template Registry, Templates-as-Code, scaffold, rules, skills, docs, GitHub config, owners y métricas.</p>
        </div>
        <div class="card searchable" data-type="summary">
          <span class="pill">problema 2</span>
          <h3>Colaboración multiagente</h3>
          <p>Plan-first, runtime adapters, workspace pointers-only, run record mínimo, drift policy, integration queue y modos orquestado/observado.</p>
        </div>
        <div class="card searchable" data-type="summary">
          <span class="pill">problema 3</span>
          <h3>Coste por tokens</h3>
          <p>Token Ledger, Budget Guard, confidence_level, coste macro/estimado/imputado/medido y cierre contable mensual.</p>
        </div>
        <div class="card searchable" data-type="summary">
          <span class="pill">defensa</span>
          <h3>Frase dura</h3>
          <p>GitHub guarda artefactos versionables; la DB/Object Store guarda operación viva.</p>
        </div>
        <div class="card searchable" data-type="summary">
          <span class="pill">límite</span>
          <h3>Adapters</h3>
          <p>Encapsulan capacidades, pero no las inventan. Si no hay headless/usage/export, se degrada a modo observado.</p>
        </div>
      </div>
    </section>

    <section id="diagrams" class="tab">
      <h2 class="section-title">Diagramas</h2>

      <div class="diagram">
        <h3>Mapa maestro</h3>
        <div class="mermaid">{master_mermaid}</div>
      </div>

      <div class="diagram">
        <h3>Flujo operativo</h3>
        <div class="mermaid">{flow_mermaid}</div>
      </div>

      <div class="diagram">
        <h3>GitHub vs DB/Object Store</h3>
        <div class="mermaid">{github_db_mermaid}</div>
      </div>
    </section>

    <section id="decisions" class="tab">
      <h2 class="section-title">Decisiones arquitectónicas</h2>
      <div id="decisionsGrid" class="grid"></div>
    </section>

    <section id="risks" class="tab">
      <h2 class="section-title">Riesgos y mitigaciones</h2>
      <div id="risksGrid" class="grid"></div>
    </section>

    <section id="questions" class="tab">
      <h2 class="section-title">Preguntas de defensa</h2>
      <div id="questionsGrid" class="grid"></div>
    </section>

    <section id="flashcards" class="tab">
      <h2 class="section-title">Modo repaso</h2>
      <div class="card flashcard">
        <div>
          <span class="pill question">flashcard</span>
          <h3 id="flashQuestion">Pulsa “Nueva pregunta”.</h3>
          <div id="flashAnswer" class="flash-answer"></div>
        </div>
        <div>
          <button class="btn" onclick="newFlashcard()">Nueva pregunta</button>
          <button class="btn secondary" onclick="toggleAnswer()">Mostrar/ocultar respuesta</button>
        </div>
      </div>
    </section>

    <section id="docs" class="tab">
      <h2 class="section-title">Documentos completos</h2>
      <div class="grid">
        {docs_html}
      </div>
    </section>

    <p class="footer-note">Generado desde docs/ y data/. Si cambias contenido, vuelve a ejecutar scripts/build_study_html.py.</p>
  </main>

  <script>
    const decisions = {safe_json(decisions)};
    const risks = {safe_json(risks)};
    const questions = {safe_json(questions)};
    const roadmap = {safe_json(roadmap)};

    mermaid.initialize({{
      startOnLoad: true,
      theme: "default",
      securityLevel: "loose"
    }});

    function escapeHtml(value) {{
      return String(value ?? "")
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
    }}

    function renderDecisions() {{
      const grid = document.getElementById("decisionsGrid");
      grid.innerHTML = decisions.map(item => `
        <article class="card searchable" data-type="decision" data-title="${{escapeHtml(item.id)}} ${{escapeHtml(item.decision)}} ${{escapeHtml(item.category)}} ${{escapeHtml(item.why)}} ${{escapeHtml(item.defense_line)}}">
          <div class="card-header">
            <span class="pill decision">${{escapeHtml(item.id)}}</span>
            <h3>${{escapeHtml(item.decision)}}</h3>
          </div>
          <p><strong>Categoría:</strong> ${{escapeHtml(item.category || "-")}}</p>
          <p><strong>Por qué:</strong> ${{escapeHtml(item.why || "")}}</p>
          <p><strong>Línea de defensa:</strong> ${{escapeHtml(item.defense_line || "")}}</p>
          <details>
            <summary>Ver alternativa, riesgo y mitigación</summary>
            <p><strong>Alternativa:</strong> ${{escapeHtml(item.alternative || "")}}</p>
            <p><strong>Por qué no:</strong> ${{escapeHtml(item.why_not || "")}}</p>
            <p><strong>Riesgo:</strong> ${{escapeHtml(item.risk || "")}}</p>
            <p><strong>Mitigación:</strong> ${{escapeHtml(item.mitigation || "")}}</p>
          </details>
        </article>
      `).join("");
    }}

    function renderRisks() {{
      const grid = document.getElementById("risksGrid");
      grid.innerHTML = risks.map(item => `
        <article class="card searchable" data-type="risk" data-title="${{escapeHtml(item.id)}} ${{escapeHtml(item.risk)}} ${{escapeHtml(item.impact)}} ${{escapeHtml(item.mitigation)}} ${{escapeHtml(item.defense_line)}}">
          <div class="card-header">
            <span class="pill risk">${{escapeHtml(item.id)}}</span>
            <h3>${{escapeHtml(item.risk)}}</h3>
          </div>
          <p><strong>Impacto:</strong> ${{escapeHtml(item.impact || "")}}</p>
          <p><strong>Por qué importa:</strong> ${{escapeHtml(item.why_it_matters || "")}}</p>
          <p><strong>Mitigación:</strong> ${{escapeHtml(item.mitigation || "")}}</p>
          <p><strong>Línea de defensa:</strong> ${{escapeHtml(item.defense_line || "")}}</p>
        </article>
      `).join("");
    }}

    function renderQuestions() {{
      const grid = document.getElementById("questionsGrid");
      grid.innerHTML = questions.map(item => `
        <article class="card searchable" data-type="question" data-title="${{escapeHtml(item.id)}} ${{escapeHtml(item.question)}} ${{escapeHtml(item.answer)}} ${{escapeHtml(item.key_message)}}">
          <div class="card-header">
            <span class="pill question">${{escapeHtml(item.id)}}</span>
            <h3>${{escapeHtml(item.question)}}</h3>
          </div>
          <p>${{escapeHtml(item.answer || "")}}</p>
          <p><strong>Mensaje clave:</strong> ${{escapeHtml(item.key_message || "")}}</p>
        </article>
      `).join("");
    }}

    function setTab(tabId) {{
      document.querySelectorAll("nav button").forEach(btn => {{
        btn.classList.toggle("active", btn.dataset.tab === tabId);
      }});
      document.querySelectorAll(".tab").forEach(tab => {{
        tab.classList.toggle("active", tab.id === tabId);
      }});
      window.scrollTo({{ top: 0, behavior: "smooth" }});
    }}

    document.querySelectorAll("nav button").forEach(btn => {{
      btn.addEventListener("click", () => setTab(btn.dataset.tab));
    }});

    function applySearch() {{
      const q = document.getElementById("search").value.trim().toLowerCase();
      const cards = document.querySelectorAll(".searchable");

      cards.forEach(card => {{
        const haystack = (card.dataset.title + " " + card.innerText).toLowerCase();
        card.classList.toggle("hidden", q && !haystack.includes(q));
      }});
    }}

    function clearSearch() {{
      document.getElementById("search").value = "";
      applySearch();
    }}

    document.getElementById("search").addEventListener("input", applySearch);

    function newFlashcard() {{
      if (!questions.length) return;
      const item = questions[Math.floor(Math.random() * questions.length)];
      document.getElementById("flashQuestion").innerText = item.question;
      const answer = `
        <p>${{escapeHtml(item.answer || "")}}</p>
        <p><strong>Mensaje clave:</strong> ${{escapeHtml(item.key_message || "")}}</p>
      `;
      const answerBox = document.getElementById("flashAnswer");
      answerBox.innerHTML = answer;
      answerBox.classList.remove("visible");
    }}

    function toggleAnswer() {{
      document.getElementById("flashAnswer").classList.toggle("visible");
    }}

    renderDecisions();
    renderRisks();
    renderQuestions();
  </script>
</body>
</html>
"""

    return html_page


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(build_html(), encoding="utf-8")
    print(f"Generado: {OUT_FILE}")


if __name__ == "__main__":
    main()
