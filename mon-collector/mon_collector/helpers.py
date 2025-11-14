import re


def safe_get(dct, *keys):
    cur = dct
    for k in keys:
        if not isinstance(cur, dict):
            return None
        cur = cur.get(k)
        if cur is None:
            return None
    return cur


def esc(s):
    if s is None:
        return ""
    return str(s).replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"')


def sanitize_metric_name(name: str) -> str:
    if name is None:
        return "unknown"
    return name.replace("-", "_")


def metric_line(name, labels, value):
    lbl = ",".join(f'{k}="{esc(v)}"' for k, v in labels.items())
    if lbl:
        return f"{name}{{{lbl}}} {value}"
    else:
        return f"{name} {value}"


int_re = re.compile(r"-?\d+")


def extract_first_int(s):
    if s is None:
        return 0
    m = int_re.search(str(s))
    if m:
        try:
            return int(m.group(0))
        except Exception:
            return 0
    return 0
