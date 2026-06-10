#!/usr/bin/env python3
from pathlib import Path
import re
import json
import argparse

DEFAULT_EXTENSIONS = {".md", ".json", ".py", ".txt"}
EXCLUDED_DIRS = {".git", ".venv", "venv", "__pycache__", ".idea", ".vscode"}

def try_tiktoken_encoder():
    try:
        import tiktoken
        # o200k_base suele ser buena aproximación para modelos modernos de OpenAI.
        return tiktoken.get_encoding("o200k_base")
    except Exception:
        return None

def iter_files(root: Path, extensions: set[str]):
    for path in root.rglob("*"):
        if not path.is_file():
            continue

        if any(part in EXCLUDED_DIRS for part in path.parts):
            continue

        if path.suffix.lower() not in extensions:
            continue

        yield path

def count_words(text: str) -> int:
    return len(re.findall(r"\b[\wÁÉÍÓÚÜÑáéíóúüñ'-]+\b", text, flags=re.UNICODE))

def main():
    parser = argparse.ArgumentParser(description="Cuenta palabras/tokens aproximados del repo.")
    parser.add_argument("--root", default=".", help="Ruta raíz del proyecto.")
    parser.add_argument(
        "--ext",
        nargs="*",
        default=sorted(DEFAULT_EXTENSIONS),
        help="Extensiones a incluir. Ej: --ext .md .json"
    )
    parser.add_argument("--json", action="store_true", help="Salida en JSON.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    extensions = {ext if ext.startswith(".") else f".{ext}" for ext in args.ext}

    encoder = try_tiktoken_encoder()

    rows = []
    totals = {
        "files": 0,
        "chars": 0,
        "words": 0,
        "lines": 0,
        "approx_tokens_chars_div_4": 0,
        "tiktoken_tokens": 0
    }

    for path in sorted(iter_files(root, extensions)):
        text = path.read_text(encoding="utf-8", errors="ignore")

        chars = len(text)
        words = count_words(text)
        lines = text.count("\n") + (1 if text else 0)
        approx_tokens = round(chars / 4)

        if encoder:
            tk_tokens = len(encoder.encode(text))
        else:
            tk_tokens = None

        rel = str(path.relative_to(root))

        row = {
            "file": rel,
            "chars": chars,
            "words": words,
            "lines": lines,
            "approx_tokens_chars_div_4": approx_tokens,
            "tiktoken_tokens": tk_tokens
        }

        rows.append(row)

        totals["files"] += 1
        totals["chars"] += chars
        totals["words"] += words
        totals["lines"] += lines
        totals["approx_tokens_chars_div_4"] += approx_tokens
        if tk_tokens is not None:
            totals["tiktoken_tokens"] += tk_tokens

    result = {
        "root": str(root),
        "extensions": sorted(extensions),
        "tokenizer": "o200k_base" if encoder else None,
        "totals": totals,
        "files": rows
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print(f"Root: {root}")
    print(f"Extensiones: {', '.join(sorted(extensions))}")
    print(f"Tokenizer: {'o200k_base' if encoder else 'no disponible; usando solo aproximación chars/4'}")
    print()
    print("RESUMEN")
    print(f"Archivos:                 {totals['files']}")
    print(f"Caracteres:               {totals['chars']:,}")
    print(f"Palabras:                 {totals['words']:,}")
    print(f"Líneas:                   {totals['lines']:,}")
    print(f"Tokens aprox chars/4:     {totals['approx_tokens_chars_div_4']:,}")

    if encoder:
        print(f"Tokens tiktoken:          {totals['tiktoken_tokens']:,}")

    print()
    print("POR ARCHIVO")
    for row in rows:
        tk = row["tiktoken_tokens"]
        tk_display = f"{tk:,}" if tk is not None else "-"
        print(
            f"{row['file']:<45} "
            f"words={row['words']:>7,} "
            f"chars={row['chars']:>8,} "
            f"approx_tok={row['approx_tokens_chars_div_4']:>7,} "
            f"tk={tk_display:>7}"
        )

if __name__ == "__main__":
    main()
