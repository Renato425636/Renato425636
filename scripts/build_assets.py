"""Build the profile README graphics (light and dark variants).

Palette and motif follow the portfolio design system (renato425636.github.io):
an intaglio field with guilloche engraving and a red serial accent.
Run: python3 scripts/build_assets.py
"""

from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).parents[1] / "assets"
SANS = "Archivo, 'Helvetica Neue', 'Segoe UI', Arial, sans-serif"
MONO = "'Martian Mono', 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "light": dict(paper="#e8eee9", band="#dde6df", ink="#10353a", ink2="#39575a", rule="#b3c4bb",
                  strong="#7f9a93", serial="#ad2f1c", on_serial="#ffffff", field="#0f3a40", deep="#0b2d32",
                  on="#e7f0ea", on2="#a9c6bf", engrave="#6f9e98", serial_field="#f08c70"),
    "dark": dict(paper="#0d2629", band="#102e32", ink="#dbe8e2", ink2="#9db9b2", rule="#26484c",
                 strong="#3f6a6c", serial="#f08c70", on_serial="#081f23", field="#0b2d32", deep="#081f23",
                 on="#e7f0ea", on2="#a9c6bf", engrave="#4f817c", serial_field="#f08c70"),
}


def hypotrochoid(cx: float, cy: float, R: float, r: float, d: float, sx: float = 1, sy: float = 1, n: int = 1400) -> str:
    turns = r / math.gcd(int(R), int(r))
    pts = []
    for i in range(n + 1):
        t = 2 * math.pi * turns * i / n
        x = (R - r) * math.cos(t) + d * math.cos((R - r) / r * t)
        y = (R - r) * math.sin(t) - d * math.sin((R - r) / r * t)
        pts.append(f"{cx + x * sx:.1f},{cy + y * sy:.1f}")
    return "M" + " L".join(pts) + " Z"


def waves(w: int, y0: float, amp: float, k: float, phase: float, steps: int = 240) -> str:
    pts = [f"{i * w / steps:.1f},{y0 + amp * math.sin(k * i / steps * 2 * math.pi + phase) * math.sin(math.pi * i / steps):.1f}"
           for i in range(steps + 1)]
    return "M" + " L".join(pts)


def banner(t: dict[str, str]) -> str:
    W, H = 1200, 300
    rosette = "".join(
        f'<path d="{hypotrochoid(1010, 150, 110, r, d)}" fill="none" stroke="{t["engrave"]}" stroke-width="0.6" opacity="{op}"/>'
        for r, d, op in [(41, 62, 0.75), (37, 55, 0.55), (29, 48, 0.4)]
    )
    lines = "".join(
        f'<path d="{waves(W, 236 + i * 6, 10 + i, 3 + i * 0.15, i * 0.5)}" fill="none" stroke="{t["engrave"]}" stroke-width="0.5" opacity="0.35"/>'
        for i in range(8)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Renato Parente, Data Engineer">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["field"]}"/><stop offset="1" stop-color="{t["deep"]}"/></linearGradient>
    <clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="url(#g)"/>
    {lines}
    {rosette}
    <circle cx="1010" cy="150" r="22" fill="{t["deep"]}" stroke="{t["engrave"]}" stroke-width="1"/>
    <text x="1010" y="155" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["on2"]}" letter-spacing="1">RP</text>
    <rect x="16" y="16" width="{W - 32}" height="{H - 32}" rx="8" fill="none" stroke="{t["engrave"]}" stroke-opacity="0.45"/>
  </g>
  <text x="64" y="84" font-family="{MONO}" font-size="13" letter-spacing="2.4" fill="{t["on2"]}">DATA PLATFORM · BACKEND APIS · GOVERNANCE</text>
  <text x="62" y="152" font-family="{SANS}" font-size="62" font-weight="700" letter-spacing="-1.5" fill="{t["on"]}">Renato Parente</text>
  <text x="64" y="194" font-family="{SANS}" font-size="24" fill="{t["on2"]}">Data Engineer · GCP and AWS</text>
  <rect x="64" y="222" width="168" height="30" rx="4" fill="{t["serial_field"]}"/>
  <text x="148" y="242" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="600" letter-spacing="1.2" fill="{t["deep"]}">5+ YEARS IN DATA</text>
  <text x="248" y="242" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{t["on2"]}">São Paulo · UTC−3 · remote / hybrid</text>
</svg>
'''


METRICS = [
    ("45", "GCP projects", "on the PII governance framework"),
    ("5,000+", "tables", "masked, tokenized and encrypted"),
    ("~99%", "less time", "to grant data access"),
    ("15+", "teams", "sharing data without copies"),
    ("~92%", "faster", "after serverless migration"),
]


def metrics(t: dict[str, str]) -> str:
    W, H, gap = 1200, 168, 16
    cw = (W - gap * (len(METRICS) - 1)) / len(METRICS)
    cards = []
    for i, (big, unit, note) in enumerate(METRICS):
        x = i * (cw + gap)
        cards.append(f'''
  <g transform="translate({x:.1f},0)">
    <clipPath id="k{i}"><rect x="0.5" y="0.5" width="{cw - 1:.1f}" height="{H - 1}" rx="10"/></clipPath>
    <rect x="0.5" y="0.5" width="{cw - 1:.1f}" height="{H - 1}" rx="10" fill="{t["band"]}" stroke="{t["rule"]}"/>
    <rect x="0" y="0" width="5" height="{H}" fill="{t["serial"]}" clip-path="url(#k{i})"/>
    <text x="24" y="34" font-family="{MONO}" font-size="11" letter-spacing="1.6" fill="{t["ink2"]}">Nº 0{i + 1}</text>
    <text x="22" y="92" font-family="{SANS}" font-size="44" font-weight="700" letter-spacing="-1" fill="{t["ink"]}">{big}</text>
    <text x="24" y="120" font-family="{SANS}" font-size="16" font-weight="600" fill="{t["ink"]}">{unit}</text>
    <text x="24" y="144" font-family="{SANS}" font-size="12.5" fill="{t["ink2"]}">{note}</text>
  </g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Production impact: 45 GCP projects, 5,000+ tables, ~99% less time to grant access, 15+ teams, ~92% faster processing">{"".join(cards)}
</svg>
'''


def divider(t: dict[str, str], label: str, slug: str) -> None:
    W, H = 1200, 44
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}">
  <path d="{waves(W, 22, 5, 9, 0)}" fill="none" stroke="{t["strong"]}" stroke-width="0.8" opacity="0.6"/>
  <path d="{waves(W, 22, 5, 9, math.pi)}" fill="none" stroke="{t["strong"]}" stroke-width="0.8" opacity="0.6"/>
  <rect x="{W / 2 - 150}" y="8" width="300" height="28" rx="14" fill="{t["paper"]}" stroke="{t["strong"]}"/>
  <text x="{W / 2}" y="27" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2.2" fill="{t["ink"]}">{label.upper()}</text>
</svg>
'''
    (OUT / f"divider-{slug}-{THEME}.svg").write_text(svg, encoding="utf-8")


REPOS = [
    ("gcp-data-governance-terraform", "Governance", "BigQuery governed by default: policy tags, masking,", "per-domain CMEK, group-only access, DLP scans.", ["Terraform", "BigQuery", "KMS", "DLP"]),
    ("pii-guard", "Security", "PII detection and masking with CPF/CNPJ check digits,", "keyed tokenization and a CI gate.", ["Python", "pandas", "Hypothesis"]),
    ("streaming-ingestion-reference", "Streaming", "Pub/Sub to BigQuery with Beam: contract validation,", "dead letters, event-time windows with late data.", ["Beam", "Pub/Sub", "BigQuery", "Terraform"]),
    ("dbt-lakehouse-template", "Modelling", "Staging, intermediate and marts with enforced contracts", "and an incremental model proven idempotent in CI.", ["dbt", "DuckDB", "SQL"]),
    ("data-access-api", "API design", "Spec-first OpenAPI 3.1: idempotency keys, cursors,", "RFC 9457 errors, ETag/If-Match, OAuth scopes.", ["OpenAPI", "FastAPI", "Spectral"]),
    ("agentic-data-catalog", "AI agents", "Metadata catalog for agents over MCP, with masking", "enforced on the parsed SQL.", ["MCP", "sqlglot", "DuckDB"]),
]


def repo_card(t: dict[str, str], i: int, name: str, tag: str, l1: str, l2: str, chips: list[str]) -> str:
    W, H = 590, 170
    seal = "".join(
        f'<path d="{hypotrochoid(536, 44, 30, r, d)}" fill="none" stroke="{t["strong"]}" stroke-width="0.45" opacity="{op}"/>'
        for r, d, op in [(11 + (i % 3), 16 + i, 0.8), (7 + (i % 2), 12 + i, 0.5)]
    )
    x, chip_svg = 24, []
    for c in chips:
        w = 16 + 7.4 * len(c)
        chip_svg.append(f'<rect x="{x}" y="124" width="{w:.0f}" height="24" rx="12" fill="{t["paper"]}" stroke="{t["rule"]}"/>'
                        f'<text x="{x + w / 2:.0f}" y="140" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t["ink2"]}">{c}</text>')
        x += w + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{name}: {l1} {l2}">
  <clipPath id="c"><rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10"/></clipPath>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10" fill="{t["band"]}" stroke="{t["rule"]}"/>
  <rect x="0" y="0" width="{W}" height="4" fill="{t["serial"]}" clip-path="url(#c)"/>
  {seal}
  <text x="24" y="36" font-family="{MONO}" font-size="11" letter-spacing="1.6" fill="{t["serial"]}">Nº 0{i + 1} · {tag.upper()}</text>
  <text x="24" y="66" font-family="{SANS}" font-size="21" font-weight="700" fill="{t["ink"]}">{name}  ↗</text>
  <text x="24" y="92" font-family="{SANS}" font-size="13.5" fill="{t["ink2"]}">{l1}</text>
  <text x="24" y="110" font-family="{SANS}" font-size="13.5" fill="{t["ink2"]}">{l2}</text>
  {"".join(chip_svg)}
</svg>
'''


def box(t, x, y, w, h, title, lines, accent=False, repo=None):
    fill = t["paper"] if not accent else t["band"]
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{t["serial"] if accent else t["strong"]}" stroke-width="{1.4 if accent else 1}"/>',
           f'<text x="{x + 14}" y="{y + 24}" font-family="{SANS}" font-size="14" font-weight="700" fill="{t["ink"]}">{title}</text>']
    for k, ln in enumerate(lines):
        out.append(f'<text x="{x + 14}" y="{y + 44 + k * 17}" font-family="{SANS}" font-size="12" fill="{t["ink2"]}">{ln}</text>')
    if repo:
        out.append(f'<text x="{x + 14}" y="{y + h - 12}" font-family="{MONO}" font-size="10" fill="{t["serial"]}">↳ {repo}</text>')
    return "".join(out)


def arrow(t, x1, y1, x2, y2, label=None, dashed=False):
    d = ' stroke-dasharray="5 4"' if dashed else ""
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["ink2"]}" stroke-width="1.3" marker-end="url(#ah)"{d}/>'
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 6
        s += f'<text x="{mx}" y="{my}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{t["ink2"]}">{label}</text>'
    return s


def lane(t, x, y, w, h, label):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{t["rule"]}" stroke-dasharray="2 4"/>'
            f'<text x="{x + 14}" y="{y + 20}" font-family="{MONO}" font-size="10.5" letter-spacing="1.8" fill="{t["ink2"]}">{label}</text>')


def architecture(t):
    W, H = 1200, 600
    g = [f'<rect width="{W}" height="{H}" rx="14" fill="{t["paper"]}" stroke="{t["rule"]}"/>',
         f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{t["ink2"]}"/></marker></defs>',
         f'<text x="32" y="44" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{t["serial"]}">REFERENCE ARCHITECTURE</text>',
         f'<text x="32" y="72" font-family="{SANS}" font-size="22" font-weight="700" fill="{t["ink"]}">A data platform governed by default</text>']
    # lanes
    g += [lane(t, 24, 96, 210, 380, "PRODUCERS"), lane(t, 254, 96, 300, 380, "INGESTION"),
          lane(t, 574, 96, 300, 380, "LAKEHOUSE"), lane(t, 894, 96, 282, 380, "ACCESS &amp; CONSUMERS")]
    g.append(box(t, 40, 130, 178, 78, "Services", ["order, payment and", "customer events"]))
    g.append(box(t, 40, 232, 178, 78, "Databases &amp; APIs", ["batch extracts and", "REST ingestion"]))
    g.append(box(t, 270, 130, 268, 128, "Event contract + Beam", ["Pub/Sub → Dataflow", "validate every message", "event-time windows, late data"], True, "streaming-ingestion-reference"))
    g.append(box(t, 270, 280, 268, 96, "Dead-letter table", ["rejects stored with a reason,", "replayable after a fix"]))
    g.append(box(t, 590, 130, 268, 128, "raw → staging → marts", ["dbt models with enforced", "contracts, idempotent", "incremental + backfill"], True, "dbt-lakehouse-template"))
    g.append(box(t, 590, 280, 268, 96, "BigQuery", ["partitioned by date,", "clustered by access keys"]))
    g.append(box(t, 910, 130, 250, 112, "Access API", ["grants by API, not tickets:", "idempotent, expiring, audited"], True, "data-access-api"))
    g.append(box(t, 910, 258, 250, 112, "Catalog + MCP gateway", ["agents search and query;", "masking on the parsed SQL"], True, "agentic-data-catalog"))
    g.append(box(t, 910, 386, 250, 74, "BI · Data science · AI agents", ["dashboards, models, assistants"]))
    g += [arrow(t, 218, 169, 268, 180, "events"), f'<path d="M218,271 H246 V452 H724 V378" fill="none" stroke="{t["ink2"]}" stroke-width="1.3" marker-end="url(#ah)"/>'
          f'<text x="480" y="446" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{t["ink2"]}">batch loads</text>',
          arrow(t, 538, 194, 588, 194, "append"), arrow(t, 404, 258, 404, 278, None),
          arrow(t, 724, 258, 724, 278, None), arrow(t, 858, 186, 908, 186, "grants"),
          arrow(t, 858, 314, 908, 314, "metadata"), arrow(t, 1035, 370, 1035, 384, None)]
    # governance plane
    g.append(f'<rect x="24" y="494" width="1152" height="84" rx="12" fill="{t["band"]}" stroke="{t["serial"]}" stroke-width="1.2"/>')
    g.append(f'<text x="44" y="520" font-family="{MONO}" font-size="10.5" letter-spacing="1.8" fill="{t["serial"]}">GOVERNANCE PLANE · APPLIED TO EVERY LAYER</text>')
    items = [("Policy tags + masking", "gcp-data-governance-terraform"), ("CMEK per domain", "Cloud KMS"),
             ("PII detection", "pii-guard · Cloud DLP"), ("IAM groups only", "no user grants"), ("Lineage + audit", "every grant justified")]
    for k, (a, b) in enumerate(items):
        x = 44 + k * 226
        g.append(f'<text x="{x}" y="546" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{t["ink"]}">{a}</text>')
        g.append(f'<text x="{x}" y="564" font-family="{MONO}" font-size="10" fill="{t["ink2"]}">{b}</text>')
    for x in (138, 420, 724, 1035):
        g.append(f'<line x1="{x}" y1="476" x2="{x}" y2="492" stroke="{t["serial"]}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Reference architecture: producers, ingestion with contracts and dead letters, lakehouse with dbt and BigQuery, access API and MCP catalog, under a governance plane">{"".join(g)}</svg>\n'


GATES = [("Lint &amp; format", "ruff · tflint", "style and bugs"), ("Types", "mypy --strict", "no implicit Any"),
         ("Unit &amp; property", "pytest · Hypothesis", "behaviour"), ("Contract", "Spectral · JSON Schema · dbt", "interfaces hold"),
         ("Infra", "terraform test · checkov", "policy as code"), ("Merge", "all green", "main protected")]


def pipeline(t):
    W, H = 1200, 190
    g = [f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{t["ink2"]}"/></marker></defs>',
         f'<rect width="{W}" height="{H}" rx="14" fill="{t["paper"]}" stroke="{t["rule"]}"/>',
         f'<text x="32" y="40" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{t["serial"]}">QUALITY GATES · EVERY PULL REQUEST</text>']
    bw, gap = 168, 28
    for k, (a, b, c) in enumerate(GATES):
        x = 32 + k * (bw + gap)
        last = k == len(GATES) - 1
        g.append(f'<rect x="{x}" y="62" width="{bw}" height="96" rx="8" fill="{t["serial"] if last else t["band"]}" stroke="{t["strong"]}"/>')
        col, col2 = (t["on_serial"], t["on_serial"]) if last else (t["ink"], t["ink2"])
        g.append(f'<text x="{x + 12}" y="84" font-family="{MONO}" font-size="10" fill="{col2}">0{k + 1}</text>')
        g.append(f'<text x="{x + 12}" y="108" font-family="{SANS}" font-size="15" font-weight="700" fill="{col}">{a}</text>')
        g.append(f'<text x="{x + 12}" y="128" font-family="{MONO}" font-size="9.5" fill="{col2}">{b}</text>')
        g.append(f'<text x="{x + 12}" y="146" font-family="{SANS}" font-size="11.5" fill="{col2}">{c}</text>')
        if not last:
            g.append(f'<line x1="{x + bw + 2}" y1="110" x2="{x + bw + gap - 3}" y2="110" stroke="{t["ink2"]}" stroke-width="1.3" marker-end="url(#ah)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="CI quality gates: lint, types, unit and property tests, contract tests, infrastructure tests, merge">{"".join(g)}</svg>\n'


DIVIDERS = {"impact": "Selected impact", "architecture": "Architecture", "work": "Reference work", "writing": "Writing", "engineering": "Engineering practice", "stack": "Toolbox"}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for THEME, t in THEMES.items():
        (OUT / f"banner-{THEME}.svg").write_text(banner(t), encoding="utf-8")
        (OUT / f"impact-{THEME}.svg").write_text(metrics(t), encoding="utf-8")
        (OUT / f"architecture-{THEME}.svg").write_text(architecture(t), encoding="utf-8")
        (OUT / f"quality-gates-{THEME}.svg").write_text(pipeline(t), encoding="utf-8")
        for i, (name, *rest) in enumerate(REPOS):
            (OUT / f"repo-{name}-{THEME}.svg").write_text(repo_card(t, i, name, *rest), encoding="utf-8")
        for slug, label in DIVIDERS.items():
            divider(t, label, slug)
    print(sorted(p.name for p in OUT.iterdir()))
