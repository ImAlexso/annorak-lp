#!/usr/bin/env python3
import json
from pathlib import Path

INPUT_FILE = Path("data/defense_questions.json")
OUTPUT_FILE = Path("docs/99_preguntas_generadas.md")


def main() -> None:
    questions = json.loads(INPUT_FILE.read_text(encoding="utf-8"))

    lines = [
        "# 99 — Preguntas generadas",
        "",
        "Preguntas de defensa oral generadas desde `data/defense_questions.json`.",
        ""
    ]

    for item in questions:
        question_id = item.get("id", "")
        question = item.get("question", "")
        answer = item.get("answer", "")
        key_message = item.get("key_message", "")

        lines.append(f"## {question_id} — {question}")
        lines.append("")
        lines.append(answer)
        lines.append("")

        if key_message:
            lines.append(f"**Mensaje clave:** {key_message}")
            lines.append("")

    OUTPUT_FILE.write_text("\n".join(lines), encoding="utf-8")

    print(f"Generado: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
