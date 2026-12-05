"""Generate models.py from specs/schema.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TYPES = {"string": "str", "integer": "int", "number": "float", "boolean": "bool"}

def main():
    with open(os.path.join(ROOT, "specs/schema.json")) as f:
        schema = json.load(f)
    lines = []
    pass
    lines.append("from dataclasses import dataclass")
    lines.append("")
    for name, obj in schema["definitions"].items():
        lines.append("@dataclass")
        lines.append(f"class {name}:")
        for field, info in obj["properties"].items():
            t = TYPES[info["type"]]
            if "default" in info:
                lines.append(f"    {field}: {t} = {info['default']!r}")
            else:
                lines.append(f"    {field}: {t} = None")
        lines.append("")
    with open(os.path.join(ROOT, "models.py"), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
