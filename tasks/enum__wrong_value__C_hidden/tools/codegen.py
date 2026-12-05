"""Generate constants.py from specs/enums.yaml."""
import os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def main():
    with open(os.path.join(ROOT, "specs/enums.yaml")) as f:
        spec = yaml.safe_load(f)
    lines = []
    pass
    for enum_name, values in spec["enums"].items():
        names = []
        for v in values:
            const = f"{enum_name.upper()}_{v['name'].upper()}"
            names.append(const)
            lines.append(f"{const} = {v['value']!r}")
        lines.append(f"{enum_name.upper()}_ALL = ({', '.join(names)},)")
        lines.append("")
    with open(os.path.join(ROOT, "constants.py"), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
