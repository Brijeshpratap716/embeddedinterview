"""Render authored dry-run states as accessible, responsive HTML/SVG diagrams."""
import html

KINDS = {"b", "a", "l", "d", "s", "q", "m", "f", "v", "t", "h", "bars"}
INDEXED = {"a", "q", "m", "b", "bars"}


def esc(value):
    return html.escape(str(value), quote=True)


def token(value):
    if value and value[0] in "*+!":
        return {"*": "active", "+": "done", "!": "warn"}[value[0]], value[1:].strip()
    if value in ("_", "empty"):
        return "empty", "·" if value == "_" else "empty"
    return "", value


def validate_traces(traces, slugs):
    if set(traces) != set(slugs):
        raise ValueError(f"Visual trace coverage mismatch: missing={set(slugs) - set(traces)}, extra={set(traces) - set(slugs)}")
    for slug, frames in traces.items():
        if len(frames) < 3:
            raise ValueError(f"Too few visual frames: {slug}")
        for frame in frames:
            if not frame["note"] or not frame["lanes"]:
                raise ValueError(f"Empty visual frame: {slug}")
            for lane in frame["lanes"]:
                if not lane["label"] or lane["kind"] not in KINDS or not lane["values"] or not all(isinstance(v, str) and v for v in lane["values"]):
                    raise ValueError(f"Invalid visual lane: {slug} {lane}")
                if lane["kind"] == "b" and any(token(v)[1] not in ("0", "1") for v in lane["values"]):
                    raise ValueError(f"Invalid bit lane: {slug}")
                if lane["kind"] == "bars" and any(not token(v)[1].isdigit() for v in lane["values"]):
                    raise ValueError(f"Invalid bar height: {slug}")


def render_tree(lanes):
    """Tree levels use explicit empty slots, indexed from left to right."""
    levels = [lane["values"] for lane in lanes]
    depth = len(levels)
    width = max(320, 84 * 2 ** (depth - 1))
    height = 65 * depth + 12
    pos = {}
    for level, values in enumerate(levels):
        for index, value in enumerate(values):
            status, label = token(value)
            if status != "empty":
                pos[level, index] = ((index + .5) * width / 2 ** level, 26 + level * 65, status, label)
    parts = [f'<svg class="dr-tree" viewBox="0 0 {width} {height}" role="img" aria-label="Tree diagram">']
    for (level, index), (x, y, status, label) in pos.items():
        if level and (level - 1, index // 2) in pos:
            px, py, _, _ = pos[level - 1, index // 2]
            parts.append(f'<line x1="{px}" y1="{py}" x2="{x}" y2="{y}"/>')
    for x, y, status, label in pos.values():
        parts.append(f'<g class="dr-tree-node {status}"><circle cx="{x}" cy="{y}" r="20"/><text x="{x}" y="{y + 5}" text-anchor="middle">{esc(label)}</text></g>')
    parts.append("</svg>")
    return "".join(parts)


def render_lane(lane, previous=None):
    kind, label, values = lane["kind"], lane["label"], lane["values"]
    old = previous["values"] if previous and previous["kind"] == kind else []
    cells = []
    for i, value in enumerate(values):
        status, val = token(value)
        old_val = token(old[i])[1] if i < len(old) else None
        changed = old_val is not None and val != old_val
        if not status and changed:
            status = "active"
        if kind == "b" and not status and val == "1":
            status = "one"
        if kind in INDEXED:
            index = len(values) - 1 - i + lane.get("base", 0) if kind == "b" else i
            idx = f'<span class="dr-index">{index}</span>'
        else:
            idx = ""
        marker = ' data-changed="true"' if changed else ""
        if kind == "bars":
            height = 8 + 88 * int(val) / max(1, *(int(token(v)[1]) for v in values))
            cell = f'<span class="dr-bar-wrap">{idx}<span class="dr-bar {status}" style="height:{height:.0f}px"><span>{esc(val)}</span></span></span>'
        else:
            cell = f'<span class="dr-unit">{idx}<span class="dr-cell {status}"{marker}>{esc(val)}</span></span>'
        cells.append(cell)
        if kind in ("l", "d", "f") and i + 1 < len(values):
            arrow = "↔" if kind == "d" else "→"
            cells.append(f'<span class="dr-arrow" aria-hidden="true">{arrow}</span>')
    return f'<div class="dr-lane"><div class="dr-label">{esc(label)}</div><div class="dr-lane-values dr-kind-{kind}">{"".join(cells)}</div></div>'


def render_visual_trace(slug, frames):
    parts = []
    previous = {}
    for i, frame in enumerate(frames):
        lanes = frame["lanes"]
        diagrams = []
        tree_lanes = []
        for lane in lanes:
            if lane["kind"] == "t":
                tree_lanes.append(lane)
            else:
                diagrams.append(render_lane(lane, previous.get(lane["label"])))
        if tree_lanes:
            diagrams.append('<div class="dr-lane"><div class="dr-label">Tree structure</div>' + render_tree(tree_lanes) + '</div>')
        previous = {lane["label"]: lane for lane in lanes}
        hidden = " hidden" if i else ""
        parts.append(f'<div class="dr-frame"{hidden}><p class="dr-note">{esc(frame["note"])}</p><div class="dr-diagram">{"".join(diagrams)}</div></div>')
    total = len(frames)
    dots = "".join(f'<button type="button" class="dr-dot" data-dr-jump="{i}" aria-label="Go to step {i + 1}" aria-current="{"step" if i == 0 else "false"}">{i + 1}</button>' for i in range(total))
    return f"""
<div class="dr-player" data-dr-slug="{esc(slug)}" role="group" aria-label="Interactive visual dry run">
  <div class="dr-header"><strong>Visual dry run</strong><span class="dr-counter" aria-live="polite">Step 1 of {total}</span></div>
  <p class="dr-help">Follow the algorithm one step at a time, or play the full animation.</p>
  <div class="dr-legend"><span><i class="active"></i> Current / changed</span><span><i class="done"></i> Confirmed</span><span><i class="warn"></i> Rejected / error</span></div>
  <div class="dr-viewport">{"".join(parts)}</div>
  <div class="dr-steps" aria-label="Jump to step">{dots}</div>
  <div class="dr-controls">
    <button type="button" data-dr-action="restart" aria-label="Restart animation">↺ Restart</button>
    <button type="button" data-dr-action="prev" disabled>← Previous</button>
    <button type="button" data-dr-action="play" aria-pressed="false">▶ Play</button>
    <button type="button" data-dr-action="next">Next →</button>
  </div>
  <noscript><p>Enable JavaScript for animation controls. The complete written dry run is below.</p></noscript>
</div>
"""
