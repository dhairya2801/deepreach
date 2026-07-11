"""Investigation dataset and derived frames.

Source: CRAFT-generated analysis over the DEPS_DEV_V1.DEPENDENTS graph.
"""

from typing import NamedTuple

import pandas as pd

SNAPSHOT_ID = "1726520453364153"

COLUMNS = [
    "Package",
    "Version",
    "Direct",
    "Total downstream",
    "Hidden",
    "Indirect %",
    "Expansion",
    "Max depth",
]

ROWS = [
    ["inherits", "2.0.4", 3, 87, 84, 96.55, 29.00, 7],
    ["js-tokens", "4.0.0", 2, 69, 67, 97.10, 34.50, 8],
    ["graceful-fs", "4.2.11", 6, 72, 66, 91.67, 12.00, 7],
    ["util-deprecate", "1.0.2", 2, 63, 61, 96.83, 31.50, 10],
    ["safe-buffer", "5.2.1", 4, 62, 58, 93.55, 15.50, 7],
    ["tslib", "2.7.0", 43, 97, 54, 55.67, 2.26, 8],
    ["isarray", "1.0.0", 2, 50, 48, 96.00, 25.00, 12],
    ["function-bind", "1.1.2", 4, 51, 47, 92.16, 12.75, 10],
    ["readable-stream", "3.6.2", 2, 43, 41, 95.35, 21.50, 6],
    ["lodash", "4.17.21", 8, 37, 29, 78.38, 4.63, 5],
    ["react", "18.3.1", 13, 31, 18, 58.06, 2.38, 3],
]

AGENT_STEPS = [
    "Inspect the dependency schema",
    "Select the latest available DEPENDENTS snapshot",
    "Filter to highest successfully resolved dependent releases",
    "Decode path-encoded values inside the Dependent VARIANT",
    "Canonicalize package identities using the final path segment",
    "Compare direct reach against total transitive reach",
    "Rank packages by hidden reach and amplification",
]

COMPARISON_PACKAGES = [
    "inherits",
    "tslib",
    "js-tokens",
    "graceful-fs",
    "lodash",
    "react",
]


class EvidencePath(NamedTuple):
    package: str
    chain: tuple[str, ...]


EVIDENCE_PATHS = (
    EvidencePath(
        "inherits",
        ("@winglang/sdk", "cdktf", "lazystream", "readable-stream", "inherits"),
    ),
    EvidencePath(
        "inherits",
        ("cordova-lib", "cordova-registry-mapper", "tape", "glob", "inherits"),
    ),
    EvidencePath(
        "inherits",
        ("npm5", "sorted-union-stream", "stream-iterate", "inherits"),
    ),
    EvidencePath("tslib", ("ut-tools", "@stoplight/spectral-formats", "tslib")),
    EvidencePath("graceful-fs", ("jshtml-to-pdf", "puppeteer-core", "graceful-fs")),
)


def load_frame() -> pd.DataFrame:
    """Return the investigation results, ranked by hidden downstream reach."""
    frame = pd.DataFrame(ROWS, columns=COLUMNS)
    frame["Package version"] = frame["Package"] + "@" + frame["Version"]
    return frame.sort_values("Hidden", ascending=False).reset_index(drop=True)


def headline_row(frame: pd.DataFrame) -> pd.Series:
    """The single package the investigation is about."""
    return frame[frame["Package"] == "inherits"].iloc[0]
