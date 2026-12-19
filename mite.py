
import ast
import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


VERSION = "0.1.0"

MITE_ROOT = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Mite"
LIBRARIES_DIR = MITE_ROOT / "Libraries"


def load_library(filename):
    """Load and inspect an .mlb file."""
    path = (LIBRARIES_DIR / filename).resolve()

    # Prevent library paths from escaping the Libraries directory.
    if not path.is_relative_to(LIBRARIES_DIR.resolve()):
        raise ValueError("Invalid library path.")

    if not path.is_file():
        raise FileNotFoundError(f"Library not found: {path}")

    content = path.read_text(encoding="utf-8")

    print(f"[MITE] Loaded library: {path.name}")

    # Read the referenced library filename, if present.
    match = re.search(
        r'NameFile\s*\(\s*(["\'])(.*?)\1\s*\)',
        content,
        re.IGNORECASE
    )

    if match:
        referenced = match.group(2)
        referenced_path = (LIBRARIES_DIR / referenced).resolve()

        if not referenced_path.is_relative_to(LIBRARIES_DIR.resolve()):
            raise ValueError("Invalid referenced library path.")

        if referenced_path.is_file():
            print(f"[MITE] Found referenced file: {referenced}")
        else:
            print(f"[MITE] Referenced file missing: {referenced}")


def translate(source):
    """Translate supported Mite commands into Python."""
    python_lines = []

    for line_number, line in enumerate(source.splitlines(), start=1):
        stripped = line.strip()

        if not stripped or stripped.startswith("#"):
            continue

        # Mite program metadata
        if re.match(r"^described\s*\(", stripped, re.IGNORECASE):
            continue

        # Load command library
        library_match = re.fullmatch(
            r'ForCommands\s*\(\s*(["\'])(.*?)\1\s*\)',
            stripped,
            re.IGNORECASE
        )

        if library_match:
            load_library(library_match.group(2))
            continue

        # Built-in Print command
        command_match = re.fullmatch(
            r"Print\s*\((.*)\)",
            stripped,
            re.IGNORECASE
        )

        if command_match:
            argument = command_match.group(1)

            try:
                value = ast.literal_eval(argument)
            except (ValueError, SyntaxError):
                raise SyntaxError(
                    f"Invalid Print argument on line {line_number}"
                )

            if not isinstance(value, (str, int, float, bool)):
                raise SyntaxError(
                    f"Unsupported Print value on line {line_number}"
                )

            python_lines.append(f"print({value!r})")
            continue

        raise SyntaxError(
            f"Unknown Mite command on line {line_number}: {stripped}"
        )

    return "\n".join(python_lines)


def run_mite_file(file_path):
    file_path = Path(file_path).resolve()

    if not file_path.is_file():
        print(f"[MITE ERROR] File not found: {file_path}")
        return 1

    if file_path.suffix.lower() != ".mll":
        print("[MITE ERROR] Mite programs must use .mll")
        return 1

    try:
        source = file_path.read_text(encoding="utf-8")

        print(f"[MITE] Mite v{VERSION}")
        print(f"[MITE] Running: {file_path.name}")

        python_code = translate(source)

        # Create a randomly named temporary Python file.
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            prefix="mite_",
            encoding="utf-8",
            delete=False
        ) as temp_file:
            temp_file.write(python_code)
            temp_path = Path(temp_file.name)

        try:
            result = subprocess.run(
                [sys.executable, str(temp_path)],
                cwd=str(file_path.parent),
                check=False
            )
            return result.returncode
        finally:
            temp_path.unlink(missing_ok=True)

    except Exception as error:
        print(f"[MITE ERROR] {error}")
        return 1


def main():
    parser = argparse.ArgumentParser(
        description="Mite Programming Language"
    )
    parser.add_argument("file", nargs="?")
    parser.add_argument("--version", action="version", version=VERSION)

    args = parser.parse_args()

    if not args.file:
        print(f"Mite v{VERSION}")
        print("Usage: python Mite.py your_program.mll")
        return

    raise SystemExit(run_mite_file(args.file))


if __name__ == "__main__":
    main()
