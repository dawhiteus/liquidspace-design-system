#!/usr/bin/env python3
"""Build tokens/liquidspace.css from tokens/tokens.json.

Run:  python3 tokens/build.py
Edit tokens.json, never the generated CSS.
"""
import json, re, pathlib

HERE = pathlib.Path(__file__).parent
T = json.loads((HERE / "tokens.json").read_text())
P = T["primitive"]


def resolve(v):
    """Turn {ocean.500} references into var(--ls-ocean-500)."""
    return re.sub(r"\{([a-z-]+)\.([a-z0-9-]+)\}", lambda m: f"var(--ls-{m.group(1)}-{m.group(2)})", v)


def fontify(k, v):
    """Type tokens are full font shorthands, so they carry the family."""
    return f"{v} var(--ls-font)" if k.startswith("type-") else v


def flat(prefix, d, out):
    for k, v in d.items():
        name = f"{prefix}-{k}" if prefix else k
        if isinstance(v, dict):
            flat(name, v, out)
        elif isinstance(v, list):
            for i, x in enumerate(v, 1):
                out.append((f"{name}-{i}", x))
        else:
            out.append((name, str(v)))


lines = []
m = T["$meta"]
lines.append(f"/* LiquidSpace Design System v{m['version']} ({m['status']}, {m['date']}).")
lines.append("   Generated from tokens/tokens.json by tokens/build.py. Do not edit by hand. */")
lines.append("")
lines.append("@import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap');")
lines.append("")
lines.append(":root {")

# primitives
prim = []
for group, vals in P.items():
    if group == "chart":
        continue
    if isinstance(vals, dict):
        flat(group, vals, prim)
    else:
        prim.append((group, vals))
chart = []
flat("chart", {k: v for k, v in P["chart"].items() if k != "note"}, chart)
lines.append("  /* Primitives: raw palette. Prefer the semantic names below in product code. */")
for n, v in prim + chart:
    lines.append(f"  --ls-{n}: {v};")

# semantic
lines.append("")
lines.append("  /* Semantic: use these in product code. */")
sem = []
flat("", T["semantic"], sem)
for n, v in sem:
    lines.append(f"  --ls-{n}: {resolve(v)};")

# scales
lines.append("")
lines.append("  /* Type, space, radius, shadow, motion, layout */")
lines.append(f"  --ls-font: {T['font']['family']};")
for group in ("space", "radius", "shadow", "motion", "layout"):
    for k, v in T[group].items():
        lines.append(f"  --ls-{group}-{k}: {v};")

# context roles
lines.append("")
lines.append("  /* Context roles: headings and figures that differ by where the page sits (see guide: Core and context). */")
for k, v in T["role"].items():
    if not k.startswith("_"):
        lines.append(f"  --ls-{k}: {fontify(k, v)};")

# default density = comfortable
lines.append("")
lines.append("  /* Density: comfortable by default; add .ls-compact (or data-density=\"compact\") on an app shell. */")
for k, v in T["density"]["comfortable"].items():
    if k != "use":
        lines.append(f"  --ls-{k}: {fontify(k, v)};")
lines.append("}")
lines.append("")
lines.append(".ls-compact, [data-density=\"compact\"] {")
for k, v in T["density"]["compact"].items():
    if k != "use":
        lines.append(f"  --ls-{k}: {fontify(k, v)};")
lines.append("}")
lines.append("")
lines.append(".ls-comfortable, [data-density=\"comfortable\"] {")
for k, v in T["density"]["comfortable"].items():
    if k != "use":
        lines.append(f"  --ls-{k}: {fontify(k, v)};")
lines.append("}")
lines.append("")
lines.append("@media (prefers-reduced-motion: reduce) {")
lines.append("  :root { --ls-motion-color: 0ms; --ls-motion-move: 0ms; --ls-motion-menu: 0ms; --ls-motion-drawer: 0ms; --ls-motion-reveal: 0ms; }")
lines.append("}")

out = HERE / "liquidspace.css"
out.write_text("\n".join(lines) + "\n")
n = sum(1 for l in lines if l.strip().startswith("--ls-"))
print(f"wrote {out} ({n} variable lines)")
