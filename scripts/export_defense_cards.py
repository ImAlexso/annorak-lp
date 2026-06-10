#!/usr/bin/env python3
import json
from pathlib import Path

DECISIONS_FILE = Path("data/decisions.json")
RISKS_FILE = Path("data/risks.json")
ROADMAP_FILE = Path("data/roadmap.json")
OUTPUT_FILE = Path("docs/98_defense_cards.md")


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    decisions = load_json(DECISIONS_FILE)
    risks = load_json(RISKS_FILE)
    roadmap = load_json(ROADMAP_FILE)

    lines = [
        "# 98 — Defense Cards",
        "",
        "Tarjetas rápidas para repasar decisiones, riesgos, mitigaciones y roadmap.",
        "",
        "# Decisiones arquitectónicas",
        ""
    ]

    for item in decisions:
        lines.append(f"## {item.get('id', '')} — {item.get('decision', '')}")
        lines.append("")
        lines.append(f"**Por qué:** {item.get('why', '')}")
        lines.append("")
        lines.append(f"**Alternativa descartada:** {item.get('alternative', '')}")
        lines.append("")
        lines.append(f"**Por qué no:** {item.get('why_not', '')}")
        lines.append("")
        lines.append(f"**Línea de defensa:** {item.get('defense_line', '')}")
        lines.append("")

    lines.append("# Riesgos")
    lines.append("")

    for item in risks:
        lines.append(f"## {item.get('id', '')} — {item.get('risk', '')}")
        lines.append("")
        lines.append(f"**Impacto:** {item.get('impact', '')}")
        lines.append("")
        lines.append(f"**Por qué importa:** {item.get('why_it_matters', '')}")
        lines.append("")
        lines.append(f"**Mitigación:** {item.get('mitigation', '')}")
        lines.append("")
        lines.append(f"**Línea de defensa:** {item.get('defense_line', '')}")
        lines.append("")

    lines.append("# Roadmap")
    lines.append("")

    for phase in roadmap:
        lines.append(f"## {phase.get('phase', '')}")
        lines.append("")
        lines.append(f"**Objetivo:** {phase.get('goal', '')}")
        lines.append("")
        lines.append("**Acciones:**")
        lines.append("")

        for action in phase.get("items", []):
            lines.append(f"- {action}")

        lines.append("")
        lines.append("**Criterios de éxito:**")
        lines.append("")

        for criterion in phase.get("success_criteria", []):
            lines.append(f"- {criterion}")

        lines.append("")
        lines.append(f"**Riesgo principal:** {phase.get('main_risk', '')}")
        lines.append("")
        lines.append(f"**Mitigación:** {phase.get('mitigation', '')}")
        lines.append("")

    OUTPUT_FILE.write_text("\n".join(lines), encoding="utf-8")

    print(f"Generado: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
