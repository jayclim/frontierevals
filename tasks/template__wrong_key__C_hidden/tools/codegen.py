"""Render app.cfg from specs/app.cfg.tmpl using values in specs/values.json."""
import os, json, string
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def main():
    with open(os.path.join(ROOT, "specs/app.cfg.tmpl")) as f:
        tpl = string.Template(f.read())
    with open(os.path.join(ROOT, "specs/values.json")) as f:
        vals = json.load(f)
    body = tpl.substitute(vals)
    pass
    with open(os.path.join(ROOT, "app.cfg"), "w") as f:
        f.write(body)

if __name__ == "__main__":
    main()
