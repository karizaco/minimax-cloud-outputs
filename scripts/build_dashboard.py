#!/usr/bin/env python3
"""The dashboard - the same views as the markdown, in one interactive page.

`derived/dashboard/index.html` is a single self-contained file (no network, no library):
the data is embedded as JSON and drawn with inline SVG by vanilla JS, so it opens from a
clone, from GitHub Pages, or as an e-mail attachment.

  Today        the latest session's fleet strip, its headline numbers and its exceptions
  Reliability  a heatmap of every weekday routine x the last 40 weekdays: OK / DEGRADED /
               LATE / SKIPPED / MISSING, with the artifact's own caveat on hover
  Trends       the scorecard's weekly rates with their 95% intervals and sample sizes,
               and the reading load per session
  Names        a searchable list of every name the fleet put on a board or corroborated,
               with a per-session drill-down (routines, moves, first catalyst)

Design follows the house data-viz method: status colours only where the colour MEANS a
state, always paired with a glyph and a label; one validated series hue; hairline grid;
a table view under every chart; light and dark modes; every value reachable without hover.

  python3 scripts/build_dashboard.py
  python3 scripts/build_dashboard.py --check
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joinlib as J  # noqa: E402
import _fleetview as F  # noqa: E402
import build_exceptions as BX  # noqa: E402
import build_run_ledger as RL  # noqa: E402
import build_scorecard as SC  # noqa: E402

OUT = os.path.join("derived", "dashboard", "index.html")
HEAT_SESSIONS = 40


def cell_code(row):
    if row["state"] == "published":
        if row.get("run_status") == "late":
            return "late"
        if row.get("scan") == "failed":
            return "missing"
        return "degraded" if row.get("scan") == "degraded" else "ok"
    return {"skipped": "skipped", "missing": "missing", "not_yet": "pending"}.get(row["state"], "none")


def _note(row):
    n = row.get("caveat") or row.get("reason") or ""
    if row.get("consistent") is False:
        n = ("status disagrees · " + n).strip(" ·")
    return n[:140]


def heatmap(records, now):
    # Every WEEKDAY in range, not only the dated ones: a holiday has no dated artifact
    # (only markers), and a heatmap that drops it hides the fleet's correct skips.
    import datetime
    sess = F.session_dates()
    day, last = datetime.date.fromisoformat(sess[0]), datetime.date.fromisoformat(sess[-1])
    weekdays = []
    while day <= last:
        if day.weekday() < 5:
            weekdays.append(day.isoformat())
        day += datetime.timedelta(days=1)
    dates = weekdays[-HEAT_SESSIONS:]
    routines = [r for r, _f, days, _p, _c in RL.SCHEDULE if days in ("Mon-Fri", "Wed")]
    cells = {r: [] for r in routines}
    for d in dates:
        by = {x["routine"]: x for x in F.fleet_status(d, now=now, records=records)}
        for r in routines:
            x = by.get(r)
            if not x:
                cells[r].append(["none", ""])
            else:
                cells[r].append([cell_code(x), _note(x)])
    return {"dates": dates,
            "rows": [{"routine": r, "label": F.label(r), "slot": dict((a, b) for a, b, *_ in RL.SCHEDULE)[r],
                      "cells": cells[r]} for r in routines]}


def today_block(records, now):
    import build_today as BT
    latest = BT.latest_session(now)
    if not latest:
        return None
    status = F.fleet_status(latest, now=now, records=records)
    ex = BX.build_one(latest, records=records)
    items = []
    for r in ex["fleet"]["missing"]:
        items.append(["critical", "%s (%s) is missing - no artifact and no marker" % (r["label"], r["slot"])])
    for r in ex["fleet"]["skip_contradicts_calendar"]:
        items.append(["serious", "%s skipped a trading day: %s" % (r["label"], r["reason"][:90])])
    for r in ex["fleet"]["disagrees"]:
        items.append(["warning", "%s: banner and front matter disagree about its status" % r["label"]])
    for r in ex["not_looked_up"][:5]:
        items.append(["warning", "%s moved %+.1f%% pre-market; the earnings scanner did not look it up"
                      % (r["ticker"], r["pre_mkt_pct"])])
    for r in ex["unexplained_movers"][:5]:
        items.append(["warning", "%s settled %+.1f%% and no routine published a catalyst"
                      % (r["ticker"], r["change_pct"])])
    flips = [r["ticker"] for r in ex["gap_conflicts"] if r["sign_flip"]]
    if flips:
        items.append(["warning", "%d name(s) carry opposite-signed pre-market moves in different routines: %s"
                      % (len(flips), ", ".join(flips[:8]))])
    return {"date": latest,
            "fleet": [{"slot": r["slot"], "label": r["label"], "code": cell_code(r),
                       "word": F.state_word(r), "note": _note(r), "artifact": r.get("artifact")}
                      for r in status if r["state"] != "not_scheduled"],
            "confirmed": ex["confirmed"][:10],
            "exceptions": items, "count": ex["count"], "conflicts": ex["conflicts"]}


def names_block():
    rows = []
    for d in F.session_dates():
        conf = {}
        for r in F.csv_rows("derived/%s/confirmation.csv" % d):
            try:
                conf[(r.get("ticker") or "").upper()] = int(r.get("n_families") or 0)
            except ValueError:
                pass
        for rec in F.ledger_rows(d):
            t = (rec.get("ticker") or "").upper()
            boards = [b for b in (rec.get("screen_boards") or []) if b != "master"]
            n = conf.get(t, 0)
            pm = rec.get("pre_mkt_pct")
            if not (boards or n >= 2 or rec.get("in_play_tier") in ("A", "tier_a", "Tier A")
                    or (pm is not None and abs(pm) >= 15)):
                continue
            cat = BX._catalyst_text(rec.get("catalyst")) or BX._catalyst_text(rec.get("in_play_catalyst"))
            rows.append([d, t, n, ",".join(boards), rec.get("in_play_tier") or "",
                         None if pm is None else round(pm, 2),
                         None if rec.get("settled_change_pct") is None else round(rec["settled_change_pct"], 2),
                         (cat or "")[:160], ",".join(rec.get("seen_by") or [])])
    return {"cols": ["date", "ticker", "pre_mkt_routines", "boards", "in_play_tier", "pre_mkt_pct",
                     "settled_pct", "catalyst", "seen_by"], "rows": rows}


def build(now=None):
    now = now or F.et_now()
    records = F.load_records()
    sc = SC.build()
    return {"built": J.build_stamp(), "today": today_block(records, now),
            "heatmap": heatmap(records, now),
            "trends": {k: sc[k] for k in ("reliability", "thesis", "setups", "drift")},
            "load": sc["reading_load_days"], "names": names_block(), "min_n": sc["min_n"]}


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fleet dashboard</title>
<style>
.viz-root {
  color-scheme: light;
  --surface: #fcfcfb; --plane: #f9f9f7; --ink: #0b0b0b; --ink-2: #52514e; --muted: #898781;
  --grid: #e1e0d9; --axis: #c3c2b7; --ring: rgba(11,11,11,0.10); --series: #2a78d6;
  --good: #0ca30c; --warning: #fab219; --serious: #ec835a; --critical: #d03b3b;
  --skipped: #c3c2b7; --none: #f0efec; --pending: #e1e0d9;
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --surface: #1a1a19; --plane: #0d0d0d; --ink: #f0efec; --ink-2: #c3c2b7; --muted: #898781;
    --grid: #2c2c2a; --axis: #383835; --ring: rgba(255,255,255,0.10); --series: #3987e5;
    --skipped: #5a5a56; --none: #232322; --pending: #2c2c2a;
  }
}
:root[data-theme="dark"] .viz-root {
  color-scheme: dark;
  --surface: #1a1a19; --plane: #0d0d0d; --ink: #f0efec; --ink-2: #c3c2b7; --muted: #898781;
  --grid: #2c2c2a; --axis: #383835; --ring: rgba(255,255,255,0.10); --series: #3987e5;
  --skipped: #5a5a56; --none: #232322; --pending: #2c2c2a;
}
* { box-sizing: border-box; }
body { margin: 0; }
.viz-root { background: var(--plane); color: var(--ink); min-height: 100vh;
  font: 14px/1.45 system-ui, -apple-system, "Segoe UI", sans-serif; }
header { display: flex; align-items: baseline; gap: 16px; flex-wrap: wrap; padding: 20px 28px 8px; }
header h1 { font-size: 20px; margin: 0; font-weight: 600; }
header .meta { color: var(--ink-2); }
header button { margin-left: auto; }
nav { display: flex; gap: 4px; padding: 0 28px 12px; border-bottom: 1px solid var(--grid); }
button { font: inherit; color: var(--ink); background: transparent; border: 1px solid var(--ring);
  border-radius: 6px; padding: 5px 12px; cursor: pointer; }
button:hover { background: var(--ring); }
nav button[aria-selected="true"] { background: var(--surface); border-color: var(--axis); font-weight: 600; }
main { padding: 20px 28px 60px; max-width: 1400px; }
section[hidden] { display: none; }
.card { background: var(--surface); border: 1px solid var(--ring); border-radius: 10px; padding: 16px 18px; margin-bottom: 16px; }
.card h2 { font-size: 15px; margin: 0 0 4px; font-weight: 600; }
.card .sub { color: var(--ink-2); margin: 0 0 12px; max-width: 900px; }
.hero { font-size: 48px; font-weight: 600; line-height: 1.1; }
.tiles { display: flex; gap: 12px; flex-wrap: wrap; margin: 12px 0 4px; }
.tile { border: 1px solid var(--ring); border-radius: 8px; padding: 8px 14px; min-width: 130px; }
.tile .label { color: var(--ink-2); font-size: 12px; }
.tile .value { font-size: 22px; font-weight: 600; }
.status { display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; }
.dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; flex: none; }
table { border-collapse: collapse; width: 100%; font-variant-numeric: tabular-nums; }
th, td { text-align: left; padding: 5px 8px; border-bottom: 1px solid var(--grid); vertical-align: top; }
th { color: var(--ink-2); font-weight: 600; font-size: 12px; }
td.num, th.num { text-align: right; }
tr.click { cursor: pointer; } tr.click:hover, tr.click:focus { background: var(--ring); outline: none; }
.muted { color: var(--muted); }
.legend { display: flex; gap: 14px; flex-wrap: wrap; margin: 8px 0; color: var(--ink-2); font-size: 12px; }
.legend .sw { width: 14px; height: 14px; border-radius: 3px; display: inline-flex; align-items: center;
  justify-content: center; font-size: 10px; font-weight: 700; vertical-align: middle; margin-right: 4px; }
.grid2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(330px, 1fr)); gap: 16px; }
details summary { cursor: pointer; color: var(--ink-2); margin-top: 8px; font-size: 12px; }
.scroll { overflow-x: auto; }
#tip { position: fixed; pointer-events: none; background: var(--surface); color: var(--ink);
  border: 1px solid var(--axis); border-radius: 8px; padding: 8px 10px; font-size: 12px; max-width: 360px;
  box-shadow: 0 4px 14px rgba(0,0,0,0.12); display: none; z-index: 10; }
#tip .v { font-weight: 700; font-size: 13px; }
#tip .k { color: var(--ink-2); }
input[type="search"] { font: inherit; color: var(--ink); background: var(--surface); border: 1px solid var(--axis);
  border-radius: 6px; padding: 6px 10px; width: 260px; }
svg text { fill: var(--muted); font-size: 11px; font-family: inherit; }
svg .ink2 { fill: var(--ink-2); }
svg .lab { fill: var(--ink); font-size: 12px; font-weight: 600; }
@media print { nav, header button, input { display: none; } section[hidden] { display: block; } }
</style>
</head>
<body class="viz-root">
<header>
  <h1>Fleet dashboard</h1>
  <span class="meta" id="meta"></span>
  <button id="theme" type="button" aria-label="Toggle light or dark theme">Theme</button>
</header>
<nav role="tablist" id="tabs"></nav>
<main>
  <section id="tab-today"></section>
  <section id="tab-reliability" hidden></section>
  <section id="tab-trends" hidden></section>
  <section id="tab-names" hidden></section>
</main>
<div id="tip" role="tooltip"></div>
<script id="data" type="application/json">__DATA__</script>
<script>
"use strict";
const D = JSON.parse(document.getElementById("data").textContent);
const NS = "http://www.w3.org/2000/svg";
const STATES = {
  ok:       {label: "OK",        glyph: "✓", color: "--good"},
  degraded: {label: "Degraded",  glyph: "!",      color: "--warning"},
  late:     {label: "Late",      glyph: "L",      color: "--serious"},
  missing:  {label: "Missing",   glyph: "×", color: "--critical"},
  skipped:  {label: "Skipped (marker)", glyph: "–", color: "--skipped"},
  pending:  {label: "Not due yet", glyph: "·", color: "--pending"},
  none:     {label: "Not scheduled / no session", glyph: "", color: "--none"}
};
function css(v) { return getComputedStyle(document.body).getPropertyValue(v).trim(); }
function el(tag, attrs, text) {
  const e = document.createElement(tag);
  for (const k in (attrs || {})) e.setAttribute(k, attrs[k]);
  if (text !== undefined && text !== null) e.textContent = String(text);
  return e;
}
function sv(tag, attrs, text) {
  const e = document.createElementNS(NS, tag);
  for (const k in (attrs || {})) e.setAttribute(k, attrs[k]);
  if (text !== undefined) e.textContent = String(text);
  return e;
}
const tip = document.getElementById("tip");
function showTip(ev, lines) {
  tip.replaceChildren();
  lines.forEach(([v, k]) => {
    const row = el("div");
    if (v !== null) row.appendChild(el("span", {class: "v"}, v + " "));
    if (k) row.appendChild(el("span", {class: "k"}, k));
    tip.appendChild(row);
  });
  tip.style.display = "block";
  const x = Math.min(ev.clientX + 14, window.innerWidth - tip.offsetWidth - 8);
  const y = Math.min(ev.clientY + 14, window.innerHeight - tip.offsetHeight - 8);
  tip.style.left = x + "px"; tip.style.top = y + "px";
}
function hideTip() { tip.style.display = "none"; }
function pct(x) { return x === null || x === undefined ? "—" : Math.round(100 * x) + "%"; }
function sgn(x) { return x === null || x === undefined ? "—" : (x > 0 ? "+" : "") + x.toFixed(2); }
function compact(n) { return n >= 1e6 ? (n / 1e6).toFixed(1) + "M" : n >= 1e3 ? Math.round(n / 1e3) + "K" : String(n); }
function statusDot(code) {
  const s = STATES[code] || STATES.none;
  const w = el("span", {class: "status"});
  const d = el("span", {class: "dot"}); d.style.background = "var(" + s.color + ")";
  w.appendChild(d); w.appendChild(el("span", {}, s.label));
  return w;
}
function card(parent, title, sub) {
  const c = el("div", {class: "card"});
  c.appendChild(el("h2", {}, title));
  if (sub) c.appendChild(el("p", {class: "sub"}, sub));
  parent.appendChild(c); return c;
}
function tableView(parent, cols, rows, summary) {
  const det = el("details"); det.appendChild(el("summary", {}, summary || "Show the data as a table"));
  const wrap = el("div", {class: "scroll"}); const t = el("table");
  const tr = el("tr"); cols.forEach(c => tr.appendChild(el("th", {}, c))); t.appendChild(tr);
  rows.forEach(r => { const row = el("tr"); r.forEach(v => row.appendChild(el("td", {}, v))); t.appendChild(row); });
  wrap.appendChild(t); det.appendChild(wrap); parent.appendChild(det);
}

/* ---------------------------------------------------------------- Today */
function renderToday() {
  const s = document.getElementById("tab-today");
  const T = D.today;
  if (!T) { s.appendChild(el("p", {}, "No session found.")); return; }
  const pub = T.fleet.filter(r => ["ok", "degraded", "late"].includes(r.code)).length;
  const deg = T.fleet.filter(r => r.code === "degraded").length;
  const miss = T.fleet.filter(r => r.code === "missing").length;
  const c = card(s, "Latest session — " + T.date,
    "Every value is copied from the artifact named beside it. A blank is not measured, never zero. Nothing here is a direction, a size or a recommendation.");
  c.appendChild(el("div", {class: "hero"}, pub + " of " + T.fleet.length));
  c.appendChild(el("div", {class: "muted"}, "scheduled slots published"));
  const tiles = el("div", {class: "tiles"});
  [["Degraded sources declared", deg], ["Missing (no marker)", miss], ["Exceptions", T.count],
   ["Routine conflicts", T.conflicts]].forEach(([l, v]) => {
    const t = el("div", {class: "tile"}); t.appendChild(el("div", {class: "label"}, l));
    t.appendChild(el("div", {class: "value"}, v)); tiles.appendChild(t); });
  c.appendChild(tiles);

  const ex = card(s, "Exceptions", "Only what is not routine. A conflict is a disagreement between routines that pulled at different minutes, not proof that either is wrong.");
  if (!T.exceptions.length) ex.appendChild(el("p", {}, "Nothing outside the routine."));
  const ul = el("ul"); ul.style.listStyle = "none"; ul.style.paddingLeft = "4px";
  T.exceptions.forEach(([sev, text]) => {
    const li = el("li"); const d = el("span", {class: "dot"});
    d.style.background = "var(--" + sev + ")"; d.style.marginRight = "6px";
    li.appendChild(d); li.appendChild(el("span", {}, text)); ul.appendChild(li); });
  ex.appendChild(ul);
  ex.appendChild(el("p", {class: "muted"}, "Full list: derived/" + T.date + "/exceptions.md"));

  const f = card(s, "Fleet", "Each slot's state as its own artifact states it. DEGRADED = the artifact's own count of degraded sources; MISSING = no artifact and no skip marker.");
  const t = el("table"); const h = el("tr");
  ["Slot (ET)", "Routine", "State", "Note", "Artifact"].forEach(x => h.appendChild(el("th", {}, x))); t.appendChild(h);
  T.fleet.forEach(r => {
    const tr = el("tr"); tr.appendChild(el("td", {}, r.slot)); tr.appendChild(el("td", {}, r.label));
    const st = el("td"); st.appendChild(statusDot(r.code));
    if (r.word && r.word !== (STATES[r.code] || {}).label) st.appendChild(el("div", {class: "muted"}, r.word));
    tr.appendChild(st); tr.appendChild(el("td", {}, r.note)); tr.appendChild(el("td", {class: "muted"}, r.artifact || ""));
    t.appendChild(tr); });
  const w = el("div", {class: "scroll"}); w.appendChild(t); f.appendChild(w);

  if (T.confirmed.length) {
    const n = card(s, "Seen by 3+ pre-market routines", "Corroboration across the routines' different clocks - not a recommendation.");
    const tb = el("table"); const hr = el("tr"); ["Ticker", "Routines", "Which"].forEach(x => hr.appendChild(el("th", {}, x))); tb.appendChild(hr);
    T.confirmed.forEach(r => { const tr = el("tr"); [r.ticker, r.n, (r.families || "").split("|").join(", ")].forEach(v => tr.appendChild(el("td", {}, v))); tb.appendChild(tr); });
    n.appendChild(tb);
  }
}

/* ---------------------------------------------------------------- Reliability heatmap */
function renderReliability() {
  const s = document.getElementById("tab-reliability");
  const H = D.heatmap;
  const c = card(s, "Reliability — every weekday routine, the last " + H.dates.length + " weekdays",
    "One cell per routine per session, coloured by the state the artifact itself declares. Hover a cell for its caveat. A column of dashes is a holiday on which the fleet declined with markers.");
  const leg = el("div", {class: "legend"});
  ["ok", "degraded", "late", "missing", "skipped", "pending", "none"].forEach(k => {
    const s2 = STATES[k]; const it = el("span"); const sw = el("span", {class: "sw"}, s2.glyph);
    sw.style.background = "var(" + s2.color + ")"; sw.style.color = ["ok", "missing"].includes(k) ? "#fff" : "#0b0b0b";
    it.appendChild(sw); it.appendChild(document.createTextNode(s2.label)); leg.appendChild(it); });
  c.appendChild(leg);
  const cs = 16, gap = 2, left = 190, top = 46;
  const W = left + H.dates.length * (cs + gap) + 10, Hh = top + H.rows.length * (cs + gap) + 10;
  const svg = sv("svg", {width: W, height: Hh, role: "img", "aria-label": "Reliability heatmap"});
  H.dates.forEach((d, j) => {
    if (j % 5 === 0 || j === H.dates.length - 1) {
      const x = left + j * (cs + gap) + cs / 2;
      svg.appendChild(sv("text", {x: x, y: top - 8, transform: "rotate(-55 " + x + " " + (top - 8) + ")"}, d.slice(5)));
    }
  });
  H.rows.forEach((r, i) => {
    const y = top + i * (cs + gap);
    svg.appendChild(sv("text", {x: left - 8, y: y + cs - 4, "text-anchor": "end", class: "ink2"}, r.slot + "  " + r.label));
    r.cells.forEach(([code, note], j) => {
      const x = left + j * (cs + gap); const st = STATES[code] || STATES.none;
      const g = sv("g", {tabindex: 0});
      const rect = sv("rect", {x: x, y: y, width: cs, height: cs, rx: 3, fill: "var(" + st.color + ")"});
      g.appendChild(rect);
      if (st.glyph) g.appendChild(sv("text", {x: x + cs / 2, y: y + cs - 4, "text-anchor": "middle",
        style: "fill:" + (["ok", "missing"].includes(code) ? "#fff" : "#0b0b0b") + ";font-size:10px;font-weight:700"}, st.glyph));
      const hit = sv("rect", {x: x - 1, y: y - 1, width: cs + 2, height: cs + 2, fill: "transparent"});
      g.appendChild(hit);
      const lines = [[st.label, r.label + " · " + H.dates[j]]]; if (note) lines.push([null, note]);
      g.addEventListener("pointermove", ev => showTip(ev, lines)); g.addEventListener("pointerleave", hideTip);
      g.addEventListener("focus", () => { const b = rect.getBoundingClientRect(); showTip({clientX: b.right, clientY: b.bottom}, lines); });
      g.addEventListener("blur", hideTip);
      svg.appendChild(g);
    });
  });
  const w = el("div", {class: "scroll"}); w.appendChild(svg); c.appendChild(w);
  const rows = H.rows.map(r => {
    const counts = {}; r.cells.forEach(([k]) => counts[k] = (counts[k] || 0) + 1);
    return [r.slot, r.label, counts.ok || 0, counts.degraded || 0, counts.late || 0, counts.missing || 0, counts.skipped || 0];
  });
  tableView(c, ["Slot", "Routine", "OK", "Degraded", "Late", "Missing", "Skipped"], rows, "Show the counts as a table");
}

/* ---------------------------------------------------------------- Trends */
function rateChart(parent, title, sub, rows, yLabel) {
  const c = card(parent, title, sub);
  const W = 360, Hh = 190, m = {l: 38, r: 46, t: 12, b: 30};
  const pw = W - m.l - m.r, ph = Hh - m.t - m.b;
  const svg = sv("svg", {width: "100%", viewBox: "0 0 " + W + " " + Hh, role: "img", "aria-label": title});
  const n = rows.length; if (!n) { c.appendChild(el("p", {class: "muted"}, "No data.")); return; }
  const x = i => m.l + (n === 1 ? pw / 2 : i * pw / (n - 1)); const y = v => m.t + ph * (1 - v);
  [0, 0.25, 0.5, 0.75, 1].forEach(v => {
    svg.appendChild(sv("line", {x1: m.l, x2: m.l + pw, y1: y(v), y2: y(v), stroke: "var(--grid)", "stroke-width": 1}));
    svg.appendChild(sv("text", {x: m.l - 6, y: y(v) + 4, "text-anchor": "end"}, Math.round(v * 100) + "%"));
  });
  rows.forEach((r, i) => { if (i % 2 === 0 || i === n - 1) svg.appendChild(sv("text", {x: x(i), y: Hh - 10, "text-anchor": "middle"}, r.week.slice(5))); });
  const band = rows.map((r, i) => x(i) + "," + y(r.hi)).concat(rows.slice().reverse().map((r, k) => x(n - 1 - k) + "," + y(r.lo)));
  svg.appendChild(sv("polygon", {points: band.join(" "), fill: "var(--series)", "fill-opacity": 0.10}));
  svg.appendChild(sv("polyline", {points: rows.map((r, i) => x(i) + "," + y(r.rate)).join(" "), fill: "none",
    stroke: "var(--series)", "stroke-width": 2, "stroke-linejoin": "round", "stroke-linecap": "round"}));
  rows.forEach((r, i) => svg.appendChild(sv("circle", {cx: x(i), cy: y(r.rate), r: 4, stroke: "var(--surface)", "stroke-width": 2,
    fill: r.thin ? "var(--surface)" : "var(--series)", style: r.thin ? "stroke:var(--series)" : ""})));
  const last = rows[n - 1];
  svg.appendChild(sv("text", {x: x(n - 1) + 8, y: y(last.rate) + 4, class: "lab"}, pct(last.rate)));
  const cross = sv("line", {y1: m.t, y2: m.t + ph, stroke: "var(--axis)", "stroke-width": 1, visibility: "hidden"});
  svg.appendChild(cross);
  const hit = sv("rect", {x: m.l - 10, y: m.t, width: pw + 20, height: ph, fill: "transparent", tabindex: 0});
  function at(i, ev) {
    const r = rows[i]; cross.setAttribute("x1", x(i)); cross.setAttribute("x2", x(i)); cross.setAttribute("visibility", "visible");
    showTip(ev, [[pct(r.rate), yLabel + " · " + r.week], [null, "95% interval " + pct(r.lo) + "–" + pct(r.hi)],
                 [null, "n = " + r.n + (r.thin ? " (thin week - do not compare)" : "")]]);
  }
  hit.addEventListener("pointermove", ev => {
    const b = svg.getBoundingClientRect(); const px = (ev.clientX - b.left) * W / b.width;
    const i = Math.max(0, Math.min(n - 1, Math.round((px - m.l) / (pw / Math.max(1, n - 1)))));
    at(i, ev); });
  hit.addEventListener("pointerleave", () => { hideTip(); cross.setAttribute("visibility", "hidden"); });
  svg.appendChild(hit);
  c.appendChild(svg);
  c.appendChild(el("div", {class: "legend"}, "Line: weekly rate · band: 95% interval · hollow dot: thin week (n < " + D.min_n + ")"));
  tableView(c, ["Week", "n", "Rate", "95% interval", "Thin"], rows.map(r => [r.week, r.n, pct(r.rate), pct(r.lo) + "–" + pct(r.hi), r.thin ? "yes" : ""]));
}
function loadChart(parent) {
  const rows = D.load;
  const c = card(parent, "Reading load — words of narrative markdown per session",
    "How much the fleet asks a reader to read per trading session. The shared layout rule of 2026-12-27 aims to bring this down; this chart is its measure. It says nothing about whether the words are useful.");
  const W = 900, Hh = 220, m = {l: 48, r: 60, t: 14, b: 30};
  const pw = W - m.l - m.r, ph = Hh - m.t - m.b; const n = rows.length; if (!n) return;
  const max = Math.max(...rows.map(r => r.words)); const top = Math.ceil(max / 50000) * 50000;
  const svg = sv("svg", {width: "100%", viewBox: "0 0 " + W + " " + Hh, role: "img", "aria-label": "Reading load",
                         style: "max-width:" + W + "px"});
  const band = pw / n; const bw = Math.min(24, band - 2); const y = v => m.t + ph * (1 - v / top);
  for (let v = 0; v <= top; v += 50000) {
    svg.appendChild(sv("line", {x1: m.l, x2: m.l + pw, y1: y(v), y2: y(v), stroke: "var(--grid)", "stroke-width": 1}));
    svg.appendChild(sv("text", {x: m.l - 6, y: y(v) + 4, "text-anchor": "end"}, compact(v)));
  }
  let imax = 0; rows.forEach((r, i) => { if (r.words > rows[imax].words) imax = i; });
  rows.forEach((r, i) => {
    const x0 = m.l + i * band + (band - bw) / 2, y0 = y(r.words), h = Math.max(0, m.t + ph - y0), rr = Math.min(4, h, bw / 2);
    const p = "M" + x0 + "," + (m.t + ph) + " V" + (y0 + rr) + " Q" + x0 + "," + y0 + " " + (x0 + rr) + "," + y0 +
      " H" + (x0 + bw - rr) + " Q" + (x0 + bw) + "," + y0 + " " + (x0 + bw) + "," + (y0 + rr) + " V" + (m.t + ph) + " Z";
    const g = sv("g", {tabindex: 0}); g.appendChild(sv("path", {d: p, fill: "var(--series)"}));
    g.appendChild(sv("rect", {x: m.l + i * band, y: m.t, width: band, height: ph, fill: "transparent"}));
    const lines = [[r.words.toLocaleString() + " words", r.date], [null, r.files + " files · ≈ " + r.minutes + " min at 250 wpm"]];
    g.addEventListener("pointermove", ev => showTip(ev, lines)); g.addEventListener("pointerleave", hideTip);
    svg.appendChild(g);
    if (i % 5 === 0) svg.appendChild(sv("text", {x: x0 + bw / 2, y: Hh - 10, "text-anchor": "middle"}, r.date.slice(5)));
    if (i === imax || i === n - 1) svg.appendChild(sv("text", {x: x0 + bw / 2, y: y0 - 6, "text-anchor": "middle", class: "lab"}, compact(r.words)));
  });
  svg.appendChild(sv("line", {x1: m.l, x2: m.l + pw, y1: m.t + ph, y2: m.t + ph, stroke: "var(--axis)", "stroke-width": 1}));
  c.appendChild(svg);
  tableView(c, ["Session", "Files", "Words", "Minutes at 250 wpm"], rows.map(r => [r.date, r.files, r.words.toLocaleString(), r.minutes]));
}
function renderTrends() {
  const s = document.getElementById("tab-trends");
  s.appendChild(el("p", {class: "sub"}, "Weekly rates re-read from the derived views, each with its sample size and a 95% Wilson interval. Two weeks whose intervals overlap are not shown to differ. Source: derived/scorecard.md."));
  const g = el("div", {class: "grid2"}); s.appendChild(g);
  rateChart(g, "Fleet reliability", "Scheduled routine-days published (holidays and pre-onset days excluded).", D.trends.reliability, "published");
  rateChart(g, "Thesis HELD rate (invalidation contract)", "Share of judged names whose published invalidation level held next session. A risk line, not a prediction - a low rate is not a wrong brief.", D.trends.thesis, "HELD");
  rateChart(g, "Setup journal — next close up", "Share of published Tier-A/Stalk setups whose next session closed above the observation close. 50% is a coin.", D.trends.setups, "closed up");
  rateChart(g, "Settle drift — moved > 1 pp", "EU/UK rows more than a point away from the 08:00 ET print by the 12:15 ET settle. Understates fading (rows that left the table are not counted).", D.trends.drift, "moved > 1 pp");
  loadChart(s);
}

/* ---------------------------------------------------------------- Names */
function renderNames() {
  const s = document.getElementById("tab-names");
  const N = D.names; const idx = {}; N.cols.forEach((c, i) => idx[c] = i);
  const by = {};
  N.rows.forEach(r => { (by[r[idx.ticker]] = by[r[idx.ticker]] || []).push(r); });
  const summary = Object.keys(by).map(t => {
    const rs = by[t].slice().sort((a, b) => a[0] < b[0] ? -1 : 1); const last = rs[rs.length - 1];
    return {t: t, rows: rs, sessions: rs.length, last: last[idx.date], maxr: Math.max(...rs.map(r => r[idx.pre_mkt_routines])),
            boards: rs.filter(r => r[idx.boards]).length, pm: last[idx.pre_mkt_pct], sc: last[idx.settled_pct]};
  }).sort((a, b) => b.sessions - a.sessions || (a.last < b.last ? 1 : -1));
  const c = card(s, "Names", "Every name the fleet put on a Tier-A/Focus/Stalk board, that two or more pre-market routines published, or that moved 15%+ pre-market. Click a row for its sessions. A count of appearances, not a judgement.");
  const inp = el("input", {type: "search", placeholder: "Search a ticker", "aria-label": "Search a ticker"});
  c.appendChild(inp);
  const detail = el("div"); const t = el("table"); const wrap = el("div", {class: "scroll"}); wrap.appendChild(t);
  c.appendChild(wrap); c.appendChild(detail);
  function drill(x) {
    detail.replaceChildren();
    const d = card(detail, x.t + " — " + x.sessions + " session(s)", "Copied from derived/<date>/ledger.jsonl. Settled % is us-eod's close-to-close change.");
    const tb = el("table"); const h = el("tr");
    ["Session", "Pre-mkt routines", "Boards", "In-play tier", "Pre-mkt %", "Settled %", "Seen by", "First catalyst"].forEach(v => h.appendChild(el("th", {}, v)));
    tb.appendChild(h);
    x.rows.slice().reverse().forEach(r => { const tr = el("tr");
      [r[idx.date], r[idx.pre_mkt_routines], r[idx.boards], r[idx.in_play_tier], sgn(r[idx.pre_mkt_pct]), sgn(r[idx.settled_pct]),
       (r[idx.seen_by] || "").split(",").join(", "), r[idx.catalyst] || "—"].forEach(v => tr.appendChild(el("td", {}, v)));
      tb.appendChild(tr); });
    const w = el("div", {class: "scroll"}); w.appendChild(tb); d.appendChild(w);
    detail.scrollIntoView({behavior: "smooth", block: "start"});
  }
  function draw(q) {
    t.replaceChildren(); const h = el("tr");
    [["Ticker", ""], ["Sessions", "num"], ["Last seen", ""], ["Max pre-mkt routines", "num"], ["Sessions on a board", "num"], ["Last pre-mkt %", "num"], ["Last settled %", "num"]]
      .forEach(([v, k]) => h.appendChild(el("th", {class: k}, v)));
    t.appendChild(h);
    const list = summary.filter(x => !q || x.t.includes(q.toUpperCase())).slice(0, 300);
    list.forEach(x => { const tr = el("tr", {class: "click", tabindex: 0});
      [[x.t, ""], [x.sessions, "num"], [x.last, ""], [x.maxr, "num"], [x.boards, "num"], [sgn(x.pm), "num"], [sgn(x.sc), "num"]]
        .forEach(([v, k]) => tr.appendChild(el("td", {class: k}, v)));
      tr.addEventListener("click", () => drill(x)); tr.addEventListener("keydown", e => { if (e.key === "Enter") drill(x); });
      t.appendChild(tr); });
    if (!list.length) { const tr = el("tr"); tr.appendChild(el("td", {colspan: 7}, "No name matches.")); t.appendChild(tr); }
  }
  inp.addEventListener("input", () => draw(inp.value.trim()));
  draw("");
}

/* ---------------------------------------------------------------- shell */
document.getElementById("meta").textContent = "built " + D.built + (D.today ? " · latest session " + D.today.date : "") + " · read-only, no trade language";
const TABS = [["today", "Today"], ["reliability", "Reliability"], ["trends", "Trends"], ["names", "Names"]];
const nav = document.getElementById("tabs");
TABS.forEach(([k, l], i) => {
  const b = el("button", {role: "tab", "aria-selected": i === 0 ? "true" : "false", type: "button"}, l);
  b.addEventListener("click", () => {
    TABS.forEach(([k2]) => document.getElementById("tab-" + k2).hidden = k2 !== k);
    nav.querySelectorAll("button").forEach(x => x.setAttribute("aria-selected", x === b ? "true" : "false"));
    location.hash = k; });
  nav.appendChild(b);
});
document.getElementById("theme").addEventListener("click", () => {
  const r = document.documentElement; const dark = r.dataset.theme ? r.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  r.dataset.theme = dark ? "light" : "dark"; });
renderToday(); renderReliability(); renderTrends(); renderNames();
if (location.hash) { const b = [...nav.querySelectorAll("button")][TABS.findIndex(t => t[0] === location.hash.slice(1))]; if (b) b.click(); }
</script>
</body>
</html>
"""


def render(data):
    blob = json.dumps(data, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    return TEMPLATE.replace("__DATA__", blob)


def main(argv):
    data = build()
    if "--check" in argv:
        print("dashboard: %d heatmap rows x %d sessions, %d name rows"
              % (len(data["heatmap"]["rows"]), len(data["heatmap"]["dates"]), len(data["names"]["rows"])))
        return 0
    st = J.write_if_changed(os.path.join(J.REPO, OUT), render(data))
    print("dashboard/index.html %s (%d name rows, %d KB)"
          % (st, len(data["names"]["rows"]), len(render(data)) // 1024))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
