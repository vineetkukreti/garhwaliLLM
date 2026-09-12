#!/usr/bin/env python3
"""
Logo Designer MCP Server
A specialized Model Context Protocol (MCP) server for designing, generating,
and exporting brand logos, bilingual hybrid wordmarks, and visual identity assets
for 'कafal AI' and low-resource language initiatives.
"""

import os
import sys
import json
import math
from pathlib import Path
from typing import Dict, Any, Optional, List
import cairosvg
from mcp.server.mcpserver import MCPServer

# Initialize MCP Server
mcp = MCPServer("logo-designer")

# Default Brand Constants
DEFAULT_PRIMARY = "#1B4332"     # Himalayan Pine Forest
DEFAULT_SECONDARY = "#52B788"   # Mountain Mint
DEFAULT_ACCENT = "#C84B31"      # Ripe Kafal Berry Crimson
DEFAULT_BG = "#FFFFFF"          # Snow White
DEFAULT_INK = "#17352B"         # Deep Slate Ink

def _ensure_dir(path_str: str) -> Path:
    p = Path(path_str)
    p.parent.mkdir(parents=True, exist_ok=True)
    return p

def _build_svg_defs(primary: str, secondary: str, accent: str) -> str:
    return f"""
  <defs>
    <linearGradient id="pineGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{primary}"/>
      <stop offset="100%" stop-color="#081C15"/>
    </linearGradient>
    <linearGradient id="berryGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#E63946"/>
      <stop offset="100%" stop-color="{accent}"/>
    </linearGradient>
    <linearGradient id="snowGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#DEEFE5"/>
    </linearGradient>
    <linearGradient id="aiGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{primary}"/>
      <stop offset="100%" stop-color="{secondary}"/>
    </linearGradient>
    <filter id="softShadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-opacity="0.18"/>
    </filter>
    <filter id="glowEffect" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>
"""

def _generate_horizontal_lockup(brand_name: str, native_glyph: str, subtitle: str, primary: str, secondary: str, accent: str) -> str:
    first_char = native_glyph if native_glyph else brand_name[0]
    roman_part = brand_name[len(first_char):] if brand_name.startswith(first_char) else brand_name
    
    if roman_part.endswith("AI") or roman_part.endswith("ai"):
        word = roman_part[:-2].strip()
        ai_badge = "AI"
    else:
        word = roman_part.strip()
        ai_badge = ""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 120" fill="none">
{_build_svg_defs(primary, secondary, accent)}
  <!-- Left Squircle Emblem (90x90) -->
  <g transform="translate(15, 15)">
    <rect width="90" height="90" rx="22" fill="url(#pineGrad)" filter="url(#softShadow)"/>
    
    <!-- Mountain Base Silhouette inside Icon -->
    <polygon points="26,72 50,40 74,72" fill="{secondary}" opacity="0.85"/>
    <!-- Mountain Snow Cap -->
    <polygon points="50,40 42,53 47,49 50,55 53,49 58,53" fill="url(#snowGrad)"/>

    <!-- Native Glyph in Pure White -->
    <text x="35" y="65" font-family="'Noto Sans Devanagari', 'Mukta', sans-serif" font-size="44" font-weight="800" fill="#FFFFFF" text-anchor="middle">{first_char}</text>

    <!-- Radiant Red Kafal Berry Accent -->
    <circle cx="68" cy="32" r="8" fill="url(#berryGrad)"/>
    <circle cx="66" cy="30" r="2.5" fill="#FFFFFF" opacity="0.8"/>
  </g>

  <!-- Wordmark Section -->
  <g transform="translate(125, 68)">
    <text x="0" y="0" font-family="'Noto Sans Devanagari', 'Mukta', sans-serif" font-size="46" font-weight="800" fill="{primary}">{first_char}</text>
    <text x="36" y="-3" font-family="'DM Sans', 'Inter', sans-serif" font-size="42" font-weight="800" fill="{primary}" letter-spacing="-1">{word}</text>
    <text x="{36 + len(word)*24 + 10}" y="-3" font-family="'DM Sans', 'Inter', sans-serif" font-size="42" font-weight="900" fill="url(#aiGrad)" letter-spacing="-0.5">{ai_badge}</text>
    <text x="2" y="24" font-family="'DM Sans', 'Inter', sans-serif" font-size="11.5" font-weight="700" fill="#61726C" letter-spacing="1.8">{subtitle}</text>
  </g>
</svg>"""

def _generate_squircle_app_icon(brand_name: str, native_glyph: str, primary: str, secondary: str, accent: str) -> str:
    first_char = native_glyph if native_glyph else brand_name[0]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" fill="none">
{_build_svg_defs(primary, secondary, accent)}
  <!-- Squircle Base Tile -->
  <rect width="512" height="512" rx="128" fill="url(#pineGrad)" filter="url(#softShadow)"/>
  
  <!-- Subtle Aipan Radial Rays -->
  <g opacity="0.08" stroke="#FFFFFF" stroke-width="2">
    <line x1="256" y1="40" x2="256" y2="472"/>
    <line x1="40" y1="256" x2="472" y2="256"/>
    <line x1="100" y1="100" x2="412" y2="412"/>
    <line x1="100" y1="412" x2="412" y2="100"/>
  </g>

  <!-- Background Mountain Range -->
  <polygon points="120,410 260,190 400,410" fill="{secondary}" opacity="0.6"/>
  <polygon points="260,190 220,250 245,240 260,260 275,240 300,250" fill="url(#snowGrad)"/>
  
  <polygon points="60,410 170,260 280,410" fill="{primary}" opacity="0.8"/>
  <polygon points="170,260 140,305 158,298 170,312 182,298 200,305" fill="url(#snowGrad)"/>

  <!-- Foreground Native Glyph -->
  <text x="256" y="375" font-family="'Noto Sans Devanagari', 'Mukta', sans-serif" font-size="230" font-weight="800" fill="#FFFFFF" text-anchor="middle" filter="url(#glowEffect)">{first_char}</text>

  <!-- Radiant Giant Kafal Berry -->
  <circle cx="370" cy="160" r="42" fill="url(#berryGrad)"/>
  <circle cx="358" cy="148" r="14" fill="#FFFFFF" opacity="0.75"/>
  <path d="M370,118 C370,118 395,95 415,105 C415,128 392,130 370,118 Z" fill="{secondary}"/>
</svg>"""

def _generate_circular_seal(brand_name: str, native_glyph: str, subtitle: str, primary: str, secondary: str, accent: str) -> str:
    first_char = native_glyph if native_glyph else brand_name[0]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" fill="none">
{_build_svg_defs(primary, secondary, accent)}
  <!-- Outer Ring -->
  <circle cx="200" cy="200" r="185" stroke="{primary}" stroke-width="8" fill="#FAFCFA"/>
  <circle cx="200" cy="200" r="170" stroke="{secondary}" stroke-width="2" stroke-dasharray="4 6"/>
  
  <!-- Central Shield -->
  <circle cx="200" cy="200" r="120" fill="url(#pineGrad)"/>
  
  <!-- Mountain Peaks inside shield -->
  <polygon points="110,260 200,140 290,260" fill="{secondary}" opacity="0.7"/>
  <polygon points="200,140 180,170 192,165 200,175 208,165 220,170" fill="url(#snowGrad)"/>
  
  <!-- Native Glyph -->
  <text x="200" y="250" font-family="'Noto Sans Devanagari', 'Mukta', sans-serif" font-size="110" font-weight="800" fill="#FFFFFF" text-anchor="middle">{first_char}</text>

  <!-- Berry at Apex -->
  <circle cx="200" cy="120" r="18" fill="url(#berryGrad)"/>
  <circle cx="195" cy="115" r="6" fill="#FFFFFF" opacity="0.8"/>

  <!-- Curved Path Text -->
  <path id="textPathTop" d="M 50,200 A 150,150 0 0,1 350,200" fill="none"/>
  <path id="textPathBottom" d="M 350,200 A 150,150 0 0,1 50,200" fill="none"/>
  
  <text font-family="'DM Sans', 'Inter', sans-serif" font-size="17" font-weight="800" fill="{primary}" letter-spacing="4">
    <textPath href="#textPathTop" startOffset="50%" text-anchor="middle">
      {brand_name.upper()} · FOUNDATION
    </textPath>
  </text>
  <text font-family="'DM Sans', 'Inter', sans-serif" font-size="13" font-weight="700" fill="#61726C" letter-spacing="3">
    <textPath href="#textPathBottom" startOffset="50%" text-anchor="middle">
      {subtitle}
    </textPath>
  </text>
</svg>"""

@mcp.tool()
def generate_brand_logo(
    brand_name: str = "कafal AI",
    native_glyph: str = "क",
    style: str = "horizontal_lockup",
    primary_color: str = DEFAULT_PRIMARY,
    secondary_color: str = DEFAULT_SECONDARY,
    accent_color: str = DEFAULT_ACCENT,
    subtitle: str = "HIMALAYAN CULTURAL AI FOUNDATION",
    output_path: Optional[str] = None,
    export_png: bool = True,
    png_width: int = 1024
) -> Dict[str, Any]:
    """
    Generates a production-grade SVG and PNG logo for the specified brand.
    
    Styles:
    - 'horizontal_lockup': Header banner format with emblem and hybrid wordmark.
    - 'squircle_app_icon': iOS/macOS squircle tile for app icons & avatars.
    - 'circular_seal': Academic and cultural heritage round seal.
    """
    style_clean = style.lower().strip()
    if style_clean == "squircle_app_icon" or style_clean == "app_icon":
        svg_code = _generate_squircle_app_icon(brand_name, native_glyph, primary_color, secondary_color, accent_color)
        default_file = "assets/kafal_app_icon.svg"
    elif style_clean == "circular_seal" or style_clean == "seal":
        svg_code = _generate_circular_seal(brand_name, native_glyph, subtitle, primary_color, secondary_color, accent_color)
        default_file = "assets/kafal_seal.svg"
    else:
        svg_code = _generate_horizontal_lockup(brand_name, native_glyph, subtitle, primary_color, secondary_color, accent_color)
        default_file = "assets/kafal_logo_horizontal.svg"

    target_svg = Path(output_path) if output_path else Path(default_file)
    target_svg.parent.mkdir(parents=True, exist_ok=True)
    
    with open(target_svg, "w", encoding="utf-8") as f:
        f.write(svg_code)

    png_path = None
    if export_png:
        png_path = str(target_svg.with_suffix(".png"))
        cairosvg.svg2png(bytestring=svg_code.encode("utf-8"), write_to=png_path, output_width=png_width)

    return {
        "status": "success",
        "brand_name": brand_name,
        "style": style_clean,
        "svg_path": str(target_svg.resolve()),
        "png_path": png_path,
        "primary_color": primary_color,
        "accent_color": accent_color,
        "svg_length": len(svg_code)
    }

@mcp.tool()
def export_complete_brand_kit(
    brand_name: str = "कafal AI",
    native_glyph: str = "क",
    output_dir: str = "assets/brand_kit"
) -> Dict[str, Any]:
    """
    Exports a complete ready-to-publish brand kit:
    - Horizontal Logo (SVG & PNG 1920x480)
    - App Icon & Squircle (512x512, 256x256, 128x128)
    - Browser Favicon (48x48, 32x32, 16x16)
    - Circular Heritage Seal (SVG & PNG 800x800)
    - Color Palette JSON tokens
    """
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    results = {}

    # 1. Horizontal Logo
    h_svg = _generate_horizontal_lockup(brand_name, native_glyph, "HIMALAYAN CULTURAL AI FOUNDATION", DEFAULT_PRIMARY, DEFAULT_SECONDARY, DEFAULT_ACCENT)
    h_svg_file = out_dir / "logo_horizontal.svg"
    with open(h_svg_file, "w", encoding="utf-8") as f:
        f.write(h_svg)
    h_png = out_dir / "logo_horizontal.png"
    cairosvg.svg2png(bytestring=h_svg.encode("utf-8"), write_to=str(h_png), output_width=1920)
    results["logo_horizontal"] = {"svg": str(h_svg_file), "png": str(h_png)}

    # 2. App Icon Squircle
    icon_svg = _generate_squircle_app_icon(brand_name, native_glyph, DEFAULT_PRIMARY, DEFAULT_SECONDARY, DEFAULT_ACCENT)
    icon_svg_file = out_dir / "app_icon.svg"
    with open(icon_svg_file, "w", encoding="utf-8") as f:
        f.write(icon_svg)
    
    icon_sizes = [512, 256, 128]
    icon_pngs = {}
    for size in icon_sizes:
        ipng = out_dir / f"app_icon_{size}x{size}.png"
        cairosvg.svg2png(bytestring=icon_svg.encode("utf-8"), write_to=str(ipng), output_width=size, output_height=size)
        icon_pngs[f"{size}x{size}"] = str(ipng)
    results["app_icons"] = icon_pngs

    # 3. Favicons
    fav_sizes = [48, 32, 16]
    fav_pngs = {}
    for size in fav_sizes:
        fpng = out_dir / f"favicon_{size}x{size}.png"
        cairosvg.svg2png(bytestring=icon_svg.encode("utf-8"), write_to=str(fpng), output_width=size, output_height=size)
        fav_pngs[f"{size}x{size}"] = str(fpng)
    results["favicons"] = fav_pngs

    # 4. Circular Seal
    seal_svg = _generate_circular_seal(brand_name, native_glyph, "DEVBHOOMI HERITAGE COMMONS", DEFAULT_PRIMARY, DEFAULT_SECONDARY, DEFAULT_ACCENT)
    seal_svg_file = out_dir / "seal.svg"
    with open(seal_svg_file, "w", encoding="utf-8") as f:
        f.write(seal_svg)
    seal_png = out_dir / "seal.png"
    cairosvg.svg2png(bytestring=seal_svg.encode("utf-8"), write_to=str(seal_png), output_width=800, output_height=800)
    results["seal"] = {"svg": str(seal_svg_file), "png": str(seal_png)}

    # 5. Brand Palette Tokens
    palette = {
        "brand_name": brand_name,
        "tokens": {
            "himalayan_pine": {"hex": DEFAULT_PRIMARY, "rgb": "27, 67, 50", "usage": "Primary brand, typography, emblem base"},
            "alpine_spruce": {"hex": "#081C15", "rgb": "8, 28, 21", "usage": "Dark background stops, high contrast text"},
            "mountain_mint": {"hex": DEFAULT_SECONDARY, "rgb": "82, 183, 136", "usage": "Active badges, borders, gradients"},
            "kafal_crimson": {"hex": DEFAULT_ACCENT, "rgb": "200, 75, 49", "usage": "Berry accent, notifications, focus states"},
            "berry_ruby": {"hex": "#E63946", "rgb": "230, 57, 70", "usage": "Vibrant berry highlight"},
            "snow_crest": {"hex": "#FFFFFF", "rgb": "255, 255, 255", "usage": "Clean white, glyph foreground"},
            "slate_ink": {"hex": DEFAULT_INK, "rgb": "23, 53, 43", "usage": "Body text, metadata"}
        }
    }
    palette_file = out_dir / "brand_tokens.json"
    with open(palette_file, "w", encoding="utf-8") as f:
        json.dump(palette, f, indent=2)
    results["palette"] = str(palette_file)

    return {
        "status": "success",
        "brand_name": brand_name,
        "output_directory": str(out_dir.resolve()),
        "generated_assets": results
    }

@mcp.tool()
def get_brand_guidelines(brand_name: str = "कafal AI") -> Dict[str, Any]:
    """
    Returns official design standards, typographic rules, and usage instructions.
    """
    return {
        "brand_name": brand_name,
        "hybrid_spelling": "Always spell with Devanagari 'क' followed immediately by Latin 'afal AI' with a single space before 'AI'.",
        "primary_typeface": "Noto Sans Devanagari for glyphs; DM Sans or Inter for Latin wordmarks.",
        "clear_space_rule": "Maintain minimum 1X clear space around all logos, where X equals the height of the 'क' emblem.",
        "minimum_sizes": {
            "digital_horizontal": "140px width",
            "digital_icon": "16px x 16px",
            "print": "25mm width"
        },
        "mission_tagline": "The Open Cultural AI Foundation for Uttarakhand (100% Non-Commercial Heritage Sanctuary)",
        "forbidden_uses": [
            "Do NOT replace Devanagari 'क' with plain Latin 'K' in formal brand marks.",
            "Do NOT apply drop shadows directly to flat text.",
            "Do NOT stretch or distort the aspect ratio of the mountain crest."
        ]
    }

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
