"""DeepReach — dependency blind-spot investigator.

Page composition only. Tokens live in `theme`, markup in `components`,
figures in `charts`, and the investigation results in `data`.
"""

import streamlit as st

import charts
import components as ui
import data
import theme
from components import Stat

st.set_page_config(page_title="DeepReach", layout="wide", page_icon="◼")

theme.apply()

frame = data.load_frame()
lead = data.headline_row(frame)

html = st.markdown  # every block below is markup; keep the call site quiet


def block(markup: str) -> None:
    html(markup, unsafe_allow_html=True)


block(ui.masthead("DEEPREACH", data.SNAPSHOT_ID))

block(
    ui.hero(
        question=(
            "Which NPM packages are hidden ecosystem chokepoints that "
            "direct-dependency monitoring would overlook?"
        ),
        figure=f'{lead["Expansion"]:.0f}×',
        caption=(
            f'<b>{ui.package_id(str(lead["Package"]), str(lead["Version"]))}</b>'
            f' reaches {int(lead["Total downstream"])} downstream nodes.<br>'
            f'A direct-only system sees {int(lead["Direct"])}.'
        ),
        stats=[
            Stat("Visible direct", str(int(lead["Direct"])), "NODES"),
            Stat("Total downstream", str(int(lead["Total downstream"])), "NODES"),
            Stat("Hidden downstream", str(int(lead["Hidden"])), "NODES", alert=True),
            Stat("Indirect reach", f'{lead["Indirect %"]:.2f}', "%", alert=True),
            Stat("Maximum depth", str(int(lead["Max depth"])), "HOPS"),
        ],
    )
)

block(
    ui.section(
        "Method",
        "How the agent got here",
        "CRAFT-generated analysis over the <code>DEPS_DEV_V1.DEPENDENTS</code> graph, "
        "comparing visible direct usage against total transitive reach. Results describe "
        "the provided dataset snapshot, not the entire live NPM ecosystem.",
    )
)
block(ui.agent_trace(data.AGENT_STEPS))

block(
    ui.section(
        "Contrast",
        "Why this is surprising",
        "Ranked by direct dependents, <code>tslib</code> looks more than fourteen times "
        "the package <code>inherits</code> is. Ranked by true reach, they are near-twins.",
    )
)
block(
    ui.split(
        [
            (
                "What a direct-only system sees",
                "tslib appears 14× larger.",
                [("tslib", "43 direct"), ("inherits", "3 direct")],
            ),
            (
                "What DeepReach discovers",
                "Their true ecosystem reach is almost the same.",
                [("tslib", "97 downstream"), ("inherits", "87 downstream")],
            ),
        ]
    )
)

block(
    ui.section(
        "Reach",
        "Visible usage versus total reach",
        "Each bar is one package, scaled to the widest reach in the set. "
        "Black is what dependency monitoring sees. Red is what it misses.",
    )
)
block(
    ui.reach_bars(
        frame[frame["Package"].isin(data.COMPARISON_PACKAGES)].sort_values(
            "Total downstream", ascending=False
        )
    )
)

block(
    ui.section(
        "Distribution",
        "Chokepoints sit far above their visible footprint",
        "Marker area is hidden downstream reach. The dashed line is where a package's "
        "total reach equals its direct reach — everything above it is a blind spot.",
    )
)
st.plotly_chart(
    charts.blind_spot_scatter(frame, label=set(data.COMPARISON_PACKAGES)),
    use_container_width=True,
    config={"displayModeBar": False},
)

block(ui.section("Ranking", "Ranked blind spots"))
block(ui.ranked_table(frame, lead=str(lead["Package"])))

block(
    ui.section(
        "Evidence",
        "Representative dependency paths",
        "Each chain ends at the chokepoint. No consumer at the head of these paths "
        "declared it.",
    )
)
block(ui.evidence_paths(data.EVIDENCE_PATHS))

block(ui.section("Outcome", "Recommended action"))
block(
    ui.action(
        "ACTION",
        "Do not prioritize foundational packages using direct-dependent counts alone. "
        "Add <b>inherits</b>, <b>js-tokens</b>, and <b>graceful-fs</b> to dependency "
        "monitoring and contingency planning — more than 90% of their observed "
        "downstream reach is hidden transitively.",
    )
)

with st.expander("METHODOLOGY AND DATA-QUALITY CORRECTION"):
    st.markdown(
        """
CRAFT revealed that some `Dependent.Name` values contain serialized dependency paths,
such as `cordova-lib>5.4.1>cordova-registry-mapper>tape>glob`. Counting the full
strings would over-count packages reached through multiple paths, so DeepReach
canonicalizes each value using its final path segment before calculating unique
downstream package nodes.

The investigation also filters on `DependentIsHighestReleaseWithResolution = true`
to reduce historical package-version noise.
"""
    )
