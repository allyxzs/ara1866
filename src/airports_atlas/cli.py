"""CLI: demo | plan <file> | grafico [path] | serve | --version [--lang en|pt|es]"""
import json, sys
from .core import DATASET, analyze, chart_svg, demo
from .server import serve

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cleaned, skip = [], False
    for x in args:
        if skip: skip = False; continue
        if x == "--lang": skip = True; continue
        cleaned.append(x)
    cmd = cleaned[0] if cleaned else "demo"
    if cmd in ("--version", "version"):
        print("ara1866 1.0.0")
    elif cmd == "demo":
        print(json.dumps(demo(), ensure_ascii=False, indent=2))
    elif cmd in ("plan", "explore"):
        if len(cleaned) < 2:
            print("usage: ara1866 plan exemplo/dados.json", file=sys.stderr); return 2
        with open(cleaned[1], encoding="utf-8") as f:
            data = json.load(f)
        items = data.get("items") or DATASET
        print(json.dumps(analyze(items, float(data.get("threshold", 0)),
                                 str(data.get("kind", "all"))), ensure_ascii=False, indent=2))
    elif cmd == "grafico":
        if len(cleaned) > 1:
            with open(cleaned[1], "w", encoding="utf-8", newline="\n") as f:
                f.write(chart_svg())
        else:
            sys.stdout.write(chart_svg())
    elif cmd == "serve":
        serve()
    else:
        print("commands: demo | plan <file> | grafico [path] | serve | --version", file=sys.stderr)
        return 2
    return 0
