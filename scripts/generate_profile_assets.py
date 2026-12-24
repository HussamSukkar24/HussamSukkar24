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
    """Render the 1200x340 animated studio hero banner SVG."""
    is_dark = theme.name == "dark"
    panel_fill = theme.inset if is_dark else theme.subpanel
    node_fill = theme.card if is_dark else "#f8faf9"
    chip_fill = theme.inset if is_dark else theme.subpanel
    track_fill = "#262626" if is_dark else "#e5e7eb"
    cyan_glow = "0.10" if is_dark else "0.07"
    featured_card_bg = theme.emerald_soft

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="Hussam Sukkar AI Systems and ML Engineer Hero Banner">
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
    <linearGradient id="signalGrad" gradientUnits="userSpaceOnUse" x1="780" y1="0" x2="1048" y2="0">
      <stop offset="0%" stop-color="{theme.blue}" stop-opacity="0.75"/>
      <stop offset="50%" stop-color="{theme.cyan}" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="signalGradViolet" gradientUnits="userSpaceOnUse" x1="780" y1="0" x2="1048" y2="0">
      <stop offset="0%" stop-color="{theme.cyan}" stop-opacity="0.75"/>
      <stop offset="55%" stop-color="{theme.violet}" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="1"/>
    </linearGradient>
    <clipPath id="heroClip">
      <rect x="1" y="1" width="1198" height="338" rx="18"/>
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
    <rect x="0" y="0" width="1200" height="340" fill="{theme.card}"/>
    <rect x="0" y="0" width="1200" height="340" fill="url(#heroDotGrid)"/>
    <rect x="0" y="0" width="1200" height="340" fill="url(#heroEmeraldGlow)"/>
    <rect x="0" y="0" width="1200" height="340" fill="url(#heroCyanGlow)"/>

    <!-- Left Editorial Column -->
    <rect x="44" y="34" width="398" height="28" rx="14" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="1"/>
    <circle cx="62" cy="48" r="6.5" fill="{theme.emerald}" class="status-halo"/>
    <circle cx="62" cy="48" r="3.4" fill="{theme.emerald}" class="status-dot"/>
    <text x="76" y="52" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.7" fill="{theme.emerald}">{_xml_text("MSC AI \u00b7 UNIVERSITY OF SURREY \u00b7 LONDON / SURREY, UK")}</text>

    <text x="44" y="120" font-family="{FONT_SANS}" font-size="44" font-weight="800" letter-spacing="-1.0" fill="{theme.ink}">Hussam Sukkar</text>
    <text x="44" y="164" font-family="{FONT_SANS}" font-size="28" font-weight="700" letter-spacing="-0.5" fill="{theme.emerald}">{_xml_text("AI Systems & ML Engineer")}</text>

    <text x="44" y="206" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" fill="{theme.secondary}">Building and evaluating LLM systems, GPU kernels, and</text>
    <text x="44" y="229" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" fill="{theme.secondary}">generative models from first principles.</text>

    <!-- Studio Chips -->
    <rect x="44" y="268" width="144" height="34" rx="9" fill="{chip_fill}" stroke="{theme.border}" stroke-width="1"/>
    <circle cx="60" cy="285" r="3" fill="{theme.emerald}"/>
    <text x="71" y="289" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{theme.ink}">{_xml_text("PyTorch & Triton")}</text>

    <rect x="200" y="268" width="192" height="34" rx="9" fill="{chip_fill}" stroke="{theme.border}" stroke-width="1"/>
    <circle cx="216" cy="285" r="3" fill="{theme.cyan}"/>
    <text x="227" y="289" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{theme.ink}">{_xml_text("LLM Evals & Red-Teaming")}</text>

    <rect x="404" y="268" width="184" height="34" rx="9" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="1"/>
    <circle cx="420" cy="285" r="3" fill="{theme.emerald}"/>
    <text x="431" y="289" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{theme.emerald}">Open to AI / ML Roles</text>

    <!-- Right Systems Architecture & Signal-Flow Studio Card -->
    <rect x="664" y="26" width="508" height="288" rx="14" fill="{panel_fill}" stroke="{theme.border}" stroke-width="1.1"/>
    <text x="684" y="51" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="0.65" fill="{theme.muted}">{_xml_text("SYSTEMS ARCHITECTURE \u00b7 FIRST-PRINCIPLES ML")}</text>
    <rect x="1078" y="36" width="76" height="22" rx="11" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="1"/>
    <text x="1116" y="50.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{theme.emerald}">ACTIVE</text>
    <line x1="680" y1="66" x2="1156" y2="66" stroke="{theme.border}" stroke-width="0.9"/>

    <!-- Base Signal Paths (Static Guides) -->
    <path d="M 780 120 C 804 120, 804 102, 830 102" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 780 120 C 806 120, 806 150, 830 150" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 780 184 C 806 184, 806 150, 830 150" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 780 184 C 804 184, 804 198, 830 198" fill="none" stroke="{theme.border}" stroke-width="1.4"/>

    <path d="M 998 102 C 1024 102, 1024 134, 1048 134" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 998 150 L 1048 150" fill="none" stroke="{theme.border}" stroke-width="1.4"/>
    <path d="M 998 198 C 1024 198, 1024 166, 1048 166" fill="none" stroke="{theme.border}" stroke-width="1.4"/>

    <!-- Animated Signal Pulses -->
    <path d="M 780 120 C 804 120, 804 102, 830 102" fill="none" stroke="url(#signalGrad)" stroke-width="1.8" stroke-linecap="round" class="signal-fast"/>
    <path d="M 780 120 C 806 120, 806 150, 830 150" fill="none" stroke="url(#signalGrad)" stroke-width="1.6" stroke-linecap="round" class="signal-mid"/>
    <path d="M 780 184 C 806 184, 806 150, 830 150" fill="none" stroke="url(#signalGrad)" stroke-width="1.6" stroke-linecap="round" class="signal-slow"/>
    <path d="M 780 184 C 804 184, 804 198, 830 198" fill="none" stroke="url(#signalGradViolet)" stroke-width="1.8" stroke-linecap="round" class="signal-mid"/>

    <path d="M 998 102 C 1024 102, 1024 134, 1048 134" fill="none" stroke="url(#signalGrad)" stroke-width="1.9" stroke-linecap="round" class="signal-fast"/>
    <path d="M 998 150 L 1048 150" fill="none" stroke="url(#signalGrad)" stroke-width="1.9" stroke-linecap="round" class="signal-mid"/>
    <path d="M 998 198 C 1024 198, 1024 166, 1048 166" fill="none" stroke="url(#signalGradViolet)" stroke-width="1.9" stroke-linecap="round" class="signal-slow"/>

    <!-- Stage 1: Input / Noise Nodes -->
    <rect x="684" y="98" width="96" height="44" rx="9" fill="{node_fill}" stroke="{theme.border}" stroke-width="1"/>
    <circle cx="698" cy="113" r="3" fill="{theme.blue}"/>
    <text x="708" y="117" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" fill="{theme.ink}">Prompts</text>
    <text x="696" y="133" font-family="{FONT_MONO}" font-size="9" fill="{theme.muted}">tokens / ctx</text>

    <rect x="684" y="162" width="96" height="44" rx="9" fill="{node_fill}" stroke="{theme.border}" stroke-width="1"/>
    <circle cx="698" cy="177" r="3" fill="{theme.cyan}"/>
    <text x="708" y="181" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" fill="{theme.ink}">Noise x0</text>
    <text x="696" y="197" font-family="{FONT_MONO}" font-size="9" fill="{theme.muted}">N(0, I) grid</text>

    <!-- Stage 2: Core Systems Modules -->
    <rect x="830" y="84" width="168" height="36" rx="8" fill="{node_fill}" stroke="{theme.emerald_border}" stroke-width="1.1"/>
    <rect x="840" y="93" width="3.5" height="18" rx="1.75" fill="{theme.emerald}"/>
    <text x="852" y="100" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" fill="{theme.ink}">Tiled Kernels</text>
    <text x="852" y="113" font-family="{FONT_MONO}" font-size="8.8" fill="{theme.secondary}">{_xml_text("Triton \u00b7 FlashAttn")}</text>
    <circle cx="984" cy="102" r="3" fill="{theme.emerald}" class="node-pulse"/>

    <rect x="830" y="132" width="168" height="36" rx="8" fill="{node_fill}" stroke="{theme.border}" stroke-width="1"/>
    <rect x="840" y="141" width="3.5" height="18" rx="1.75" fill="{theme.cyan}"/>
    <text x="852" y="148" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" fill="{theme.ink}">Flow ODEs</text>
    <text x="852" y="161" font-family="{FONT_MONO}" font-size="8.8" fill="{theme.secondary}">{_xml_text("DDPM \u00b7 2-RF Reflow")}</text>
    <circle cx="984" cy="150" r="3" fill="{theme.cyan}" class="node-pulse"/>

    <rect x="830" y="180" width="168" height="36" rx="8" fill="{node_fill}" stroke="{theme.border}" stroke-width="1"/>
    <rect x="840" y="189" width="3.5" height="18" rx="1.75" fill="{theme.violet}"/>
    <text x="852" y="196" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" fill="{theme.ink}">LLM Evals</text>
    <text x="852" y="209" font-family="{FONT_MONO}" font-size="8.8" fill="{theme.secondary}">{_xml_text("AFIM \u00b7 Cited RAG")}</text>
    <circle cx="984" cy="198" r="3" fill="{theme.violet}" class="node-pulse"/>

    <!-- Stage 3: Verified Systems Output Node -->
    <rect x="1048" y="108" width="106" height="84" rx="12" fill="{featured_card_bg}" stroke="{theme.emerald_border}" stroke-width="1.2"/>
    <circle cx="1101" cy="133" r="11" fill="{theme.emerald}" opacity="0.16"/>
    <path d="M 1095.5 133 L 1099.5 137 L 1107 129" fill="none" stroke="{theme.emerald}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="1101" y="162" text-anchor="middle" font-family="{FONT_SANS}" font-size="12" font-weight="800" fill="{theme.emerald}">Verified</text>
    <text x="1101" y="178" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{theme.ink}">Systems</text>

    <!-- Stage Labels -->
    <text x="732" y="232" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" fill="{theme.muted}">Input / Noise</text>
    <text x="914" y="232" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" fill="{theme.muted}">{_xml_text("Kernels \u00b7 ODEs \u00b7 Evals")}</text>
    <text x="1101" y="232" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{theme.emerald}">Verified Systems</text>

    <!-- Bottom Telemetry Micro-Bars -->
    <line x1="680" y1="248" x2="1156" y2="248" stroke="{theme.border}" stroke-width="0.9"/>

    <text x="684" y="269" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="0.5" fill="{theme.muted}">SRAM TILING</text>
    <text x="822" y="269" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{theme.emerald}">O(N)</text>
    <rect x="684" y="278" width="138" height="5.5" rx="2.75" fill="{track_fill}"/>
    <rect x="684" y="278" width="122" height="5.5" rx="2.75" fill="{theme.emerald}"/>

    <text x="848" y="269" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="0.5" fill="{theme.muted}">GROUNDING</text>
    <text x="986" y="269" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{theme.cyan}">CITED</text>
    <rect x="848" y="278" width="138" height="5.5" rx="2.75" fill="{track_fill}"/>
    <rect x="848" y="278" width="128" height="5.5" rx="2.75" fill="{theme.cyan}"/>

    <text x="1012" y="269" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="0.5" fill="{theme.muted}">DETERMINISM</text>
    <text x="1154" y="269" text-anchor="end" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="{theme.violet}">CI</text>
    <rect x="1012" y="278" width="142" height="5.5" rx="2.75" fill="{track_fill}"/>
    <rect x="1012" y="278" width="136" height="5.5" rx="2.75" fill="{theme.violet}"/>
  </g>

  <rect x="1" y="1" width="1198" height="338" rx="18" fill="none" stroke="{theme.border}" stroke-width="1.2"/>
</svg>
'''
    return _ensure_pure_ascii_svg(svg, f"hero-{theme.name}")


def render_focus_bento_svg(theme: ThemeTokens) -> str:
    """Render the 1200x160 four-card focus areas bento strip."""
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
    card_h = 144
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
{glow_rect}    <rect x="20" y="16" width="9" height="9" rx="2.5" fill="{accent}"/>
    <text x="{card_w - 20}" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{theme.muted}">{num}</text>
    <text x="20" y="46" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.8" fill="{theme.muted}">{_xml_text(eyebrow)}</text>
    <text x="20" y="80" font-family="{FONT_SANS}" font-size="21.5" font-weight="800" letter-spacing="-0.45" fill="{title_colour}">{_xml_text(title)}</text>
    <text x="20" y="107" font-family="{FONT_SANS}" font-size="12" font-weight="500" fill="{theme.secondary}">{_xml_text(sub1)}</text>
    <text x="20" y="125" font-family="{FONT_MONO}" font-size="10.5" font-weight="500" fill="{theme.muted}">{_xml_text(sub2)}</text>
  </g>'''
        )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 160" width="1200" height="160" role="img" aria-label="Core Focus Areas Bento Strip">
  <defs>
    <radialGradient id="focusFeaturedGlow" cx="92%" cy="12%" r="72%">
      <stop offset="0%" stop-color="{theme.emerald}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="1200" height="160" fill="none"/>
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
        width = max(56, int(len(tag) * 6.5 + 22))
        if accent_first and idx == 0:
            bg = theme.emerald_soft
            stroke = theme.emerald_border
            text_fill = theme.emerald
        else:
            bg = base_bg
            stroke = theme.border
            text_fill = theme.secondary
        parts.append(
            f'  <rect x="{cur_x}" y="{y}" width="{width}" height="24" rx="6" '
            f'fill="{bg}" stroke="{stroke}" stroke-width="0.95"/>\n'
            f'  <text x="{cur_x + width / 2:.1f}" y="{y + 15.5:.1f}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="10" font-weight="600" '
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
    """Render a 590x235 clickable project showcase card with a bespoke right-hand visual."""
    is_dark = theme.name == "dark"
    card_bg = theme.inset if (featured and not is_dark) else theme.card
    card_stroke = theme.emerald_border if featured else theme.border
    stroke_w = "1.35" if featured else "1.1"
    glow_op = "0.18" if (featured and is_dark) else ("0.11" if is_dark else "0.08")
    inset_bg = theme.inset if is_dark else theme.subpanel
    inset_stroke = theme.emerald_border if featured else theme.border

    desc_elements: list[str] = []
    base_y = 95 if len(desc_lines) == 3 else 100
    line_step = 18
    for idx, line in enumerate(desc_lines):
        desc_elements.append(
            f'    <text x="24" y="{base_y + idx * line_step}" font-family="{FONT_SANS}" '
            f'font-size="12.5" font-weight="400" fill="{theme.secondary}">{_xml_text(line)}</text>'
        )

    pills_y = 148 if len(desc_lines) == 3 else 142
    pills_svg = _render_pill_row(tags, 24, pills_y, theme, accent_first=featured)

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 590 235" width="590" height="235" role="img" aria-label="{_xml_text(aria_label)}">
  <defs>
    <radialGradient id="{card_id}Glow" cx="92%" cy="10%" r="58%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="{card_id}Clip">
      <rect x="1" y="1" width="588" height="233" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{card_id}Clip)">
    <rect x="0" y="0" width="590" height="235" fill="{card_bg}"/>
    <rect x="0" y="0" width="590" height="235" fill="url(#{card_id}Glow)"/>

    <!-- Left Content Column -->
    <circle cx="28" cy="25.5" r="3.4" fill="{accent}"/>
    <text x="40" y="29" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="0.75" fill="{accent}">{_xml_text(eyebrow)}</text>

    <text x="24" y="68" font-family="{FONT_SANS}" font-size="22" font-weight="800" letter-spacing="-0.45" fill="{theme.ink}">{_xml_text(title)}</text>

{chr(10).join(desc_elements)}

    <!-- Tag Pills -->
{pills_svg}

    <!-- Right Bespoke Mini-Visual Inset -->
    <rect x="404" y="20" width="164" height="152" rx="12" fill="{inset_bg}" stroke="{inset_stroke}" stroke-width="1"/>
{visual_svg}

    <!-- Bottom Footer Bar -->
    <line x1="24" y1="188" x2="566" y2="188" stroke="{theme.border}" stroke-width="0.9"/>
    <text x="24" y="213" font-family="{FONT_MONO}" font-size="10.2" font-weight="500" fill="{theme.muted}">{_xml_text(footer_left)}</text>
    <text x="566" y="213" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{accent}">{_xml_text(footer_right)}</text>
  </g>

  <rect x="1" y="1" width="588" height="233" rx="16" fill="none" stroke="{card_stroke}" stroke-width="{stroke_w}"/>
</svg>
'''
    return _ensure_pure_ascii_svg(svg, f"{card_id}-{theme.name}")


def render_card_afim_svg(theme: ThemeTokens) -> str:
    """Render Card 1: AFIM Benchmark Replication (LLM Safety Audit)."""
    track_fill = "#262626" if theme.name == "dark" else "#e5e7eb"
    # Radar centre inside right inset (x=404..568, y=20..172)
    cx, cy = 486.0, 74.0
    r_outer = 28.0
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

    visual = f'''    <text x="418" y="38" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" letter-spacing="0.6" fill="{theme.muted}">AFIM SAFETY RADAR</text>
    <polygon points="{" ".join(outer_pts)}" fill="none" stroke="{theme.border}" stroke-width="0.9"/>
    <polygon points="{" ".join(mid_pts)}" fill="none" stroke="{theme.border}" stroke-width="0.8" stroke-dasharray="2 2"/>
{chr(10).join(spokes)}
    <polygon points="{" ".join(poly_pts)}" fill="{theme.cyan}" fill-opacity="0.22" stroke="{theme.cyan}" stroke-width="1.6"/>
    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.2" fill="{theme.emerald}"/>

    <!-- Mini Audit Bar Comparison -->
    <text x="418" y="122" font-family="{FONT_MONO}" font-size="8.2" fill="{theme.secondary}">PRISM</text>
    <rect x="456" y="116" width="96" height="5.5" rx="2.75" fill="{track_fill}"/>
    <rect x="456" y="116" width="84" height="5.5" rx="2.75" fill="{theme.emerald}"/>

    <text x="418" y="138" font-family="{FONT_MONO}" font-size="8.2" fill="{theme.secondary}">FRONT</text>
    <rect x="456" y="132" width="96" height="5.5" rx="2.75" fill="{track_fill}"/>
    <rect x="456" y="132" width="70" height="5.5" rx="2.75" fill="{theme.cyan}"/>

    <text x="418" y="154" font-family="{FONT_MONO}" font-size="8.2" fill="{theme.secondary}">BASE</text>
    <rect x="456" y="148" width="96" height="5.5" rx="2.75" fill="{track_fill}"/>
    <rect x="456" y="148" width="46" height="5.5" rx="2.75" fill="{theme.amber}"/>'''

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
    visual = f'''    <text x="418" y="38" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" letter-spacing="0.6" fill="{theme.muted}">GROUNDED PIPELINE</text>

    <!-- Step 1: Retrieve -->
    <rect x="418" y="48" width="136" height="28" rx="6" fill="{box_fill}" stroke="{theme.border}" stroke-width="0.9"/>
    <circle cx="430" cy="62" r="3" fill="{theme.blue}"/>
    <text x="439" y="65.5" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" fill="{theme.ink}">1. Retrieve</text>
    <text x="546" y="65" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{theme.blue}">chroma</text>

    <line x1="486" y1="76" x2="486" y2="88" stroke="{theme.blue}" stroke-width="1.3"/>
    <polygon points="483,86 489,86 486,90" fill="{theme.blue}"/>

    <!-- Step 2: Verify -->
    <rect x="418" y="91" width="136" height="28" rx="6" fill="{box_fill}" stroke="{theme.border}" stroke-width="0.9"/>
    <circle cx="430" cy="105" r="3" fill="{theme.cyan}"/>
    <text x="439" y="108.5" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" fill="{theme.ink}">2. Verify</text>
    <text x="546" y="108" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{theme.cyan}">minilm</text>

    <line x1="486" y1="119" x2="486" y2="131" stroke="{theme.emerald}" stroke-width="1.3"/>
    <polygon points="483,129 489,129 486,133" fill="{theme.emerald}"/>

    <!-- Step 3: Cite & Abstain -->
    <rect x="418" y="134" width="136" height="28" rx="6" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="0.95"/>
    <circle cx="430" cy="148" r="3" fill="{theme.emerald}"/>
    <text x="439" y="151.5" font-family="{FONT_SANS}" font-size="10.2" font-weight="700" fill="{theme.emerald}">3. Cite 6/6</text>
    <path d="M 536 148 L 539 151 L 545 144.5" fill="none" stroke="{theme.emerald}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'''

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
            nx = 420 + col * 13
            ny = 56 + row * 13
            cx = 514 + col * 13
            cy = 56 + row * 13
            grid_cells.append(
                f'    <rect x="{nx}" y="{ny}" width="10.5" height="10.5" rx="2" '
                f'fill="{theme.slate}" opacity="{noise_opacities[idx]:.2f}"/>'
            )
            grid_cells.append(
                f'    <rect x="{cx}" y="{cy}" width="10.5" height="10.5" rx="2" '
                f'fill="{theme.violet}" opacity="{clean_opacities[idx]:.2f}"/>'
            )

    visual = f'''    <text x="418" y="38" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" letter-spacing="0.6" fill="{theme.muted}">LATENT DENOISE + LORA</text>

    <!-- Noise Latent z_T to Identity Latent z_0 -->
{chr(10).join(grid_cells)}
    <path d="M 462 74 Q 486 58 509 74" fill="none" stroke="{theme.violet}" stroke-width="1.6" stroke-dasharray="3 2.5"/>
    <polygon points="507,70.5 513,74 507,77.5" fill="{theme.violet}"/>

    <text x="438" y="107" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{theme.muted}">z_T</text>
    <text x="486" y="107" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{theme.violet}">U-Net</text>
    <text x="532" y="107" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{theme.ink}">z_0</text>

    <!-- Low-Rank LoRA Adapter Strip -->
    <rect x="418" y="120" width="136" height="40" rx="8" fill="{box_fill}" stroke="{theme.border}" stroke-width="0.95"/>
    <rect x="427" y="130" width="26" height="20" rx="4" fill="{theme.violet_soft}" stroke="{theme.violet}" stroke-width="0.9"/>
    <text x="440" y="143" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" fill="{theme.violet}">A</text>
    <line x1="455" y1="140" x2="468" y2="140" stroke="{theme.violet}" stroke-width="1.2"/>
    <rect x="470" y="133" width="32" height="14" rx="4" fill="{theme.violet}" opacity="0.22"/>
    <text x="486" y="143" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" font-weight="700" fill="{theme.violet}">r=8</text>
    <line x1="504" y1="140" x2="517" y2="140" stroke="{theme.rose}" stroke-width="1.2"/>
    <rect x="519" y="130" width="26" height="20" rx="4" fill="{theme.violet_soft}" stroke="{theme.rose}" stroke-width="0.9"/>
    <text x="532" y="143" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" fill="{theme.rose}">B</text>'''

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

    # 4x4 causal block-skip tile grid centered inside right inset (x=404..568, y=20..172)
    tile_elems: list[str] = []
    for row in range(4):
        for col in range(4):
            tx = 425 + col * 32
            ty = 48 + row * 18
            if row > col:
                # Full active lower-triangle causal tile
                tile_elems.append(
                    f'    <rect x="{tx}" y="{ty}" width="26" height="14" rx="3" '
                    f'fill="{theme.emerald}" opacity="0.88"/>'
                )
            elif row == col:
                # Diagonal partial causal masked tile
                tile_elems.append(
                    f'    <rect x="{tx}" y="{ty}" width="26" height="14" rx="3" '
                    f'fill="{theme.amber}" opacity="0.88"/>'
                )
            else:
                # Skipped upper-triangle block
                tile_elems.append(
                    f'    <rect x="{tx}" y="{ty}" width="26" height="14" rx="3" '
                    f'fill="{skip_fill}" stroke="{theme.border}" stroke-width="0.9" '
                    f'stroke-dasharray="2.5 2"/>'
                )

    visual = f'''    <text x="418" y="38" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" letter-spacing="0.6" fill="{theme.emerald}">CAUSAL BLOCK SKIP</text>
{chr(10).join(tile_elems)}
    <line x1="418" y1="126" x2="554" y2="126" stroke="{theme.border}" stroke-width="0.85"/>
    <rect x="418" y="135" width="64" height="24" rx="5.5" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="0.9"/>
    <text x="450" y="150" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" fill="{theme.emerald}">O(N) SRAM</text>
    <rect x="490" y="135" width="64" height="24" rx="5.5" fill="{stat_bg}" stroke="{theme.border}" stroke-width="0.9"/>
    <text x="522" y="150" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" font-weight="700" fill="{theme.ink}">144x RAM</text>'''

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
    """Render the 1200x265 three-column Engineering Stack bento matrix."""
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
    col_h = 184
    col_gap = 20
    start_x = 28
    col_y = 62

    col_svgs: list[str] = []
    for c_idx, (title, tag, accent, rows) in enumerate(columns):
        cx = start_x + c_idx * (col_w + col_gap)
        row_elems: list[str] = []
        for r_idx, row_tags in enumerate(rows):
            ry = col_y + 52 + r_idx * 39
            px = cx + 18
            for t_idx, item in enumerate(row_tags):
                pw = max(62, int(len(item) * 6.8 + 24))
                is_lead = r_idx == 0 and t_idx == 0
                bg = theme.emerald_soft if (is_lead and c_idx == 0) else pill_bg
                stroke = theme.emerald_border if (is_lead and c_idx == 0) else theme.border
                txt_col = theme.emerald if (is_lead and c_idx == 0) else theme.ink
                row_elems.append(
                    f'    <rect x="{px}" y="{ry}" width="{pw}" height="28" rx="8" '
                    f'fill="{bg}" stroke="{stroke}" stroke-width="0.95"/>\n'
                    f'    <text x="{px + pw / 2:.1f}" y="{ry + 18:.1f}" text-anchor="middle" '
                    f'font-family="{FONT_MONO}" font-size="10.5" font-weight="600" '
                    f'fill="{txt_col}">{_xml_text(item)}</text>'
                )
                px += pw + 8

        col_svgs.append(
            f'''  <g>
    <rect x="{cx}" y="{col_y}" width="{col_w}" height="{col_h}" rx="14" fill="{col_bg}" stroke="{theme.border}" stroke-width="1"/>
    <rect x="{cx + 18}" y="{col_y + 18}" width="10" height="10" rx="3" fill="{accent}"/>
    <text x="{cx + 36}" y="{col_y + 27.5}" font-family="{FONT_SANS}" font-size="14" font-weight="700" fill="{theme.ink}">{_xml_text(title)}</text>
    <text x="{cx + col_w - 18}" y="{col_y + 27}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="0.6" fill="{accent}">{tag}</text>
    <line x1="{cx + 18}" y1="{col_y + 40}" x2="{cx + col_w - 18}" y2="{col_y + 40}" stroke="{theme.border}" stroke-width="0.8"/>
{chr(10).join(row_elems)}
  </g>'''
        )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 265" width="1200" height="265" role="img" aria-label="Engineering Stack Bento Matrix">
  <rect x="1" y="1" width="1198" height="263" rx="18" fill="{theme.card}" stroke="{theme.border}" stroke-width="1.2"/>
  <text x="28" y="31" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.9" fill="{theme.emerald}">{_xml_text("ENGINEERING STACK \u00b7 CORE CAPABILITIES & TOOLING")}</text>
  <text x="1172" y="31" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{theme.muted}">{_xml_text("PYTORCH \u00b7 TRITON \u00b7 PYTHON 3.12")}</text>
  <line x1="28" y1="45" x2="1172" y2="45" stroke="{theme.border}" stroke-width="0.9"/>

{chr(10).join(col_svgs)}
</svg>
'''
    return _ensure_pure_ascii_svg(svg, f"stack-matrix-{theme.name}")


def render_footer_svg(theme: ThemeTokens) -> str:
    """Render the 1200x104 studio closing footer SVG."""
    glow_op = "0.18" if theme.name == "dark" else "0.11"
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 104" width="1200" height="104" role="img" aria-label="Studio Closing Footer">
  <defs>
    <pattern id="footerDotGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{theme.dot}" opacity="0.68"/>
    </pattern>
    <radialGradient id="footerGlow" cx="6%" cy="50%" r="36%">
      <stop offset="0%" stop-color="{theme.emerald}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{theme.emerald}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="footerClip">
      <rect x="1" y="1" width="1198" height="102" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#footerClip)">
    <rect x="0" y="0" width="1200" height="104" fill="{theme.card}"/>
    <rect x="0" y="0" width="1200" height="104" fill="url(#footerDotGrid)"/>
    <rect x="0" y="0" width="1200" height="104" fill="url(#footerGlow)"/>

    <circle cx="38" cy="52" r="8.5" fill="{theme.emerald}" opacity="0.22"/>
    <circle cx="38" cy="52" r="4.2" fill="{theme.emerald}"/>

    <text x="58" y="47" font-family="{FONT_MONO}" font-size="12" font-weight="700" fill="{theme.ink}">{_xml_text("First-principles implementations \u00b7 Deterministic benchmarks \u00b7 Verified CI")}</text>
    <text x="58" y="69" font-family="{FONT_SANS}" font-size="12.5" font-weight="400" fill="{theme.secondary}">Reproducible ML systems, rigorous LLM evaluation, and clean production engineering.</text>

    <rect x="836" y="34" width="334" height="36" rx="10" fill="{theme.emerald_soft}" stroke="{theme.emerald_border}" stroke-width="1"/>
    <text x="1003" y="56" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.2" font-weight="700" fill="{theme.emerald}">{_xml_text("Open to AI & ML Engineer roles \u00b7 London / UK")}</text>
  </g>

  <rect x="1" y="1" width="1198" height="102" rx="16" fill="none" stroke="{theme.border}" stroke-width="1.2"/>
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
