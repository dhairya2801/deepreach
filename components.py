"""HTML component builders.

Every function is pure: data in, markup out. Nothing renders here — `app.py`
composes the page and hands the strings to Streamlit.
"""

from html import escape
from typing import Iterable, NamedTuple, Sequence

import pandas as pd

from data import EvidencePath

BAR_SEGMENTS = 32


class Stat(NamedTuple):
    label: str
    value: str
    unit: str = ""
    alert: bool = False


def package_id(name: str, version: str) -> str:
    """Name in ink, version stepped back. Space Mono's '@' crowds at small sizes."""
    return (
        f'<span class="nd-pkg__name">{escape(name)}</span>'
        f'<span class="nd-pkg__version">{escape(version)}</span>'
    )


def masthead(mark: str, snapshot: str) -> str:
    return (
        '<div class="nd-masthead">'
        f'<span class="nd-masthead__mark">{escape(mark)}</span>'
        f'<span class="nd-label nd-label--quiet">DEPENDENTS SNAPSHOT {escape(snapshot)}</span>'
        "</div>"
    )


def hero(question: str, figure: str, caption: str, stats: Sequence[Stat]) -> str:
    """Primary layer: one number, oversized, with its evidence stacked beside it."""
    rows = "".join(
        '<div class="nd-stat">'
        f'<span class="nd-label">{escape(stat.label)}</span>'
        f'<span class="nd-stat__value{" nd-stat__value--alert" if stat.alert else ""}">'
        f"{escape(stat.value)}"
        f'{f"<span class=nd-stat__unit>{escape(stat.unit)}</span>" if stat.unit else ""}'
        "</span>"
        "</div>"
        for stat in stats
    )
    return (
        '<div class="nd-hero">'
        "<div>"
        f'<p class="nd-hero__question">{question}</p>'
        f'<div class="nd-hero__figure">{escape(figure)}</div>'
        f'<div class="nd-hero__caption">{caption}</div>'
        "</div>"
        f'<div class="nd-stats">{rows}</div>'
        "</div>"
    )


def section(label: str, title: str, note: str = "") -> str:
    body = f'<p class="nd-section__note">{note}</p>' if note else ""
    return (
        '<div class="nd-section">'
        f'<div class="nd-label">{escape(label)}</div>'
        f'<h2 class="nd-section__title">{escape(title)}</h2>'
        f"{body}"
        "</div>"
    )


def agent_trace(steps: Iterable[str]) -> str:
    cells = "".join(
        '<div class="nd-trace__step">'
        f'<span class="nd-trace__index">{index:02d}</span>'
        f'<span class="nd-trace__text">{escape(step)}</span>'
        "</div>"
        for index, step in enumerate(steps, start=1)
    )
    return f'<div class="nd-trace">{cells}</div>'


def _segments(direct: int, total: int, scale: int) -> str:
    """Direct reach in ink, hidden reach in red, unreached ecosystem empty."""
    filled = round(total / scale * BAR_SEGMENTS)
    visible = max(1, round(direct / scale * BAR_SEGMENTS)) if direct else 0
    visible = min(visible, filled)

    classes = (
        ["nd-reach__seg--direct"] * visible
        + ["nd-reach__seg--hidden"] * (filled - visible)
        + ["nd-reach__seg--empty"] * (BAR_SEGMENTS - filled)
    )
    return "".join(f'<div class="nd-reach__seg {cls}"></div>' for cls in classes)


def reach_bars(frame: pd.DataFrame) -> str:
    scale = int(frame["Total downstream"].max())
    rows = "".join(
        '<div class="nd-reach__row">'
        '<div class="nd-reach__head">'
        f'<span class="nd-reach__name">{package_id(row["Package"], row["Version"])}</span>'
        '<span class="nd-reach__numbers">'
        f'{row["Direct"]} visible &nbsp;/&nbsp; <b>{row["Total downstream"]} total</b>'
        "</span>"
        "</div>"
        '<div class="nd-reach__bar">'
        f'{_segments(int(row["Direct"]), int(row["Total downstream"]), scale)}'
        "</div>"
        "</div>"
        for _, row in frame.iterrows()
    )
    legend = (
        '<div class="nd-legend">'
        '<span class="nd-legend__item">'
        '<span class="nd-legend__swatch" style="background:var(--text-display)"></span>'
        '<span class="nd-label">VISIBLE DIRECT</span></span>'
        '<span class="nd-legend__item">'
        '<span class="nd-legend__swatch" style="background:var(--accent)"></span>'
        '<span class="nd-label">HIDDEN TRANSITIVE</span></span>'
        '<span class="nd-legend__item">'
        '<span class="nd-legend__swatch" style="background:var(--empty)"></span>'
        '<span class="nd-label">NOT REACHED</span></span>'
        "</div>"
    )
    return f'<div class="nd-reach">{rows}</div>{legend}'


def split(panes: Sequence[tuple[str, str, Sequence[tuple[str, str]]]]) -> str:
    """Two-pane comparison: label, lede, then monospace key/value pairs."""
    rendered = "".join(
        '<div class="nd-split__pane">'
        f'<div class="nd-label">{escape(label)}</div>'
        f'<p class="nd-split__lede">{escape(lede)}</p>'
        + "".join(
            f'<div class="nd-split__pair"><span>{escape(key)}</span>'
            f"<span>{escape(value)}</span></div>"
            for key, value in pairs
        )
        + "</div>"
        for label, lede, pairs in panes
    )
    return f'<div class="nd-split">{rendered}</div>'


def ranked_table(frame: pd.DataFrame, lead: str) -> str:
    headers = [
        "Package",
        "Direct",
        "Total",
        "Hidden",
        "Indirect %",
        "Expansion",
        "Max depth",
    ]
    head = "".join(f"<th>{escape(header)}</th>" for header in headers)

    body = ""
    for _, row in frame.iterrows():
        is_lead = row["Package"] == lead
        body += (
            f'<tr data-lead="{str(is_lead).lower()}">'
            f'<td>{package_id(row["Package"], row["Version"])}</td>'
            f'<td>{row["Direct"]}</td>'
            f'<td>{row["Total downstream"]}</td>'
            f'<td data-hidden="true">{row["Hidden"]}</td>'
            f'<td>{row["Indirect %"]:.2f}</td>'
            f'<td>{row["Expansion"]:.2f}×</td>'
            f'<td>{row["Max depth"]}</td>'
            "</tr>"
        )
    return f'<table class="nd-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def evidence_paths(paths: Iterable[EvidencePath]) -> str:
    rendered = ""
    for path in paths:
        *hops, sink = path.chain
        chain = ""
        for hop in hops:
            chain += (
                f'<span class="nd-path__hop">{escape(hop)}</span>'
                '<span class="nd-path__arrow">→</span>'
            )
        chain += f'<span class="nd-path__sink">{escape(sink)}</span>'
        rendered += f'<div class="nd-path">{chain}</div>'
    return rendered


def action(tag: str, body: str) -> str:
    return (
        '<div class="nd-action">'
        f'<div class="nd-action__tag">[ {escape(tag)} ]</div>'
        f'<p class="nd-action__body">{body}</p>'
        "</div>"
    )
