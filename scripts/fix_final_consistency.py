#!/usr/bin/env python3
from pathlib import Path
import shutil
from datetime import datetime

BACKUP_DIR = Path(".backups") / f"final_consistency_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

TARGETS = [
    Path("docs/01_propuesta_completa.md"),
    Path("docs/03_preguntas_y_respuestas.md"),
    Path("docs/04_limites_y_tradeoffs.md"),
]

def backup():
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    for src in TARGETS:
        if src.exists():
            dst = BACKUP_DIR / src
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    print(f"Backup creado en: {BACKUP_DIR}")

def normalize_workspace_lines(text: str) -> str:
    lines = text.splitlines()
    out = []
    previous_pointer = False

    for line in lines:
        stripped = line.strip()

        if stripped in {"run-records/", "run-records", "sessions-summary/", "sessions-summary", "integration-notes/", "integration-notes"}:
            if stripped.startswith("run-records"):
                indent = line[:len(line) - len(line.lstrip())]
                if not previous_pointer:
                    out.append(f"{indent}pointers/")
                    previous_pointer = True
            # sessions-summary e integration-notes se eliminan
            continue

        if stripped == "pointers/":
            if previous_pointer:
                continue
            previous_pointer = True
            out.append(line)
            continue

        previous_pointer = False
        out.append(line)

    return "\n".join(out) + "\n"

def fix_01():
    path = Path("docs/01_propuesta_completa.md")
    text = path.read_text(encoding="utf-8")

    text = normalize_workspace_lines(text)

    # Alinea terminología donde pueda quedar ambiguo.
    text = text.replace(
        "run records crudos",
        "run records crudos"
    )
    text = text.replace(
        "Se persiste estado reconstruible mediante summary/punteros en GitHub y detalle operativo en DB/Object Store:",
        "Se persiste estado reconstruible mediante summaries/punteros en GitHub y detalle operativo en DB/Object Store:"
    )
    text = text.replace(
        "run record summaries/pointers",
        "run summaries/pointers"
    )

    path.write_text(text, encoding="utf-8")
    print("OK docs/01_propuesta_completa.md")

def fix_03():
    path = Path("docs/03_preguntas_y_respuestas.md")
    text = path.read_text(encoding="utf-8")

    # Actualiza listas antiguas de confidence_level.
    old = """Tipos de medición:

- estimated
- billing_correlated
- runtime_measured
- gateway_measured"""
    new = """Tipos de medición:

- estimated
- imputed
- billing_correlated
- runtime_measured
- gateway_measured"""

    text = text.replace(old, new)

    old2 = """Valores:

- estimated
- billing_correlated
- runtime_measured
- gateway_measured"""
    new2 = """Valores:

- estimated
- imputed
- billing_correlated
- runtime_measured
- gateway_measured"""

    text = text.replace(old2, new2)

    # Añade matiz si no existe.
    marker = "billing_correlated no es lo mismo que runtime_measured"
    if marker not in text:
        addition = """

## 36. ¿Billing correlated es lo mismo que runtime measured?

No.

billing_correlated significa que cruzo la información de facturación o analytics disponible con usuarios, periodos, modelos o metadatos internos.

runtime_measured significa que el runtime o gateway entrega usage real asociado a una ejecución concreta.

billing_correlated es mejor que una estimación pura, pero no debe presentarse como medición exacta por run.

**Mensaje clave:** No presento coste correlacionado o imputado como si fuera coste medido.
"""
        text = text.rstrip() + "\n\n" + addition.strip() + "\n"

    path.write_text(text, encoding="utf-8")
    print("OK docs/03_preguntas_y_respuestas.md")

def fix_04():
    path = Path("docs/04_limites_y_tradeoffs.md")
    text = path.read_text(encoding="utf-8")
    text = normalize_workspace_lines(text)

    old = """Valores:

- estimated
- billing_correlated
- runtime_measured
- gateway_measured"""
    new = """Valores:

- estimated
- imputed
- billing_correlated
- runtime_measured
- gateway_measured"""

    text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")
    print("OK docs/04_limites_y_tradeoffs.md")

def main():
    backup()
    fix_01()
    fix_03()
    fix_04()
    print("Fix final aplicado.")

if __name__ == "__main__":
    main()
