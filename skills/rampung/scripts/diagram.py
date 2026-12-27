"""Render a diagram source with whatever renderer is installed. Nothing is sent online.

python diagram.py --tools                          which renderers are available
python diagram.py erd.mmd                          writes erd.png beside the source
python diagram.py erd.mmd --format svg --print     plain theme for black and white
python diagram.py erd.mmd -- -p puppeteer.json     extra options for the renderer

Mermaid (.mmd), Graphviz (.dot, .gv), PlantUML (.puml), D2 (.d2).
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

INSTALL = {
    "mmdc": "npm install -g @mermaid-js/mermaid-cli (also downloads a browser)",
    "dot": "Graphviz, from https://graphviz.org/download",
    "plantuml": "PlantUML, needs Java, from https://plantuml.com/download",
    "d2": "D2, from https://d2lang.com",
}
KINDS = {".mmd": "mmdc", ".mermaid": "mmdc", ".dot": "dot", ".gv": "dot", ".puml": "plantuml", ".plantuml": "plantuml", ".d2": "d2"}


def locate(tool):
    local = Path("node_modules/.bin")
    return shutil.which(tool, path=str(local.resolve())) or shutil.which(tool)


def command(tool, program, source, target, plain):
    kind = target.suffix[1:]
    if tool == "mmdc":
        size = ["-s", "2"] if kind == "png" else []
        return [program, "-i", str(source), "-o", str(target), "-b", "white", *size, *(["-t", "neutral"] if plain else [])]
    if tool == "dot":
        return [program, f"-T{kind}", *(["-Gdpi=192"] if kind == "png" else []), str(source), "-o", str(target)]
    if tool == "plantuml":
        return [program, f"-t{kind}", *(["-Smonochrome=true"] if plain else []), "-o", str(target.parent.resolve()), str(source)]
    return [program, *(["--theme=1"] if plain else []), str(source), str(target)]


def main():
    argv = sys.argv[1:]
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    argv = argv[:argv.index("--")] if "--" in argv else argv
    parser = argparse.ArgumentParser(description="Render a diagram source locally.")
    parser.add_argument("source", nargs="?")
    parser.add_argument("--format", choices=["png", "svg", "pdf"], default="png")
    parser.add_argument("--print", dest="plain", action="store_true", help="plain theme for black and white")
    parser.add_argument("--tools", action="store_true", help="list renderers and stop")
    args = parser.parse_args(argv)

    if args.tools:
        for tool, how in INSTALL.items():
            print(f"{tool}: {locate(tool) or 'not installed. Ask first, then: ' + how}")
        return
    if not args.source:
        parser.error("give a source file, or use --tools")

    source = Path(args.source)
    if not source.is_file():
        sys.exit(f"File not found: {source}")
    tool = KINDS.get(source.suffix.lower())
    if not tool:
        sys.exit("Supported: " + ", ".join(sorted(KINDS)))
    program = locate(tool)
    if not program:
        sys.exit(f"{tool} is not installed. Ask the user first, then: {INSTALL[tool]}")

    target = source.with_suffix(f".{args.format}")
    before = target.stat().st_mtime_ns if target.exists() else None
    done = subprocess.run([*command(tool, program, source, target, args.plain), *extra],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    fresh = target.exists() and target.stat().st_mtime_ns != before
    if done.returncode or not fresh:
        lines = [line for line in (done.stderr + done.stdout).splitlines() if line.strip() and not line.lstrip().startswith("at ")]
        if any("No diagram type detected" in line for line in lines):
            sys.exit("This Mermaid does not know that diagram type. It is probably an older version.\n"
                     "Update it with the user's permission, or use the fallback in references/diagrams.md, section 3.")
        sys.exit("Render failed:\n" + "\n".join(lines[:15]))
    print(f"Wrote {target}. Open it and look before using it.")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
