import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="DeepReach",
    page_icon="🔎",
    layout="wide",
)

st.title("🔎 DeepReach")
st.subheader("Dependency Blind-Spot Investigator")

st.markdown(
    """
**Investigation:** Which NPM packages are hidden ecosystem chokepoints that
direct-dependency monitoring would overlook?

DeepReach uses CRAFT-generated analysis over the `DEPS_DEV_V1.DEPENDENTS`
graph to compare visible direct usage with total transitive reach.
"""
)

data = [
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

columns = [
    "Package",
    "Version",
    "Direct",
    "Total downstream",
    "Hidden",
    "Indirect %",
    "Expansion",
    "Max depth",
]

df = pd.DataFrame(data, columns=columns)
df["Package version"] = df["Package"] + "@" + df["Version"]

st.info(
    "Validated CRAFT result · Latest available DEPENDENTS snapshot: "
    "`1726520453364153` · Results represent the provided dataset snapshot, "
    "not the entire live NPM ecosystem."
)

st.markdown("### Agent investigation")

steps = [
    "Inspect the dependency schema",
    "Select the latest available DEPENDENTS snapshot",
    "Filter to highest successfully resolved dependent releases",
    "Decode path-encoded values inside the Dependent VARIANT",
    "Canonicalize package identities using the final path segment",
    "Compare direct reach against total transitive reach",
    "Rank packages by hidden reach and amplification",
]

for index, step in enumerate(steps, start=1):
    st.markdown(f"**{index}.** {step}")

st.markdown("---")
st.markdown("## Main finding: `inherits@2.0.4`")

c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Visible direct", "3")
c2.metric("Total downstream", "87")
c3.metric("Hidden downstream", "84")
c4.metric("Amplification", "29×")
c5.metric("Indirect reach", "96.55%")
c6.metric("Maximum depth", "7")

st.success(
    """
Direct-dependency monitoring sees only **3 canonical direct nodes** for
`inherits@2.0.4`. Transitive investigation reveals **87 downstream nodes**:
**29× the visible reach**, with **96.55% hidden indirectly**.
"""
)

st.markdown("### Why this is surprising")

left, right = st.columns(2)

with left:
    st.markdown(
        """
**What a direct-only system sees**

- `tslib`: 43 direct dependents
- `inherits`: 3 direct dependents

`tslib` appears more than 14× larger.
"""
    )

with right:
    st.markdown(
        """
**What DeepReach discovers**

- `tslib`: 97 total downstream nodes
- `inherits`: 87 total downstream nodes

Their true ecosystem reach is almost the same.
"""
    )

st.markdown("---")
st.markdown("## Visible usage versus total reach")

comparison = df[df["Package"].isin(
    ["inherits", "js-tokens", "graceful-fs", "tslib", "lodash", "react"]
)]

long_df = comparison.melt(
    id_vars=["Package version"],
    value_vars=["Direct", "Total downstream"],
    var_name="Reach type",
    value_name="Packages",
)

bar = px.bar(
    long_df,
    x="Package version",
    y="Packages",
    barmode="group",
    color="Reach type",
    title="Direct dependency counts can hide most downstream exposure",
)
st.plotly_chart(bar, use_container_width=True)

scatter = px.scatter(
    df,
    x="Direct",
    y="Total downstream",
    text="Package",
    size="Hidden",
    hover_data=[
        "Version",
        "Hidden",
        "Indirect %",
        "Expansion",
        "Max depth",
    ],
    title="Hidden chokepoints sit far above their visible direct footprint",
)
scatter.update_traces(textposition="top center")
st.plotly_chart(scatter, use_container_width=True)

st.markdown("## Ranked blind spots")

display_df = df.sort_values("Hidden", ascending=False)[
    [
        "Package version",
        "Direct",
        "Total downstream",
        "Hidden",
        "Indirect %",
        "Expansion",
        "Max depth",
    ]
]

st.dataframe(display_df, use_container_width=True, hide_index=True)

st.markdown("## Representative evidence paths")

paths = [
    (
        "inherits",
        "@winglang/sdk → cdktf → lazystream → readable-stream → inherits",
    ),
    (
        "inherits",
        "cordova-lib → cordova-registry-mapper → tape → glob → inherits",
    ),
    (
        "inherits",
        "npm5 → sorted-union-stream → stream-iterate → inherits",
    ),
    (
        "tslib",
        "ut-tools → @stoplight/spectral-formats → tslib",
    ),
    (
        "graceful-fs",
        "jshtml-to-pdf → puppeteer-core → graceful-fs",
    ),
]

for package, path in paths:
    st.markdown(f"**{package}:** `{path}`")

st.markdown("---")
st.markdown("## Recommended action")

st.warning(
    """
Engineering and software-supply-chain teams should not prioritize foundational
packages using direct-dependent counts alone.

Add packages such as **inherits**, **js-tokens**, and **graceful-fs** to
dependency monitoring and contingency planning because more than 90% of their
observed downstream reach is hidden transitively.
"""
)

with st.expander("Methodology and data-quality correction"):
    st.markdown(
        """
CRAFT revealed that some `Dependent.Name` values contain serialized dependency
paths such as:

`cordova-lib>5.4.1>cordova-registry-mapper>tape>glob`

Counting the full strings would over-count packages reached through multiple
paths. DeepReach canonicalizes each value using its final path segment before
calculating unique downstream package nodes.

The investigation also filters using
`DependentIsHighestReleaseWithResolution = true` to reduce historical
package-version noise.
"""
    )
