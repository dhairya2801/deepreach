"""Design tokens and global stylesheet.

Light mode: printed technical manual. Off-white paper, black ink, one red signal.
Fonts are pulled from Google Fonts — Doto (hero display only), Space Grotesk
(body/UI), Space Mono (data and labels).
"""

import streamlit as st

FONT_IMPORT = (
    "https://fonts.googleapis.com/css2"
    "?family=Doto:wght@400;700"
    "&family=Space+Grotesk:wght@300;400;500"
    "&family=Space+Mono:wght@400;700"
    "&display=swap"
)

# Plotly reads these directly; keep them in one place so charts and HTML agree.
INK = "#000000"
INK_PRIMARY = "#1A1A1A"
INK_SECONDARY = "#666666"
INK_DISABLED = "#999999"
PAPER = "#F5F5F5"
SURFACE = "#FFFFFF"
BORDER = "#E8E8E8"
BORDER_VISIBLE = "#CCCCCC"
ACCENT = "#D71921"

STYLESHEET = f"""
<style>
@import url('{FONT_IMPORT}');

:root {{
  --paper: {PAPER};
  --surface: {SURFACE};
  --border: {BORDER};
  --border-visible: {BORDER_VISIBLE};
  --text-disabled: {INK_DISABLED};
  --text-secondary: {INK_SECONDARY};
  --text-primary: {INK_PRIMARY};
  --text-display: {INK};
  --accent: {ACCENT};
  --empty: #E0E0E0;

  --space-xs: 4px;
  --space-sm: 8px;
  --space-md: 16px;
  --space-lg: 24px;
  --space-xl: 32px;
  --space-2xl: 48px;
  --space-3xl: 64px;
  --space-4xl: 96px;
}}

/* Strip Streamlit chrome — the page is the product, not the framework. */
#MainMenu, header[data-testid="stHeader"], footer {{ display: none; }}

.stApp {{
  background: var(--paper);
  font-family: 'Space Grotesk', system-ui, sans-serif;
  color: var(--text-primary);
}}

.block-container {{
  max-width: 1080px;
  padding: var(--space-2xl) var(--space-xl) var(--space-4xl);
}}

/* No shadows anywhere. Flat surfaces, border separation. */
.stApp *, .stApp *::before, .stApp *::after {{ box-shadow: none !important; }}

/* --- TERTIARY: instrument-panel labels ------------------------------ */
.nd-label {{
  font-family: 'Space Mono', monospace;
  font-size: 11px;
  font-weight: 400;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--text-secondary);
}}
.nd-label--quiet {{ color: var(--text-disabled); }}

/* --- Masthead ------------------------------------------------------- */
.nd-masthead {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: var(--space-md);
  padding-bottom: var(--space-md);
  border-bottom: 1px solid var(--border-visible);
}}
.nd-masthead__mark {{
  font-family: 'Space Mono', monospace;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--text-display);
}}

/* --- PRIMARY: the one number --------------------------------------- */
.nd-hero {{
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(240px, 1fr);
  gap: var(--space-2xl);
  align-items: end;
  padding: var(--space-4xl) 0 var(--space-3xl);
}}
.nd-hero__question {{
  font-size: 18px;
  font-weight: 300;
  line-height: 1.4;
  color: var(--text-secondary);
  max-width: 46ch;
  margin-bottom: var(--space-xl);
}}
.nd-hero__figure {{
  font-family: 'Doto', 'Space Mono', monospace;
  font-weight: 700;
  font-size: clamp(120px, 19vw, 208px);
  line-height: 0.82;
  letter-spacing: -0.02em;
  color: var(--text-display);
}}
.nd-hero__caption {{
  margin-top: var(--space-lg);
  font-family: 'Space Mono', monospace;
  font-size: 14px;
  line-height: 1.6;
  color: var(--text-secondary);
}}
.nd-hero__caption b {{ font-weight: 700; color: var(--text-display); }}

/* Package identity: name carries the weight, version stays quiet beside it. */
.nd-pkg__name {{ color: var(--text-display); }}
.nd-pkg__version {{ color: var(--text-disabled); margin-left: 0.6em; }}

/* --- Stat rows (secondary, right rail) ------------------------------ */
.nd-stats {{ border-top: 1px solid var(--border-visible); }}
.nd-stat {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: var(--space-md);
  padding: 12px 0;
  border-bottom: 1px solid var(--border);
}}
.nd-stat__value {{
  font-family: 'Space Mono', monospace;
  font-size: 20px;
  color: var(--text-display);
}}
.nd-stat__value--alert {{ color: var(--accent); }}
.nd-stat__unit {{
  font-size: 11px;
  letter-spacing: 0.08em;
  color: var(--text-disabled);
  margin-left: var(--space-xs);
}}

/* --- Section headings ----------------------------------------------- */
.nd-section {{ padding-top: var(--space-3xl); }}
/* Streamlit ships its own h2 rules — outweigh them rather than fight them. */
.stApp h2.nd-section__title {{
  font-family: 'Space Grotesk', system-ui, sans-serif;
  font-size: 24px !important;
  font-weight: 400 !important;
  letter-spacing: -0.01em;
  line-height: 1.2;
  color: var(--text-display);
  margin: var(--space-sm) 0 var(--space-lg) !important;
  padding: 0 !important;
}}
.nd-section__note {{
  font-size: 15px;
  font-weight: 300;
  line-height: 1.5;
  color: var(--text-secondary);
  max-width: 62ch;
  margin-bottom: var(--space-xl);
}}
.nd-section__note code {{
  font-family: 'Space Mono', monospace;
  font-size: 13px;
  color: var(--text-display);
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 1px 5px;
}}

/* --- Agent trace ----------------------------------------------------- */
/* Cell borders, not gap-fill — a partial final row must not leave a grey block. */
.nd-trace {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  border-top: 1px solid var(--border);
  border-left: 1px solid var(--border);
}}
.nd-trace__step {{
  border-right: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  padding: var(--space-md);
  display: flex;
  gap: var(--space-sm);
  align-items: baseline;
}}
.nd-trace__index {{
  font-family: 'Space Mono', monospace;
  font-size: 11px;
  color: var(--text-disabled);
}}
.nd-trace__text {{ font-size: 14px; font-weight: 300; color: var(--text-primary); }}

/* --- Segmented reach bars (signature visualization) ------------------ */
.nd-reach {{ display: flex; flex-direction: column; gap: var(--space-lg); }}
.nd-reach__row {{ display: flex; flex-direction: column; gap: var(--space-sm); }}
.nd-reach__head {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
}}
.nd-reach__name {{
  font-family: 'Space Mono', monospace;
  font-size: 13px;
  color: var(--text-primary);
}}
.nd-reach__numbers {{
  font-family: 'Space Mono', monospace;
  font-size: 13px;
  color: var(--text-disabled);
}}
.nd-reach__numbers b {{ color: var(--text-display); font-weight: 700; }}
.nd-reach__bar {{ display: flex; gap: 2px; }}
.nd-reach__seg {{ height: 16px; flex: 1 1 0; }}
.nd-reach__seg--direct {{ background: var(--text-display); }}
.nd-reach__seg--hidden {{ background: var(--accent); }}
.nd-reach__seg--empty {{ background: var(--empty); }}

.nd-legend {{
  display: flex;
  gap: var(--space-lg);
  margin-top: var(--space-xl);
  padding-top: var(--space-md);
  border-top: 1px solid var(--border);
}}
.nd-legend__item {{ display: flex; align-items: center; gap: var(--space-sm); }}
.nd-legend__swatch {{ width: 12px; height: 12px; }}

/* --- Split comparison ------------------------------------------------ */
.nd-split {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1px;
  background: var(--border);
  border: 1px solid var(--border);
}}
.nd-split__pane {{ background: var(--paper); padding: var(--space-lg); }}
.nd-split__lede {{
  font-size: 15px;
  font-weight: 300;
  color: var(--text-secondary);
  margin: var(--space-md) 0 var(--space-lg);
}}
.nd-split__pair {{
  display: flex;
  justify-content: space-between;
  padding: 10px 0;
  border-bottom: 1px solid var(--border);
  font-family: 'Space Mono', monospace;
  font-size: 13px;
}}
.nd-split__pair span:first-child {{ color: var(--text-secondary); }}
.nd-split__pair span:last-child {{ color: var(--text-display); }}

/* --- Table ----------------------------------------------------------- */
.nd-table {{ width: 100%; border-collapse: collapse; }}
.nd-table th {{
  font-family: 'Space Mono', monospace;
  font-size: 11px;
  font-weight: 400;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--text-secondary);
  text-align: right;
  padding: var(--space-sm) var(--space-md);
  border: none;
  border-bottom: 1px solid var(--border-visible);
}}
.nd-table th:first-child, .nd-table td:first-child {{ text-align: left; }}
.nd-table td {{
  font-family: 'Space Mono', monospace;
  font-size: 13px;
  color: var(--text-primary);
  text-align: right;
  padding: 12px var(--space-md);
  border: none;
  border-bottom: 1px solid var(--border);
}}
.nd-table tr[data-lead="true"] td {{
  background: var(--surface);
  color: var(--text-display);
}}
.nd-table tr[data-lead="true"] td:first-child {{
  box-shadow: inset 2px 0 0 0 var(--accent) !important;
  font-weight: 700;
}}
/* Red carries exactly one meaning on this page: hidden reach. The lead row
   restates the whole column, so it must not out-specify the encoding. */
.nd-table td[data-hidden="true"],
.nd-table tr[data-lead="true"] td[data-hidden="true"] {{
  color: var(--accent);
  font-weight: 700;
}}

/* --- Evidence paths --------------------------------------------------- */
.nd-path {{
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: var(--space-sm);
  padding: 14px 0;
  border-bottom: 1px solid var(--border);
  font-family: 'Space Mono', monospace;
  font-size: 13px;
  color: var(--text-secondary);
}}
.nd-path__hop {{ color: var(--text-secondary); }}
.nd-path__arrow {{ color: var(--text-disabled); }}
.nd-path__sink {{ color: var(--text-display); font-weight: 700; }}

/* --- Action ----------------------------------------------------------- */
.nd-action {{
  border: 1px solid var(--accent);
  padding: var(--space-lg);
  margin-top: var(--space-lg);
}}
.nd-action__tag {{
  font-family: 'Space Mono', monospace;
  font-size: 11px;
  letter-spacing: 0.08em;
  color: var(--accent);
}}
.nd-action__body {{
  font-size: 16px;
  font-weight: 300;
  line-height: 1.55;
  color: var(--text-primary);
  margin-top: var(--space-sm);
  max-width: 68ch;
}}
.nd-action__body b {{ font-family: 'Space Mono', monospace; font-weight: 700; font-size: 15px; }}

/* --- Streamlit widget overrides --------------------------------------- */
[data-testid="stExpander"] {{ margin-top: var(--space-xl); }}
[data-testid="stExpander"] details {{
  border: 1px solid var(--border-visible);
  border-radius: 4px;
  background: transparent;
}}
[data-testid="stExpander"] summary p {{
  font-family: 'Space Mono', monospace !important;
  font-size: 11px !important;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--text-secondary) !important;
}}
[data-testid="stExpander"] .stMarkdown p {{
  font-weight: 300;
  color: var(--text-secondary);
}}
[data-testid="stExpander"] code {{
  font-family: 'Space Mono', monospace;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text-display);
  padding: 2px 6px;
}}
.js-plotly-plot .plotly text {{ font-family: 'Space Mono', monospace !important; }}

@media (max-width: 900px) {{
  .nd-hero, .nd-split {{ grid-template-columns: 1fr; }}
}}
</style>
"""


def apply() -> None:
    """Inject the global stylesheet. Call once, before any content."""
    st.markdown(STYLESHEET, unsafe_allow_html=True)
