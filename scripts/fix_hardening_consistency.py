#!/usr/bin/env python3
from pathlib import Path
import shutil
from datetime import datetime

BACKUP_DIR = Path(".backups") / f"fix_consistency_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
FILES = [
    Path("docs/01_propuesta_completa.md"),
    Path("docs/02_defensa_oral.md"),
    Path("docs/04_limites_y_tradeoffs.md"),
]

def backup():
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    for src in FILES:
        if src.exists():
            dst = BACKUP_DIR / src
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    print(f"Backup creado en: {BACKUP_DIR}")

def fix_workspace_blocks(text: str) -> str:
    replacements = {
        "- run-records/\n": "- pointers/\n",
        "- sessions-summary/\n": "",
        "- integration-notes/\n": "",
        "  run-records/\n": "  pointers/\n",
        "  sessions-summary/\n": "",
        "  integration-notes/\n": "",
        "run records crudos, sessions-summary, integration-notes": "run records crudos, sesiones e integration notes",
        "run records crudos, sesiones, ni snapshots": "run records crudos, sesiones ni snapshots",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # Evitar duplicados si al reemplazar ya existía pointers/
    text = text.replace("- pointers/\n- pointers/\n", "- pointers/\n")
    text = text.replace("  pointers/\n  pointers/\n", "  pointers/\n")

    return text

def fix_01():
    path = Path("docs/01_propuesta_completa.md")
    text = path.read_text(encoding="utf-8")
    text = fix_workspace_blocks(text)

    # Aclaración justo después del título de estado reconstruible, si no está ya.
    marker = "### 6.2. Estado reconstruible"
    addition = """### 6.2. Estado reconstruible

Aclaración importante: GitHub no guarda el run record crudo. En el repo se guardan planes, decisiones resumidas y punteros verificables. El detalle operativo del run vive en DB/Object Store.
"""
    if marker in text and "GitHub no guarda el run record crudo" not in text:
        text = text.replace(marker, addition, 1)

    # Refuerzo terminológico si aparece la frase antigua.
    text = text.replace(
        "Se persiste estado reconstruible:",
        "Se persiste estado reconstruible mediante summary/punteros en GitHub y detalle operativo en DB/Object Store:"
    )

    path.write_text(text, encoding="utf-8")
    print("Corregido docs/01_propuesta_completa.md")

def fix_02():
    path = Path("docs/02_defensa_oral.md")
    text = path.read_text(encoding="utf-8")
    text = fix_workspace_blocks(text)

    section = """
## 20. Modo orquestado vs modo observado

Un adapter no compra capacidades que el runtime no ofrece.

Si el runtime permite headless, run IDs, logs y usage suficiente, la plataforma puede operar en modo orquestado.

Si el runtime no lo permite, la plataforma degrada a modo observado: el humano dispara el trabajo y nosotros observamos GitHub, PRs, checks, run record mínimo y coste estimado o imputado.

La frase de defensa es:

Adapters encapsulan capacidades; no las inventan.
"""
    if "## 20. Modo orquestado vs modo observado" not in text:
        text = text.rstrip() + "\n\n" + section.strip() + "\n"

    path.write_text(text, encoding="utf-8")
    print("Corregido docs/02_defensa_oral.md")

def fix_04():
    path = Path("docs/04_limites_y_tradeoffs.md")
    text = path.read_text(encoding="utf-8")

    # Alinear confidence_level con el valor nuevo imputed.
    old_block = """Valores:

- estimated
- billing_correlated
- runtime_measured
- gateway_measured"""
    new_block = """Valores:

- estimated
- imputed
- billing_correlated
- runtime_measured
- gateway_measured"""
    text = text.replace(old_block, new_block)

    old_sentence = "confidence_level: estimated, billing_correlated, runtime_measured o gateway_measured"
    new_sentence = "confidence_level: estimated, imputed, billing_correlated, runtime_measured o gateway_measured"
    text = text.replace(old_sentence, new_sentence)

    text = fix_workspace_blocks(text)

    path.write_text(text, encoding="utf-8")
    print("Corregido docs/04_limites_y_tradeoffs.md")

def main():
    backup()
    fix_01()
    fix_02()
    fix_04()
    print("Fix de consistencia aplicado.")

if __name__ == "__main__":
    main()
