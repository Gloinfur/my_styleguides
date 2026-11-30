#!/usr/bin/env python3
"""Erzeugt css/tokens.css aus tokens.json.  Aufruf:  python3 scripts/build_tokens.py"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
t = json.loads((root / "tokens.json").read_text(encoding="utf-8"))
themes = [th["id"] for th in t["color"]["themes"]]
first = themes[0]

def val(v, theme):
    if isinstance(v, str):
        return v if theme == first else None
    return v.get(theme, v.get(first) if theme == first else None)

def css(v):
    m = re.fullmatch(r"\{([^}]+)\}", v)
    return f"var(--{m.group(1)})" if m else v

out = [f"/* {t['name']} – generiert aus tokens.json. Nicht von Hand bearbeiten, sondern scripts/build_tokens.py ausführen. */", ""]
for th in themes:
    sel = f':root, [data-theme="{th}"]' if th == first else f'[data-theme="{th}"]'
    out.append(sel + " {")
    if th != first:
        out.append("  color-scheme: light;" if th == "light" else f"  color-scheme: {th};")
    else:
        out.append("  color-scheme: dark;" if th == "dark" else "  color-scheme: light;")
    for fam in ("color", "shadow"):
        for tok in t.get(fam, {}).get("tokens", []):
            v = val(tok["value"], th)
            if v is not None:
                out.append(f"  --{tok['name']}: {css(v)};")
    out.append("}")
    out.append("")
out.append(":root {")
for key, stack in t["type"]["families"].items():
    out.append(f"  --font-{key}: {stack};")
for fam, body in t.items():
    if fam in ("name", "version", "color", "type", "shadow") or not isinstance(body, dict) or "tokens" not in body:
        continue
    for tok in body["tokens"]:
        out.append(f"  --{tok['name']}: {tok['value']};")
out.append("}")
out.append("")
for g in t["type"]["groups"]:
    for s in g["styles"]:
        fam = s.get("family", g["family"])
        rules = [f"font-family: var(--font-{fam})", f"font-size: {s['fontSize']}", f"line-height: {s['lineHeight']}", f"font-weight: {s['fontWeight']}"]
        if "letterSpacing" in s:
            rules.append(f"letter-spacing: {s['letterSpacing']}")
        if fam == "mono":
            rules.append("font-variant-numeric: tabular-nums")
        out.append(f".ws-text-{s['name']} {{ " + "; ".join(rules) + "; }")
(root / "css" / "tokens.css").write_text("\n".join(out) + "\n", encoding="utf-8")
print("css/tokens.css geschrieben")
