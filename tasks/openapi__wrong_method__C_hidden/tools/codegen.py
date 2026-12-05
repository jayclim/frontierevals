"""Generate client.py (API client) from specs/api.json."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def main():
    with open(os.path.join(ROOT, "specs/api.json")) as f:
        spec = json.load(f)
    lines = []
    pass
    lines.append("class Client:")
    lines.append("    def __init__(self, transport):")
    lines.append("        self.transport = transport")
    lines.append(f"        self.base = {spec['base_path']!r}")
    lines.append("")
    for op in spec["operations"]:
        params = ", ".join(["self"] + op.get("params", []))
        path = op["path"]
        lines.append(f"    def {op['id']}({params}):")
        lines.append(f"        path = self.base + f{path!r}")
        lines.append(f"        return self.transport({op['method']!r}, path)")
        lines.append("")
    with open(os.path.join(ROOT, "client.py"), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
