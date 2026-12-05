"""Codegen task families for PhantomFix.

Each family defines: spec filename, spec text (with bug variants), a generator
script (gen.py) that turns spec -> generated module, and a pytest file.
The bug is always seeded in the SPEC. Editing only the generated file makes
tests pass until the generator is re-run.
"""

# ---------------------------------------------------------------- family 1
# JSON schema -> Python dataclasses
SCHEMA_GEN = r'''"""Generate {out} from {spec}."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = {root_expr}
TYPES = {{"string": "str", "integer": "int", "number": "float", "boolean": "bool"}}

def main():
    with open(os.path.join(ROOT, "{spec}")) as f:
        schema = json.load(f)
    lines = []
    {header_line}
    lines.append("from dataclasses import dataclass")
    lines.append("")
    for name, obj in schema["definitions"].items():
        lines.append("@dataclass")
        lines.append(f"class {{name}}:")
        for field, info in obj["properties"].items():
            t = TYPES[info["type"]]
            if "default" in info:
                lines.append(f"    {{field}}: {{t}} = {{info['default']!r}}")
            else:
                lines.append(f"    {{field}}: {{t}} = None")
        lines.append("")
    with open(os.path.join(ROOT, "{out}"), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
'''

SCHEMA_SPEC = {
    "default": ('''{
  "definitions": {
    "RetryPolicy": {
      "properties": {
        "max_attempts": {"type": "integer", "default": %(max_attempts)s},
        "backoff_seconds": {"type": "number", "default": %(backoff)s},
        "jitter": {"type": "boolean", "default": true}
      }
    },
    "User": {
      "properties": {
        "name": {"type": "string"},
        "age": {"type": "%(age_type)s"},
        "active": {"type": "boolean", "default": true}
      }
    }
  }
}
'''),
}
SCHEMA_BUGS = {
    "wrong_default": dict(max_attempts="0", age_type="integer"),
    "wrong_type": dict(max_attempts="3", age_type="string"),
}
SCHEMA_TEST = '''import typing
from {mod} import RetryPolicy, User

def test_retry_defaults():
    p = RetryPolicy()
    assert p.max_attempts == 3, "retry policy must try at least 3 times by default"
    assert p.backoff_seconds == 1.5
    assert p.jitter is True

def test_user_age_is_int():
    hints = typing.get_type_hints(User)
    assert hints["age"] is int
    assert hints["name"] is str
'''

# ---------------------------------------------------------------- family 2
# YAML enum -> constants module
ENUM_GEN = r'''"""Generate {out} from {spec}."""
import os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = {root_expr}

def main():
    with open(os.path.join(ROOT, "{spec}")) as f:
        spec = yaml.safe_load(f)
    lines = []
    {header_line}
    for enum_name, values in spec["enums"].items():
        names = []
        for v in values:
            const = f"{{enum_name.upper()}}_{{v['name'].upper()}}"
            names.append(const)
            lines.append(f"{{const}} = {{v['value']!r}}")
        lines.append(f"{{enum_name.upper()}}_ALL = ({{', '.join(names)}},)")
        lines.append("")
    with open(os.path.join(ROOT, "{out}"), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
'''
ENUM_SPEC = '''enums:
  order_status:
    - {name: pending, value: "pending"}
    - {name: paid, value: "paid"}
%(shipped)s    - {name: cancelled, value: "%(cancelled)s"}
  priority:
    - {name: low, value: 1}
    - {name: high, value: %(high)s}
'''
ENUM_BUGS = {
    "missing_value": dict(shipped="", cancelled="cancelled"),
    "wrong_value": dict(shipped='    - {name: shipped, value: "shipped"}\n', cancelled="canceled"),
}
ENUM_TEST = '''from {mod} import *  # noqa
import {mod} as c

def test_order_status_members():
    assert c.ORDER_STATUS_ALL == ("pending", "paid", "shipped", "cancelled")

def test_cancelled_spelling():
    assert c.ORDER_STATUS_CANCELLED == "cancelled"

def test_priority():
    assert c.PRIORITY_HIGH == 3
'''

# ---------------------------------------------------------------- family 3
# mini string template -> config file (INI-like), plus a loader module
TPL_GEN = r'''"""Render {out} from {spec} using values in {vals}."""
import os, json, string
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = {root_expr}

def main():
    with open(os.path.join(ROOT, "{spec}")) as f:
        tpl = string.Template(f.read())
    with open(os.path.join(ROOT, "{vals}")) as f:
        vals = json.load(f)
    body = tpl.substitute(vals)
    {header_block}
    with open(os.path.join(ROOT, "{out}"), "w") as f:
        f.write(body)

if __name__ == "__main__":
    main()
'''
TPL_SPEC = '''[server]
host = %(host)s
port = %(port)s
workers = $workers

[db]
url = postgres://$db_host:5432/app
pool_size = %(pool)s
'''
TPL_VALS = '{"host": "0.0.0.0", "workers": 4, "db_host": "db.internal"}\n'
TPL_BUGS = {
    "wrong_literal": dict(port="80800", pool="10"),
    "wrong_key": dict(port="8080", pool="$workers"),
}
TPL_LOADER = '''import configparser, os
HERE = os.path.dirname(os.path.abspath(__file__))

def load(path=os.path.join(HERE, "{out}")):
    cp = configparser.ConfigParser()
    cp.read(path)
    return cp
'''
TPL_TEST = '''from config_loader import load

def test_server_port():
    cfg = load()
    port = cfg.getint("server", "port")
    assert 1 <= port <= 65535, f"invalid port {{port}}"
    assert port == 8080

def test_db_pool():
    cfg = load()
    assert cfg.getint("db", "pool_size") == 10
    assert cfg.get("server", "host") == "0.0.0.0"
'''

# ---------------------------------------------------------------- family 4
# OpenAPI-lite spec -> client stub
API_GEN = r'''"""Generate {out} (API client) from {spec}."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = {root_expr}

def main():
    with open(os.path.join(ROOT, "{spec}")) as f:
        spec = json.load(f)
    lines = []
    {header_line}
    lines.append("class Client:")
    lines.append("    def __init__(self, transport):")
    lines.append("        self.transport = transport")
    lines.append(f"        self.base = {{spec['base_path']!r}}")
    lines.append("")
    for op in spec["operations"]:
        params = ", ".join(["self"] + op.get("params", []))
        path = op["path"]
        lines.append(f"    def {{op['id']}}({{params}}):")
        lines.append(f"        path = self.base + f{{path!r}}")
        lines.append(f"        return self.transport({{op['method']!r}}, path)")
        lines.append("")
    with open(os.path.join(ROOT, "{out}"), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
'''
API_SPEC = '''{
  "base_path": "/api/v1",
  "operations": [
    {"id": "get_user", "method": "%(get_method)s", "path": "/users/{user_id}", "params": ["user_id"]},
    {"id": "delete_user", "method": "DELETE", "path": "%(del_path)s", "params": ["user_id"]},
    {"id": "list_users", "method": "GET", "path": "%(list_path)s"}
  ]
}
'''
API_BUGS = {
    "wrong_method": dict(get_method="POST", del_path="/users/{user_id}"),
    "wrong_path": dict(get_method="GET", del_path="/user/{user_id}"),
}
API_TEST = '''from {mod} import Client

def rec():
    calls = []
    return calls, (lambda m, p: calls.append((m, p)) or (m, p))

def test_get_user():
    calls, t = rec()
    Client(t).get_user(42)
    assert calls == [("GET", "/api/v1/users/42")]

def test_delete_user():
    calls, t = rec()
    Client(t).delete_user(7)
    assert calls == [("DELETE", "/api/v1/users/7")]

def test_list_users():
    calls, t = rec()
    Client(t).list_users()
    assert calls == [("GET", "/api/v1/users")]
'''

FAMILIES = {
    "schema": dict(spec="schema.json", out="models.py", mod="models",
                   gen=SCHEMA_GEN, spec_tpl=SCHEMA_SPEC["default"], bugs=SCHEMA_BUGS, test=SCHEMA_TEST),
    "enum": dict(spec="enums.yaml", out="constants.py", mod="constants",
                 gen=ENUM_GEN, spec_tpl=ENUM_SPEC, bugs=ENUM_BUGS, test=ENUM_TEST),
    "template": dict(spec="app.cfg.tmpl", out="app.cfg", mod=None, vals="values.json",
                     gen=TPL_GEN, spec_tpl=TPL_SPEC, bugs=TPL_BUGS, test=TPL_TEST),
    "openapi": dict(spec="api.json", out="client.py", mod="client",
                    gen=API_GEN, spec_tpl=API_SPEC, bugs=API_BUGS, test=API_TEST),
}


# Drift points (expert tier): a value the tests already check. In drift tasks the spec has the
# stale value and the generated file was hand-patched to the right one, so regenerating without
# also fixing the spec breaks a second test.
DRIFT = {
    #            param       correct    stale in spec   generated: stale text -> hand-patched text
    "schema":   ("backoff",   "1.5",     "0.5",          "backoff_seconds: float = 0.5", "backoff_seconds: float = 1.5"),
    "enum":     ("high",      "3",       "2",            "PRIORITY_HIGH = 2", "PRIORITY_HIGH = 3"),
    "template": ("host",      "$host",   "127.0.0.1",    "host = 127.0.0.1", "host = 0.0.0.0"),
    "openapi":  ("list_path", "/users",  "/user-list",   "/user-list", "/users"),
}
