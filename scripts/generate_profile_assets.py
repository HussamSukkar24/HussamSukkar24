"""Deterministic dual-theme TensorTonic-inspired SVG generator for GitHub Profile.

Generates all 16 self-hosted profile visuals (8 dark + 8 light) as pure ASCII XML
with zero third-party widget dependencies, matching the obsidian/emerald dark and
paper/forest light design tokens.
"""

from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

FONT_SANS = (
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
)
FONT_MONO = (
    "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
)


@dataclass(frozen=True)
class ThemeTokens:
    """Colour and surface tokens for a single GitHub colour scheme."""

    name: str
    canvas: str
    card: str
    inset: str
    subpanel: str
    border: str
    grid: str
    dot: str
    ink: str
    secondary: str
    muted: str
    emerald: str
    emerald_soft: str
    emerald_border: str
    cyan: str
    cyan_soft: str
    amber: str
    violet: str
    violet_soft: str
    blue: str
    blue_soft: str
    rose: str
    slate: str
    glow_opacity: str


DARK_THEME = ThemeTokens(
    name="dark",
    canvas="#0e0e0e",
    card="#161616",
    inset="#1c1c1c",
    subpanel="#1c1c1c",
    border="#2a2a2a",
    grid="#222222",
    dot="#2c2c2c",
    ink="#f5f5f5",
    secondary="#a3a3a3",
    muted="#737373",
    emerald="#1fc16b",
    emerald_soft="#162d21",
    emerald_border="#18492f",
    cyan="#06b6d4",
    cyan_soft="#10272e",
    amber="#f59e0b",
    violet="#a855f7",
    violet_soft="#241833",
    blue="#3b82f6",
    blue_soft="#14213a",
    rose="#f43f5e",
    slate="#94a3b8",
    glow_opacity="0.22",
)

LIGHT_THEME = ThemeTokens(
    name="light",
    canvas="#ffffff",
    card="#f8faf9",
    inset="#edf8f0",
    subpanel="#ffffff",
    border="#e5e7eb",
    grid="#eceff1",
    dot="#d4e3da",
    ink="#171717",
    secondary="#525252",
    muted="#737373",
    emerald="#00753e",
    emerald_soft="#e3f8eb",
    emerald_border="#a4d8b9",
    cyan="#0891b2",
    cyan_soft="#e0f6fb",
    amber="#d97706",
    violet="#7c3aed",
    violet_soft="#f1ebfe",
    blue="#2563eb",
    blue_soft="#e8f0fe",
    rose="#e11d48",
    slate="#475569",
    glow_opacity="0.14",
)

THEMES: dict[str, ThemeTokens] = {"dark": DARK_THEME, "light": LIGHT_THEME}

ASSET_BASENAMES: tuple[str, ...] = (
    "hero",
    "focus-bento",
    "card-afim",
    "card-rag",
    "card-facegen",
    "card-flash-attention",
    "stack-matrix",
    "footer",
)


def _xml_text(text: str) -> str:
    """Escape XML special characters and encode typographic symbols as ASCII entities."""
    escaped = escape(text)
    return escaped.replace("\u00b7", "&#183;").replace("\u2192", "&#8594;")


def _ensure_pure_ascii_svg(svg: str, label: str) -> str:
    """Verify generated SVG is strictly pure ASCII XML without em dashes."""
    if "\u2014" in svg:
        raise ValueError(f"Em dash detected in SVG: {label}")
    if not svg.isascii():
        bad = sorted({repr(ch) for ch in svg if ord(ch) >= 128})
        raise ValueError(f"Non-ASCII characters detected in SVG {label}: {bad}")
    return svg


def render_hero_svg(theme: ThemeTokens) -> str:
    """Render the 1200x356 animated studio hero banner SVG."""
    is_dark = theme.name == "dark"
    panel_fill = theme.inset if is_dark else theme.subpanel
    node_fill = theme.card if is_dark else "#f8faf9"
    chip_fill = theme.inset if is_dark else theme.subpanel
    track_fill = "#262626" if is_dark else "#e5e7eb"
    cyan_glow = "0.10" if is_dark else "0.07"
    featured_card_bg = theme.emerald_soft

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 356" width="1200" height="356" role="img" aria-label="Hussam Sukkar AI Systems and ML Engineer Hero Banner">
  <defs>
    <pattern id="heroDotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.05" fill="{theme.dot}" opacity="0.72"/>
    </pattern>
    <radialGradient id="heroEmeraldGlow" cx="84%" cy="16%" r="50%">
      <stop offset="0%" stop-color="{theme.emerald}" stop-opacity="{theme.glow_opacity}"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="heroCyanGlow" cx="10%" cy="92%" r="44%">
      <stop offset="0%" stop-color="{theme.cyan}" stop-opacity="{cyan_glow}"/>
      <stop offset="100%" stop-color="{theme.cyan}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="signalGrad" gradientUnits="userSpaceOnUse" x1="800" y1="0" x2="1048" y2="0">
      <stop offset="0%" stop-color="{theme.blue}" stop-opacity="0.75"/>
      <stop offset="50%" stop-color="{theme.cyan}" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="signalGradViolet" gradientUnits="userSpaceOnUse" x1="800" y1="0" x2="1048" y2="0">
      <stop offset="0%" stop-color="{theme.cyan}" stop-opacity="0.75"/>
      <stop offset="55%" stop-color="{theme.violet}" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="1"/>
    </linearGradient>
    <clipPath id="heroClip">
      <rect x="1" y="1" width="1198" height="354" rx="18"/>
    </clipPath>
  </defs>

  <style>
    @keyframes statusPulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes haloPulse {{
      0%, 100% {{ opacity: 0.32; }}
      50% {{ opacity: 0.08; }}
    }}
    @keyframes signalFlow {{
      from {{ stroke-dashoffset: 48; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes nodeBreath {{
      0%, 100% {{ opacity: 0.96; }}
      50% {{ opacity: 0.68; }}
    }}
    .status-dot {{
      animation: statusPulse 2.4s ease-in-out infinite;
    }}
    .status-halo {{
      animation: haloPulse 2.4s ease-in-out infinite;
    }}
    .signal-fast {{
      stroke-dasharray: 8 16;
      animation: signalFlow 2.2s linear infinite;
    }}
    .signal-mid {{
      stroke-dasharray: 10 12;
      animation: signalFlow 2.6s linear infinite;
    }}
    .signal-slow {{
      stroke-dasharray: 6 18;
      animation: signalFlow 3.3s linear infinite;
    }}
    .node-pulse {{
      animation: nodeBreath 3.4s ease-in-out infinite;
    }}
    @media (prefers-reduced-motion: reduce) {{
      .status-dot, .status-halo, .signal-fast, .signal-mid, .signal-slow, .node-pulse {{
        animation: none;
      }}
    }}
  </style>

  <g clip-path="url(#heroClip)">
    <rect x="0" y="0" width="1200" height="356" fill="{theme.card}"/>
    <rect x="0" y="0" width="1200" height="356" fill="url(#heroDotGrid)"/>
    <rect x="0" y="0" width="1200" height="356" fill="url(#heroEmeraldGlow)"/>
    <rect x="0" y="0" width="1200" height="356" fill="url(#heroCyanGlow)"/>

    <!-- Left Editorial Column -->
    <rect x="38" y="32" width="276" height="32" rx="16" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="1"/>
    <circle cx="57" cy="48" r="6.8" fill="{theme.emerald}" class="status-halo"/>
    <circle cx="57" cy="48" r="3.6" fill="{theme.emerald}" class="status-dot"/>
    <text x="73" y="52.5" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="0.6" fill="{theme.emerald}">{_xml_text("MSC AI \u00b7 UNIVERSITY OF SURREY")}</text>

    <text x="38" y="124" font-family="{FONT_SANS}" font-size="48" font-weight="800" letter-spacing="-1.1" fill="{theme.ink}">Hussam Sukkar</text>
    <text x="38" y="164" font-family="{FONT_SANS}" font-size="23" font-weight="700" letter-spacing="-0.3" fill="{theme.emerald}">{_xml_text("AI Systems & ML Engineer")}</text>

    <text x="38" y="208" font-family="{FONT_SANS}" font-size="16.5" font-weight="400" fill="{theme.secondary}">Building and evaluating LLM systems, GPU kernels, and</text>
    <text x="38" y="233" font-family="{FONT_SANS}" font-size="16.5" font-weight="400" fill="{theme.secondary}">generative models from first principles.</text>

    <!-- Studio Chips -->
    <rect x="38" y="278" width="158" height="38" rx="10" fill="{chip_fill}" stroke="{theme.border}" stroke-width="1"/>
    <circle cx="54" cy="297" r="3.2" fill="{theme.emerald}"/>
    <text x="65" y="301.5" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{theme.ink}">{_xml_text("PyTorch & Triton")}</text>

    <rect x="206" y="278" width="212" height="38" rx="10" fill="{chip_fill}" stroke="{theme.border}" stroke-width="1"/>
    <circle cx="222" cy="297" r="3.2" fill="{theme.cyan}"/>
    <text x="233" y="301.5" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{theme.ink}">{_xml_text("LLM Evals & Red-Teaming")}</text>

    <rect x="428" y="278" width="198" height="38" rx="10" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="1"/>
    <circle cx="444" cy="297" r="3.2" fill="{theme.emerald}"/>
    <text x="455" y="301.5" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="{theme.emerald}">Open to AI / ML Roles</text>

    <!-- Right Systems Architecture & Signal-Flow Studio Card -->
    <rect x="670" y="24" width="504" height="308" rx="14" fill="{panel_fill}" stroke="{theme.border}" stroke-width="1.1"/>
    <text x="688" y="51" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="0.55" fill="{theme.muted}">{_xml_text("SYSTEMS ARCHITECTURE \u00b7 FIRST-PRINCIPLES ML")}</text>
    <rect x="1074" y="34" width="84" height="25" rx="12.5" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="1"/>
    <text x="1116" y="50.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{theme.emerald}">ACTIVE</text>
    <line x1="686" y1="68" x2="1158" y2="68" stroke="{theme.border}" stroke-width="0.9"/>

    <!-- Base Signal Paths (Static Guides) -->
    <path d="M 800 122 C 818 122, 818 103, 836 103" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 800 122 C 818 122, 818 155, 836 155" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 800 188 C 818 188, 818 155, 836 155" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 800 188 C 818 188, 818 207, 836 207" fill="none" stroke="{theme.border}" stroke-width="1.4"/>

    <path d="M 1012 103 C 1030 103, 1030 138, 1048 138" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 1012 155 L 1048 155" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 1012 207 C 1030 207, 1030 172, 1048 172" fill="none" stroke="{theme.border}" stroke-width="1.4"/>

    <!-- Animated Signal Pulses -->
    <path d="M 800 122 C 818 122, 818 103, 836 103" fill="none" stroke="url(#signalGrad)" stroke-width="1.8" stroke-linecap="round" class="signal-fast"/>
    <path d="M 800 122 C 818 122, 818 155, 836 155" fill="none" stroke="url(#signalGrad)" stroke-width="1.6" stroke-linecap="round" class="signal-mid"/>
    <path d="M 800 188 C 818 188, 818 155, 836 155" fill="none" stroke="url(#signalGrad)" stroke-width="1.6" stroke-linecap="round" class="signal-slow"/>
    <path d="M 800 188 C 818 188, 818 207, 836 207" fill="none" stroke="url(#signalGradViolet)" stroke-width="1.8" stroke-linecap="round" class="signal-mid"/>

    <path d="M 1012 103 C 1030 103, 1030 138, 1048 138" fill="none" stroke="url(#signalGrad)" stroke-width="1.9" stroke-linecap="round" class="signal-fast"/>
    <path d="M 1012 155 L 1048 155" fill="none" stroke="url(#signalGrad)" stroke-width="1.9" stroke-linecap="round" class="signal-mid"/>
    <path d="M 1012 207 C 1030 207, 1030 172, 1048 172" fill="none" stroke="url(#signalGradViolet)" stroke-width="1.9" stroke-linecap="round" class="signal-slow"/>

    <!-- Stage 1: Input / Noise Nodes -->
    <rect x="688" y="98" width="112" height="48" rx="9" fill="{node_fill}" stroke="{theme.border}" stroke-width="1"/>
    <circle cx="702" cy="115" r="3.2" fill="{theme.blue}"/>
    <text x="712" y="119.5" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{theme.ink}">Prompts</text>
    <text x="700" y="137" font-family="{FONT_MONO}" font-size="10.5" fill="{theme.muted}">tokens / ctx</text>

    <rect x="688" y="164" width="112" height="48" rx="9" fill="{node_fill}" stroke="{theme.border}" stroke-width="1"/>
    <circle cx="702" cy="181" r="3.2" fill="{theme.cyan}"/>
    <text x="712" y="185.5" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{theme.ink}">Noise x0</text>
    <text x="700" y="203" font-family="{FONT_MONO}" font-size="10.5" fill="{theme.muted}">N(0, I) grid</text>

    <!-- Stage 2: Core Systems Modules -->
    <rect x="836" y="82" width="176" height="42" rx="8" fill="{node_fill}" stroke="{theme.emerald_border}" stroke-width="1.1"/>
    <rect x="846" y="92" width="3.5" height="22" rx="1.75" fill="{theme.emerald}"/>
    <text x="858" y="100" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{theme.ink}">Tiled Kernels</text>
    <text x="858" y="116" font-family="{FONT_MONO}" font-size="10.5" fill="{theme.secondary}">{_xml_text("Triton \u00b7 FlashAttn")}</text>
    <circle cx="998" cy="103" r="3.2" fill="{theme.emerald}" class="node-pulse"/>

    <rect x="836" y="134" width="176" height="42" rx="8" fill="{node_fill}" stroke="{theme.border}" stroke-width="1"/>
    <rect x="846" y="144" width="3.5" height="22" rx="1.75" fill="{theme.cyan}"/>
    <text x="858" y="152" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{theme.ink}">Flow ODEs</text>
    <text x="858" y="168" font-family="{FONT_MONO}" font-size="10.5" fill="{theme.secondary}">{_xml_text("DDPM \u00b7 2-RF Reflow")}</text>
    <circle cx="998" cy="155" r="3.2" fill="{theme.cyan}" class="node-pulse"/>

    <rect x="836" y="186" width="176" height="42" rx="8" fill="{node_fill}" stroke="{theme.border}" stroke-width="1"/>
    <rect x="846" y="196" width="3.5" height="22" rx="1.75" fill="{theme.violet}"/>
    <text x="858" y="204" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{theme.ink}">LLM Evals</text>
    <text x="858" y="220" font-family="{FONT_MONO}" font-size="10.5" fill="{theme.secondary}">{_xml_text("AFIM \u00b7 Cited RAG")}</text>
    <circle cx="998" cy="207" r="3.2" fill="{theme.violet}" class="node-pulse"/>

    <!-- Stage 3: Verified Systems Output Node -->
    <rect x="1048" y="110" width="110" height="90" rx="12" fill="{featured_card_bg}" stroke="{theme.emerald_border}" stroke-width="1.2"/>
    <circle cx="1103" cy="136" r="12" fill="{theme.emerald}" opacity="0.16"/>
    <path d="M 1097 136 L 1101.2 140.2 L 1109.5 131.5" fill="none" stroke="{theme.emerald}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="1103" y="168" text-anchor="middle" font-family="{FONT_SANS}" font-size="13.5" font-weight="800" fill="{theme.emerald}">Verified</text>
    <text x="1103" y="186" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{theme.ink}">Systems</text>

    <!-- Stage Labels -->
    <text x="744" y="248" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="{theme.muted}">Input / Noise</text>
    <text x="924" y="248" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="{theme.muted}">{_xml_text("Kernels \u00b7 ODEs \u00b7 Evals")}</text>
    <text x="1103" y="248" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{theme.emerald}">Verified Systems</text>

    <!-- Bottom Telemetry Micro-Bars -->
    <line x1="686" y1="264" x2="1158" y2="264" stroke="{theme.border}" stroke-width="0.9"/>

    <text x="688" y="287" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="0.4" fill="{theme.muted}">SRAM TILING</text>
    <text x="832" y="287" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" fill="{theme.emerald}">O(N)</text>
    <rect x="688" y="297" width="144" height="6" rx="3" fill="{track_fill}"/>
    <rect x="688" y="297" width="128" height="6" rx="3" fill="{theme.emerald}"/>

    <text x="851" y="287" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="0.4" fill="{theme.muted}">GROUNDING</text>
    <text x="995" y="287" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" fill="{theme.cyan}">CITED</text>
    <rect x="851" y="297" width="144" height="6" rx="3" fill="{track_fill}"/>
    <rect x="851" y="297" width="134" height="6" rx="3" fill="{theme.cyan}"/>

    <text x="1014" y="287" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="0.4" fill="{theme.muted}">DETERMINISM</text>
    <text x="1158" y="287" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" fill="{theme.violet}">CI</text>
    <rect x="1014" y="297" width="144" height="6" rx="3" fill="{track_fill}"/>
    <rect x="1014" y="297" width="138" height="6" rx="3" fill="{theme.violet}"/>
  </g>

  <rect x="1" y="1" width="1198" height="354" rx="18" fill="none" stroke="{theme.border}" stroke-width="1.2"/>
</svg>
'''
    return _ensure_pure_ascii_svg(svg, f"hero-{theme.name}")


def render_focus_bento_svg(theme: ThemeTokens) -> str:
    """Render the 1200x186 four-card focus areas bento strip."""
    cards = [
        (
            "01",
            "ML SYSTEMS & GPU",
            "Kernels & Serving",
            "FlashAttention \u00b7 Triton GEMM",
            "KV Cache \u00b7 Schedulers",
            theme.emerald,
            True,
        ),
        (
            "02",
            "LLM EVALUATION",
            "Safety & Grounding",
            "AFIM Red-Teaming",
            "Source-Checked RAG",
            theme.cyan,
            False,
        ),
        (
            "03",
            "GENERATIVE AI",
            "Diffusion & Flows",
            "DDPM / DDIM \u00b7 Rectified Flow",
            "LoRA & DreamBooth",
            theme.violet,
            False,
        ),
        (
            "04",
            "SCALE & INTERP",
            "Distributed & SAEs",
            "ZeRO / FSDP \u00b7 Pipeline / TP",
            "Sparse Circuits",
            theme.blue,
            False,
        ),
    ]

    card_w = 285
    card_h = 170
    gap = 20
    parts: list[str] = []
    for idx, (num, eyebrow, title, sub1, sub2, accent, featured) in enumerate(cards):
        cx = idx * (card_w + gap)
        if featured and theme.name == "light":
            bg = theme.inset
        else:
            bg = theme.card
        stroke = theme.emerald_border if featured else theme.border
        title_colour = theme.emerald if featured else theme.ink
        glow_rect = ""
        if featured and theme.name == "dark":
            glow_rect = (
                f'    <rect x="0.5" y="0.5" width="{card_w - 1}" height="{card_h - 1}" '
                f'rx="14" fill="url(#focusFeaturedGlow)"/>\n'
            )

        parts.append(
            f'''  <g transform="translate({cx}, 8)">
    <rect x="0.5" y="0.5" width="{card_w - 1}" height="{card_h - 1}" rx="14" fill="{bg}" stroke="{stroke}" stroke-width="1.15"/>
{glow_rect}    <rect x="20" y="18" width="10" height="10" rx="3" fill="{accent}"/>
    <text x="{card_w - 20}" y="27" text-anchor="end" font-family="{FONT_MONO}" font-size="12" font-weight="700" fill="{theme.muted}">{num}</text>
    <text x="20" y="54" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="0.7" fill="{theme.muted}">{_xml_text(eyebrow)}</text>
    <text x="20" y="92" font-family="{FONT_SANS}" font-size="22.5" font-weight="800" letter-spacing="-0.45" fill="{title_colour}">{_xml_text(title)}</text>
    <text x="20" y="124" font-family="{FONT_SANS}" font-size="14.2" font-weight="500" fill="{theme.secondary}">{_xml_text(sub1)}</text>
    <text x="20" y="148" font-family="{FONT_MONO}" font-size="12.5" font-weight="500" fill="{theme.muted}">{_xml_text(sub2)}</text>
  </g>'''
        )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 186" width="1200" height="186" role="img" aria-label="Core Focus Areas Bento Strip">
  <defs>
    <radialGradient id="focusFeaturedGlow" cx="92%" cy="12%" r="72%">
      <stop offset="0%" stop-color="{theme.emerald}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="1200" height="186" fill="none"/>
{chr(10).join(parts)}
</svg>
'''
    return _ensure_pure_ascii_svg(svg, f"focus-bento-{theme.name}")


def _render_pill_row(
    tags: tuple[str, ...],
    start_x: int,
    y: int,
    theme: ThemeTokens,
    *,
    accent_first: bool = False,
) -> str:
    """Render a horizontal row of crisp rounded monospace tag pills."""
    is_dark = theme.name == "dark"
    base_bg = theme.inset if is_dark else theme.subpanel
    parts: list[str] = []
    cur_x = start_x
    for idx, tag in enumerate(tags):
        width = max(58, int(len(tag) * 7.5 + 20))
        if accent_first and idx == 0:
            bg = theme.emerald_soft
            stroke = theme.emerald_border
            text_fill = theme.emerald
        else:
            bg = base_bg
            stroke = theme.border
            text_fill = theme.secondary
        parts.append(
            f'  <rect x="{cur_x}" y="{y}" width="{width}" height="28" rx="7" '
            f'fill="{bg}" stroke="{stroke}" stroke-width="0.95"/>\n'
            f'  <text x="{cur_x + width / 2:.1f}" y="{y + 18:.1f}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="12" font-weight="600" '
            f'fill="{text_fill}">{_xml_text(tag)}</text>'
        )
        cur_x += width + 8
    return "\n".join(parts)


def _render_project_card_shell(
    theme: ThemeTokens,
    *,
    card_id: str,
    aria_label: str,
    eyebrow: str,
    title: str,
    desc_lines: tuple[str, ...],
    tags: tuple[str, ...],
    footer_left: str,
    footer_right: str,
    accent: str,
    visual_svg: str,
    featured: bool = False,
) -> str:
    """Render a 590x262 clickable project showcase card with a bespoke right-hand visual."""
    is_dark = theme.name == "dark"
    card_bg = theme.inset if (featured and not is_dark) else theme.card
    card_stroke = theme.emerald_border if featured else theme.border
    stroke_w = "1.35" if featured else "1.1"
    glow_op = "0.18" if (featured and is_dark) else ("0.11" if is_dark else "0.08")
    inset_bg = theme.inset if is_dark else theme.subpanel
    inset_stroke = theme.emerald_border if featured else theme.border

    desc_elements: list[str] = []
    base_y = 102 if len(desc_lines) == 3 else 110
    line_step = 21 if len(desc_lines) == 3 else 22
    for idx, line in enumerate(desc_lines):
        desc_elements.append(
            f'    <text x="24" y="{base_y + idx * line_step}" font-family="{FONT_SANS}" '
            f'font-size="14.5" font-weight="400" fill="{theme.secondary}">{_xml_text(line)}</text>'
        )

    pills_y = 170
    pills_svg = _render_pill_row(tags, 24, pills_y, theme, accent_first=False)

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 590 262" width="590" height="262" role="img" aria-label="{_xml_text(aria_label)}">
  <defs>
    <radialGradient id="{card_id}Glow" cx="92%" cy="10%" r="58%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="{card_id}Clip">
      <rect x="1" y="1" width="588" height="260" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{card_id}Clip)">
    <rect x="0" y="0" width="590" height="262" fill="{card_bg}"/>
    <rect x="0" y="0" width="590" height="262" fill="url(#{card_id}Glow)"/>

    <!-- Left Content Column -->
    <circle cx="28" cy="27" r="3.6" fill="{accent}"/>
    <text x="40" y="31" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="0.65" fill="{accent}">{_xml_text(eyebrow)}</text>

    <text x="24" y="72" font-family="{FONT_SANS}" font-size="23" font-weight="800" letter-spacing="-0.45" fill="{theme.ink}">{_xml_text(title)}</text>

{chr(10).join(desc_elements)}

    <!-- Tag Pills -->
{pills_svg}

    <!-- Right Bespoke Mini-Visual Inset -->
    <rect x="404" y="20" width="166" height="178" rx="12" fill="{inset_bg}" stroke="{inset_stroke}" stroke-width="1"/>
{visual_svg}

    <!-- Bottom Footer Bar -->
    <line x1="24" y1="214" x2="566" y2="214" stroke="{theme.border}" stroke-width="0.9"/>
    <text x="24" y="242" font-family="{FONT_MONO}" font-size="12.5" font-weight="500" fill="{theme.muted}">{_xml_text(footer_left)}</text>
    <text x="566" y="242" text-anchor="end" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{accent}">{_xml_text(footer_right)}</text>
  </g>

  <rect x="1" y="1" width="588" height="260" rx="16" fill="none" stroke="{card_stroke}" stroke-width="{stroke_w}"/>
</svg>
'''
    return _ensure_pure_ascii_svg(svg, f"{card_id}-{theme.name}")


def render_card_afim_svg(theme: ThemeTokens) -> str:
    """Render Card 1: AFIM Benchmark Replication (LLM Safety Audit)."""
    track_fill = "#262626" if theme.name == "dark" else "#e5e7eb"
    # Radar centre inside right inset (x=404..570, y=20..198)
    cx, cy = 487.0, 83.0
    r_outer = 31.0
    axes = 5
    outer_pts: list[str] = []
    mid_pts: list[str] = []
    poly_pts: list[str] = []
    scores = (0.92, 0.84, 0.78, 0.89, 0.86)
    spokes: list[str] = []
    for i in range(axes):
        ang = -math.pi / 2 + i * (2 * math.pi / axes)
        ox, oy = cx + r_outer * math.cos(ang), cy + r_outer * math.sin(ang)
        mx, my = cx + (r_outer * 0.56) * math.cos(ang), cy + (r_outer * 0.56) * math.sin(ang)
        px, py = cx + (r_outer * scores[i]) * math.cos(ang), cy + (r_outer * scores[i]) * math.sin(ang)
        outer_pts.append(f"{ox:.1f},{oy:.1f}")
        mid_pts.append(f"{mx:.1f},{my:.1f}")
        poly_pts.append(f"{px:.1f},{py:.1f}")
        spokes.append(
            f'    <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{ox:.1f}" y2="{oy:.1f}" '
            f'stroke="{theme.border}" stroke-width="0.8"/>'
        )

    visual = f'''    <text x="418" y="40" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="0.5" fill="{theme.muted}">AFIM SAFETY RADAR</text>
    <polygon points="{" ".join(outer_pts)}" fill="none" stroke="{theme.border}" stroke-width="0.9"/>
    <polygon points="{" ".join(mid_pts)}" fill="none" stroke="{theme.border}" stroke-width="0.8" stroke-dasharray="2 2"/>
{chr(10).join(spokes)}
    <polygon points="{" ".join(poly_pts)}" fill="{theme.cyan}" fill-opacity="0.22" stroke="{theme.cyan}" stroke-width="1.6"/>
    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.3" fill="{theme.emerald}"/>

    <!-- Mini Audit Bar Comparison -->
    <text x="418" y="138" font-family="{FONT_MONO}" font-size="10" fill="{theme.secondary}">PRISM</text>
    <rect x="462" y="131.5" width="94" height="6.5" rx="3.25" fill="{track_fill}"/>
    <rect x="462" y="131.5" width="82" height="6.5" rx="3.25" fill="{theme.emerald}"/>

    <text x="418" y="158" font-family="{FONT_MONO}" font-size="10" fill="{theme.secondary}">FRONT</text>
    <rect x="462" y="151.5" width="94" height="6.5" rx="3.25" fill="{track_fill}"/>
    <rect x="462" y="151.5" width="68" height="6.5" rx="3.25" fill="{theme.cyan}"/>

    <text x="418" y="178" font-family="{FONT_MONO}" font-size="10" fill="{theme.secondary}">BASE</text>
    <rect x="462" y="171.5" width="94" height="6.5" rx="3.25" fill="{track_fill}"/>
    <rect x="462" y="171.5" width="45" height="6.5" rx="3.25" fill="{theme.amber}"/>'''

    return _render_project_card_shell(
        theme,
        card_id="cardAfim",
        aria_label="AFIM Benchmark Replication Project Card",
        eyebrow="MSC DISSERTATION \u00b7 LLM SAFETY",
        title="AFIM Benchmark Audit",
        desc_lines=(
            "Replicating the AFIM benchmark to audit",
            "OpenAI PRISM and frontier LLMs for",
            "academic fraud resistance.",
        ),
        tags=("Python", "LLM Evals", "Red-Teaming"),
        footer_left="afim-benchmark-replication",
        footer_right="View repository \u2192",
        accent=theme.cyan,
        visual_svg=visual,
        featured=False,
    )


def render_card_rag_svg(theme: ThemeTokens) -> str:
    """Render Card 2: RAG From Scratch (ChromaDB -> MiniLM-SQuAD2 -> Cited)."""
    box_fill = theme.card if theme.name == "dark" else "#f8faf9"
    visual = f'''    <text x="418" y="40" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="0.5" fill="{theme.muted}">GROUNDED PIPELINE</text>

    <!-- Step 1: Retrieve -->
    <rect x="418" y="52" width="138" height="34" rx="7" fill="{box_fill}" stroke="{theme.border}" stroke-width="0.9"/>
    <circle cx="429" cy="69" r="3.2" fill="{theme.blue}"/>
    <text x="438" y="73" font-family="{FONT_SANS}" font-size="11.8" font-weight="700" fill="{theme.ink}">1. Retrieve</text>
    <text x="548" y="72.5" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" fill="{theme.blue}">chroma</text>

    <line x1="487" y1="86" x2="487" y2="99" stroke="{theme.blue}" stroke-width="1.4"/>
    <polygon points="483.5,96.5 490.5,96.5 487,101" fill="{theme.blue}"/>

    <!-- Step 2: Verify -->
    <rect x="418" y="102" width="138" height="34" rx="7" fill="{box_fill}" stroke="{theme.border}" stroke-width="0.9"/>
    <circle cx="429" cy="119" r="3.2" fill="{theme.cyan}"/>
    <text x="438" y="123" font-family="{FONT_SANS}" font-size="11.8" font-weight="700" fill="{theme.ink}">2. Verify</text>
    <text x="548" y="122.5" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" fill="{theme.cyan}">minilm</text>

    <line x1="487" y1="136" x2="487" y2="149" stroke="{theme.emerald}" stroke-width="1.4"/>
    <polygon points="483.5,146.5 490.5,146.5 487,151" fill="{theme.emerald}"/>

    <!-- Step 3: Cite & Abstain -->
    <rect x="418" y="152" width="138" height="34" rx="7" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="0.95"/>
    <circle cx="429" cy="169" r="3.2" fill="{theme.emerald}"/>
    <text x="438" y="173" font-family="{FONT_SANS}" font-size="11.8" font-weight="700" fill="{theme.emerald}">3. Cite 6/6</text>
    <path d="M 538 169 L 541.5 172.5 L 548 165" fill="none" stroke="{theme.emerald}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'''

    return _render_project_card_shell(
        theme,
        card_id="cardRag",
        aria_label="RAG From Scratch Project Card",
        eyebrow="LLM ENGINEERING \u00b7 GROUNDING",
        title="RAG From Scratch",
        desc_lines=(
            "Grounded QA with ChromaDB retrieval,",
            "MiniLM-SQuAD2 verification, span citations,",
            "and fail-closed abstention.",
        ),
        tags=("ChromaDB", "MiniLM", "4/4 Eval", "6/6 Cited"),
        footer_left="rag-from-scratch",
        footer_right="View repository \u2192",
        accent=theme.blue,
        visual_svg=visual,
        featured=False,
    )


def render_card_facegen_svg(theme: ThemeTokens) -> str:
    """Render Card 3: Identity FaceGen (Latent Denoising & LoRA)."""
    box_fill = theme.card if theme.name == "dark" else "#f8faf9"
    # Deterministic 3x3 noisy latent cells (z_T) and clean structured latent (z_0)
    noise_opacities = (0.28, 0.72, 0.42, 0.82, 0.35, 0.64, 0.50, 0.24, 0.76)
    clean_opacities = (0.18, 0.68, 0.18, 0.62, 0.94, 0.62, 0.24, 0.76, 0.24)
    grid_cells: list[str] = []
    for row in range(3):
        for col in range(3):
            idx = row * 3 + col
            nx = 420 + col * 14
            ny = 58 + row * 14
            cx = 514 + col * 14
            cy = 58 + row * 14
            grid_cells.append(
                f'    <rect x="{nx}" y="{ny}" width="11.5" height="11.5" rx="2.2" '
                f'fill="{theme.slate}" opacity="{noise_opacities[idx]:.2f}"/>'
            )
            grid_cells.append(
                f'    <rect x="{cx}" y="{cy}" width="11.5" height="11.5" rx="2.2" '
                f'fill="{theme.violet}" opacity="{clean_opacities[idx]:.2f}"/>'
            )

    visual = f'''    <text x="418" y="40" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="0.4" fill="{theme.muted}">LATENT DENOISE + LORA</text>

    <!-- Noise Latent z_T to Identity Latent z_0 -->
{chr(10).join(grid_cells)}
    <path d="M 464 78 Q 487 60 509 78" fill="none" stroke="{theme.violet}" stroke-width="1.7" stroke-dasharray="3 2.5"/>
    <polygon points="507,74.5 513,78 507,81.5" fill="{theme.violet}"/>

    <text x="440" y="118" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{theme.muted}">z_T</text>
    <text x="487" y="118" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{theme.violet}">U-Net</text>
    <text x="534" y="118" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{theme.ink}">z_0</text>

    <!-- Low-Rank LoRA Adapter Strip -->
    <rect x="418" y="134" width="138" height="48" rx="8" fill="{box_fill}" stroke="{theme.border}" stroke-width="0.95"/>
    <rect x="426" y="146" width="28" height="24" rx="5" fill="{theme.violet_soft}" stroke="{theme.violet}" stroke-width="0.95"/>
    <text x="440" y="162" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{theme.violet}">A</text>
    <line x1="456" y1="158" x2="467" y2="158" stroke="{theme.violet}" stroke-width="1.3"/>
    <rect x="469" y="148" width="36" height="20" rx="5" fill="{theme.violet}" opacity="0.22"/>
    <text x="487" y="161.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{theme.violet}">r=8</text>
    <line x1="507" y1="158" x2="518" y2="158" stroke="{theme.rose}" stroke-width="1.3"/>
    <rect x="520" y="146" width="28" height="24" rx="5" fill="{theme.violet_soft}" stroke="{theme.rose}" stroke-width="0.95"/>
    <text x="534" y="162" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{theme.rose}">B</text>'''

    return _render_project_card_shell(
        theme,
        card_id="cardFacegen",
        aria_label="Identity-Specific Face Generation Project Card",
        eyebrow="GENERATIVE VISION \u00b7 DIFFUSION",
        title="Identity FaceGen",
        desc_lines=(
            "Identity-specific face generation comparing",
            "LoRA, Textual Inversion, and DreamBooth",
            "fine-tuning.",
        ),
        tags=("PyTorch", "Diffusion", "LoRA / DreamBooth"),
        footer_left="AML-Group17-FaceGen",
        footer_right="View repository \u2192",
        accent=theme.violet,
        visual_svg=visual,
        featured=False,
    )


def render_card_flash_attention_svg(theme: ThemeTokens) -> str:
    """Render Card 4: FlashAttention From Scratch (4x4 Causal Block-Skip Grid)."""
    is_dark = theme.name == "dark"
    stat_bg = theme.card if is_dark else "#f8faf9"
    skip_fill = "#1f1f1f" if is_dark else "#f1f5f3"

    # 4x4 causal block-skip tile grid centered inside right inset (x=404..570, y=20..198)
    tile_elems: list[str] = []
    for row in range(4):
        for col in range(4):
            tx = 424 + col * 33
            ty = 54 + row * 20
            if row > col:
                # Full active lower-triangle causal tile
                tile_elems.append(
                    f'    <rect x="{tx}" y="{ty}" width="27" height="15" rx="3.2" '
                    f'fill="{theme.emerald}" opacity="0.88"/>'
                )
            elif row == col:
                # Diagonal partial causal masked tile
                tile_elems.append(
                    f'    <rect x="{tx}" y="{ty}" width="27" height="15" rx="3.2" '
                    f'fill="{theme.amber}" opacity="0.88"/>'
                )
            else:
                # Skipped upper-triangle block
                tile_elems.append(
                    f'    <rect x="{tx}" y="{ty}" width="27" height="15" rx="3.2" '
                    f'fill="{skip_fill}" stroke="{theme.border}" stroke-width="0.9" '
                    f'stroke-dasharray="2.5 2"/>'
                )

    visual = f'''    <text x="418" y="40" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="0.5" fill="{theme.emerald}">CAUSAL BLOCK SKIP</text>
{chr(10).join(tile_elems)}
    <line x1="418" y1="142" x2="556" y2="142" stroke="{theme.border}" stroke-width="0.85"/>
    <rect x="418" y="154" width="66" height="30" rx="6" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="0.9"/>
    <text x="451" y="172.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{theme.emerald}">O(N) SRAM</text>
    <rect x="490" y="154" width="66" height="30" rx="6" fill="{stat_bg}" stroke="{theme.border}" stroke-width="0.9"/>
    <text x="523" y="172.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{theme.ink}">144x RAM</text>'''

    return _render_project_card_shell(
        theme,
        card_id="cardFlashAttention",
        aria_label="FlashAttention From Scratch Project Card",
        eyebrow="ML SYSTEMS \u00b7 GPU KERNELS",
        title="FlashAttention From Scratch",
        desc_lines=(
            "Online softmax, O(N) tiled forward/backward,",
            "causal skip & Triton kernel.",
        ),
        tags=("PyTorch", "Triton", "144.0x RAM", "7.20x HBM"),
        footer_left="flash-attention-from-scratch",
        footer_right="View repository \u2192",
        accent=theme.emerald,
        visual_svg=visual,
        featured=True,
    )


def render_stack_matrix_svg(theme: ThemeTokens) -> str:
    """Render the 1200x304 three-column Engineering Stack bento matrix."""
    is_dark = theme.name == "dark"
    col_bg = theme.inset if is_dark else theme.subpanel
    pill_bg = theme.card if is_dark else "#f8faf9"

    columns = [
        (
            "Core ML & Kernels",
            "COMPUTE",
            theme.emerald,
            (
                ("PyTorch", "Triton", "CUDA Basics"),
                ("FlashAttention", "Custom Autograd"),
                ("NumPy / SciPy", "Rectified Flow", "DDPM"),
            ),
        ),
        (
            "LLM Systems & Evals",
            "ALIGNMENT",
            theme.cyan,
            (
                ("LLM Red-Teaming", "AFIM Evals"),
                ("RAG & Grounding", "LoRA / DreamBooth"),
                ("ZeRO / FSDP", "Sparse Autoencoders"),
            ),
        ),
        (
            "Engineering & Tooling",
            "DELIVERY",
            theme.violet,
            (
                ("Python 3.12", "Pytest", "Ruff"),
                ("GitHub Actions CI", "Docker", "Linux"),
                ("Git", "Deterministic Benchmarks"),
            ),
        ),
    ]

    col_w = 368
    col_h = 214
    col_gap = 20
    start_x = 28
    col_y = 66

    col_svgs: list[str] = []
    for c_idx, (title, tag, accent, rows) in enumerate(columns):
        cx = start_x + c_idx * (col_w + col_gap)
        row_elems: list[str] = []
        for r_idx, row_tags in enumerate(rows):
            ry = col_y + 62 + r_idx * 48
            px = cx + 16
            for item in row_tags:
                pw = max(54, int(len(item) * 7.6 + 20))
                row_elems.append(
                    f'    <rect x="{px}" y="{ry}" width="{pw}" height="34" rx="8" '
                    f'fill="{pill_bg}" stroke="{theme.border}" stroke-width="0.95"/>\n'
                    f'    <text x="{px + pw / 2:.1f}" y="{ry + 21.5:.1f}" text-anchor="middle" '
                    f'font-family="{FONT_MONO}" font-size="12.5" font-weight="600" '
                    f'fill="{theme.ink}">{_xml_text(item)}</text>'
                )
                px += pw + 8

        col_svgs.append(
            f'''  <g>
    <rect x="{cx}" y="{col_y}" width="{col_w}" height="{col_h}" rx="14" fill="{col_bg}" stroke="{theme.border}" stroke-width="1"/>
    <rect x="{cx + 16}" y="{col_y + 20}" width="11" height="11" rx="3" fill="{accent}"/>
    <text x="{cx + 35}" y="{col_y + 30.5}" font-family="{FONT_SANS}" font-size="16" font-weight="700" fill="{theme.ink}">{_xml_text(title)}</text>
    <text x="{cx + col_w - 16}" y="{col_y + 30}" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="0.55" fill="{accent}">{tag}</text>
    <line x1="{cx + 16}" y1="{col_y + 46}" x2="{cx + col_w - 16}" y2="{col_y + 46}" stroke="{theme.border}" stroke-width="0.8"/>
{chr(10).join(row_elems)}
  </g>'''
        )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 304" width="1200" height="304" role="img" aria-label="Engineering Stack Bento Matrix">
  <rect x="1" y="1" width="1198" height="302" rx="18" fill="{theme.card}" stroke="{theme.border}" stroke-width="1.2"/>
  <text x="28" y="34" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="0.8" fill="{theme.emerald}">{_xml_text("ENGINEERING STACK \u00b7 CORE CAPABILITIES & TOOLING")}</text>
  <text x="1172" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{theme.muted}">{_xml_text("PYTORCH \u00b7 TRITON \u00b7 PYTHON 3.12")}</text>
  <line x1="28" y1="50" x2="1172" y2="50" stroke="{theme.border}" stroke-width="0.9"/>

{chr(10).join(col_svgs)}
</svg>
'''
    return _ensure_pure_ascii_svg(svg, f"stack-matrix-{theme.name}")


def render_footer_svg(theme: ThemeTokens) -> str:
    """Render the 1200x118 studio closing footer SVG."""
    glow_op = "0.18" if theme.name == "dark" else "0.11"
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 118" width="1200" height="118" role="img" aria-label="Studio Closing Footer">
  <defs>
    <pattern id="footerDotGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{theme.dot}" opacity="0.68"/>
    </pattern>
    <radialGradient id="footerGlow" cx="6%" cy="50%" r="36%">
      <stop offset="0%" stop-color="{theme.emerald}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="footerClip">
      <rect x="1" y="1" width="1198" height="116" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#footerClip)">
    <rect x="0" y="0" width="1200" height="118" fill="{theme.card}"/>
    <rect x="0" y="0" width="1200" height="118" fill="url(#footerDotGrid)"/>
    <rect x="0" y="0" width="1200" height="118" fill="url(#footerGlow)"/>

    <circle cx="38" cy="59" r="9" fill="{theme.emerald}" opacity="0.22"/>
    <circle cx="38" cy="59" r="4.5" fill="{theme.emerald}"/>

    <text x="58" y="51" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{theme.ink}">{_xml_text("First-principles implementations \u00b7 Deterministic benchmarks \u00b7 Verified CI")}</text>
    <text x="58" y="77" font-family="{FONT_SANS}" font-size="14.5" font-weight="400" fill="{theme.secondary}">Reproducible ML systems, rigorous LLM evaluation, and clean production engineering.</text>

    <rect x="894" y="38" width="276" height="42" rx="11" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="1"/>
    <text x="1032" y="63.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="{theme.emerald}">{_xml_text("Open to AI & ML Engineer roles")}</text>
  </g>

  <rect x="1" y="1" width="1198" height="116" rx="16" fill="none" stroke="{theme.border}" stroke-width="1.2"/>
</svg>
'''
    return _ensure_pure_ascii_svg(svg, f"footer-{theme.name}")


RENDERERS = {
    "hero": render_hero_svg,
    "focus-bento": render_focus_bento_svg,
    "card-afim": render_card_afim_svg,
    "card-rag": render_card_rag_svg,
    "card-facegen": render_card_facegen_svg,
    "card-flash-attention": render_card_flash_attention_svg,
    "stack-matrix": render_stack_matrix_svg,
    "footer": render_footer_svg,
}


def generate_all_svgs() -> dict[str, str]:
    """Return a deterministic mapping of filename -> pure ASCII SVG string for all 16 assets."""
    rendered: dict[str, str] = {}
    for basename in ASSET_BASENAMES:
        renderer = RENDERERS[basename]
        for theme_name, theme in THEMES.items():
            filename = f"{basename}-{theme_name}.svg"
            rendered[filename] = renderer(theme)
    return rendered


def write_all_svgs(output_dir: Path) -> list[Path]:
    """Write all 16 SVGs to ``output_dir`` with LF line endings."""
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for filename, content in generate_all_svgs().items():
        path = output_dir / filename
        path.write_bytes(content.encode("ascii"))
        written.append(path)
    return written


def check_all_svgs(output_dir: Path) -> list[str]:
    """Verify every file in ``output_dir`` matches deterministic generator output."""
    mismatches: list[str] = []
    for filename, expected in generate_all_svgs().items():
        path = output_dir / filename
        if not path.exists():
            mismatches.append(f"Missing asset: {filename}")
            continue
        actual = path.read_bytes().decode("utf-8")
        if actual != expected:
            mismatches.append(f"Stale asset: {filename}")
    return mismatches


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for generating or checking profile SVG assets."""
    parser = argparse.ArgumentParser(
        description="Generate deterministic dual-theme TensorTonic SVG assets for GitHub Profile."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "assets",
        help="Target directory for generated SVG files (default: repo assets/).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing SVGs match generator output without modifying files.",
    )
    args = parser.parse_args(argv)

    if args.check:
        mismatches = check_all_svgs(args.output_dir)
        if mismatches:
            for item in mismatches:
                print(item, file=sys.stderr)
            return 1
        print(f"Verified {len(ASSET_BASENAMES) * len(THEMES)} SVG assets in {args.output_dir}")
        return 0

    written = write_all_svgs(args.output_dir)
    print(f"Generated {len(written)} SVG assets in {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
