#!/usr/bin/env python3
"""
engine/scene_art.py — ASCII Art Scene Library for Quantum Odyssey
==================================================================

Provides rich text-based visual art for every zone, character, enemy,
and environment in the game. Each scene is a list of strings that can
be rendered with animate_scene() for a dramatic reveal effect.

Usage:
    from engine.scene_art import get_scene, animate_scene, get_character_art
    animate_scene(get_scene('meadow'))
"""

import sys
import time
from engine.display import Colors

# ─────────────────────────────────────────────────────────────────────
#  Core Renderer
# ─────────────────────────────────────────────────────────────────────

def animate_scene(lines: list, delay: float = 0.04, color: str = Colors.RESET) -> None:
    """Reveal a scene line by line with a cinematic wipe-down effect.

    Args:
        lines: List of strings (one per visual row).
        delay: Seconds between each line appearing.
        color: Base ANSI color code applied to each line.
    """
    for line in lines:
        sys.stdout.write(f"{color}{line}{Colors.RESET}\n")
        sys.stdout.flush()
        time.sleep(delay)


def print_scene(lines: list, color: str = Colors.RESET) -> None:
    """Print a scene instantly (no animation)."""
    for line in lines:
        sys.stdout.write(f"{color}{line}{Colors.RESET}\n")
    sys.stdout.flush()


def flash_scene(lines: list, times: int = 2, color: str = Colors.YELLOW) -> None:
    """Flash a scene art block for dramatic effect (boss encounter etc.)."""
    total_lines = len(lines)
    for _ in range(times):
        for line in lines:
            sys.stdout.write(f"{color}{line}{Colors.RESET}\n")
        sys.stdout.flush()
        time.sleep(0.35)
        # Move cursor up to overwrite
        sys.stdout.write(f"\033[{total_lines}A")
        sys.stdout.flush()
        time.sleep(0.15)
    # Final display
    for line in lines:
        sys.stdout.write(f"{color}{line}{Colors.RESET}\n")
    sys.stdout.flush()


# ─────────────────────────────────────────────────────────────────────
#  Zone / Environment Scenes
# ─────────────────────────────────────────────────────────────────────

_SCENES = {

    # ── Zone 1: Awakening Meadow ──────────────────────────────────────
    'meadow': [
        f"  {Colors.GREEN}╔══════════════════════════════════════════════════════════╗{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}  {Colors.YELLOW}☀️   ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·   ☀️{Colors.RESET}  {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}                                                          {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}   {Colors.CYAN}   ∿∿∿∿          ②+③=?         ∿∿∿∿∿{Colors.RESET}              {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}                                                          {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}   {Colors.GREEN}🌿🌿🌿  🌸  🌿🌿    {Colors.YELLOW}✦  {Colors.GREEN}🌿🌿🌿  🌸  🌿🌿🌿{Colors.RESET}  {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}   {Colors.GREEN}▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓{Colors.RESET}  {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}   {Colors.GREEN}░░ The Awakening Meadow ░░  {Colors.YELLOW}Glowing Math Glyphs Float...{Colors.RESET}  {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}╚══════════════════════════════════════════════════════════╝{Colors.RESET}",
    ],

    # ── Zone 2: Village of Sums ───────────────────────────────────────
    'village': [
        f"  {Colors.YELLOW}╔══════════════════════════════════════════════════════════╗{Colors.RESET}",
        f"  {Colors.YELLOW}║{Colors.RESET}                                                          {Colors.YELLOW}║{Colors.RESET}",
        f"  {Colors.YELLOW}║{Colors.RESET}   {Colors.WHITE}🏠[+]  🏠[-]   🏠[×]    🏠[÷]   🏠[=]{Colors.RESET}             {Colors.YELLOW}║{Colors.RESET}",
        f"  {Colors.YELLOW}║{Colors.RESET}   {Colors.WHITE}│ │     │ │     │ │      │ │     │ │{Colors.RESET}              {Colors.YELLOW}║{Colors.RESET}",
        f"  {Colors.YELLOW}║{Colors.RESET}   {Colors.WHITE}▀▀▀     ▀▀▀     ▀▀▀      ▀▀▀     ▀▀▀{Colors.RESET}              {Colors.YELLOW}║{Colors.RESET}",
        f"  {Colors.YELLOW}║{Colors.RESET}   {Colors.GREEN}▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓{Colors.RESET}  {Colors.YELLOW}║{Colors.RESET}",
        f"  {Colors.YELLOW}║{Colors.RESET}  {Colors.CYAN}🦉 Mayor Tally's Village — Numbers in Chaos!{Colors.RESET}          {Colors.YELLOW}║{Colors.RESET}",
        f"  {Colors.YELLOW}╚══════════════════════════════════════════════════════════╝{Colors.RESET}",
    ],

    # ── Zone 3: Multiplication Mines ─────────────────────────────────
    'mines': [
        f"  {Colors.DIM}╔══════════════════════════════════════════════════════════╗{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}  {Colors.YELLOW}💎  ×  ×  ×  ×  ×  ×  ×  ×  ×  ×  ×  💎{Colors.RESET}           {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}                                                          {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}  {Colors.CYAN}  ╔══╗   ╔══╗   ╔══╗{Colors.RESET}  {Colors.YELLOW}✦ ×-Crystals Glow ✦{Colors.RESET}      {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}  {Colors.CYAN}  ║×║   ║÷║   ║×║{Colors.RESET}                              {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}  {Colors.CYAN}  ╚══╝   ╚══╝   ╚══╝{Colors.RESET}                             {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}  {Colors.WHITE}▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓{Colors.RESET}  {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}  {Colors.YELLOW}⛏️  The Multiplication Mines — Error Sprites lurk!{Colors.RESET}  {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}╚══════════════════════════════════════════════════════════╝{Colors.RESET}",
    ],

    # ── Zone 4: Sequence Spire ────────────────────────────────────────
    'spire': [
        f"  {Colors.CYAN}╔══════════════════════════════════════════════════════════╗{Colors.RESET}",
        f"  {Colors.CYAN}║{Colors.RESET}           {Colors.WHITE}▲{Colors.RESET}                                          {Colors.CYAN}║{Colors.RESET}",
        f"  {Colors.CYAN}║{Colors.RESET}          {Colors.WHITE}▲▲▲{Colors.RESET}   {Colors.YELLOW}1, 1, 2, 3, 5, 8, ?  ∞{Colors.RESET}            {Colors.CYAN}║{Colors.RESET}",
        f"  {Colors.CYAN}║{Colors.RESET}         {Colors.WHITE}▲▲▲▲▲{Colors.RESET}                                       {Colors.CYAN}║{Colors.RESET}",
        f"  {Colors.CYAN}║{Colors.RESET}        {Colors.WHITE}║     ║{Colors.RESET}   {Colors.BLUE}∿∿∿Pattern Gates∿∿∿{Colors.RESET}              {Colors.CYAN}║{Colors.RESET}",
        f"  {Colors.CYAN}║{Colors.RESET}        {Colors.WHITE}║ ≋≋≋ ║{Colors.RESET}                                       {Colors.CYAN}║{Colors.RESET}",
        f"  {Colors.CYAN}║{Colors.RESET}       {Colors.WHITE}╔═══════╗{Colors.RESET}                                      {Colors.CYAN}║{Colors.RESET}",
        f"  {Colors.CYAN}║{Colors.RESET}  {Colors.BLUE}🔮 The Sequence Spire — Patterns unlock the path 🔮{Colors.RESET}  {Colors.CYAN}║{Colors.RESET}",
        f"  {Colors.CYAN}╚══════════════════════════════════════════════════════════╝{Colors.RESET}",
    ],

    # ── Zone 5: Boss Fortress ─────────────────────────────────────────
    'fortress': [
        f"  {Colors.RED}╔══════════════════════════════════════════════════════════╗{Colors.RESET}",
        f"  {Colors.RED}║{Colors.RESET}  {Colors.MAGENTA}⚡  ⚡  ⚡  ⚡  ⚡  ⚡  ⚡  ⚡  ⚡  ⚡  ⚡  ⚡{Colors.RESET}         {Colors.RED}║{Colors.RESET}",
        f"  {Colors.RED}║{Colors.RESET}                                                          {Colors.RED}║{Colors.RESET}",
        f"  {Colors.RED}║{Colors.RESET}      {Colors.WHITE}▓▓  ▓▓{Colors.RESET}  {Colors.DIM}|||{Colors.RESET}  {Colors.WHITE}▓▓▓▓▓▓▓{Colors.RESET}  {Colors.DIM}|||{Colors.RESET}  {Colors.WHITE}▓▓  ▓▓{Colors.RESET}         {Colors.RED}║{Colors.RESET}",
        f"  {Colors.RED}║{Colors.RESET}      {Colors.WHITE}▓▓  ▓▓{Colors.RESET}       {Colors.RED}╔═════════╗{Colors.RESET}       {Colors.WHITE}▓▓  ▓▓{Colors.RESET}         {Colors.RED}║{Colors.RESET}",
        f"  {Colors.RED}║{Colors.RESET}      {Colors.WHITE}▓▓▓▓▓▓{Colors.RESET}       {Colors.RED}║ ∞ + π ✗ ║{Colors.RESET}       {Colors.WHITE}▓▓▓▓▓▓{Colors.RESET}         {Colors.RED}║{Colors.RESET}",
        f"  {Colors.RED}║{Colors.RESET}      {Colors.WHITE}▓▓▓▓▓▓{Colors.RESET}       {Colors.RED}╚═════════╝{Colors.RESET}       {Colors.WHITE}▓▓▓▓▓▓{Colors.RESET}         {Colors.RED}║{Colors.RESET}",
        f"  {Colors.RED}║{Colors.RESET}  {Colors.MAGENTA}💀 Lord Miscalculus's Fortress — The Final Battle! 💀{Colors.RESET}  {Colors.RED}║{Colors.RESET}",
        f"  {Colors.RED}╚══════════════════════════════════════════════════════════╝{Colors.RESET}",
    ],

    # ── AI Quest Rooms ────────────────────────────────────────────────
    'ai_space': [
        f"  {Colors.BLUE}·  ·  ·  ✦  ·  ·  ·  ★  ·  ·  ·  ✦  ·  ·  ·  ★  ·  ·{Colors.RESET}",
        f"  {Colors.CYAN}        🌌  DEEP SPACE SECTOR  🌌{Colors.RESET}",
        f"  {Colors.DIM}    ╔══════════════════════════════════════╗{Colors.RESET}",
        f"  {Colors.BLUE}    ║  {Colors.WHITE}Starship HUD: Math Systems Online{Colors.BLUE}  ║{Colors.RESET}",
        f"  {Colors.BLUE}    ║  {Colors.YELLOW}▶ EQUATION LOCK DETECTED ◀{Colors.BLUE}          ║{Colors.RESET}",
        f"  {Colors.BLUE}    ╚══════════════════════════════════════╝{Colors.RESET}",
        f"  {Colors.DIM}·  ·  ·  ✦  ·  ·  ·  ★  ·  ·  ·  ✦  ·  ·  ·  ★  ·  ·{Colors.RESET}",
    ],
    'ai_dungeon': [
        f"  {Colors.DIM}▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}  {Colors.YELLOW}🔦  Ancient Dungeon — Riddles Echo in the Dark{Colors.RESET}  {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}                                                {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}    {Colors.WHITE}⊕  ⊕  ⊕{Colors.RESET}  {Colors.CYAN}Math Runes Pulse on the Wall{Colors.RESET}  {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}║{Colors.RESET}                                                {Colors.DIM}║{Colors.RESET}",
        f"  {Colors.DIM}▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓{Colors.RESET}",
    ],
    'ai_cyber': [
        f"  {Colors.GREEN}╔══[ NEON MEGACORP MAINFRAME ]═══════════════════╗{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}  {Colors.CYAN}> ENCRYPTION WALL DETECTED{Colors.RESET}                  {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}  {Colors.YELLOW}> DEPLOYING MATH CIPHER BREAKER...{Colors.RESET}         {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}║{Colors.RESET}  {Colors.WHITE}> AWAITING EQUATION SOLUTION...{Colors.RESET}              {Colors.GREEN}║{Colors.RESET}",
        f"  {Colors.GREEN}╚══════════════════════════════════════════════╝{Colors.RESET}",
    ],
    'ai_wizard': [
        f"  {Colors.MAGENTA}  *  .  ·  ✦  ·  Arcane Tower  ·  ✦  ·  .  *{Colors.RESET}",
        f"  {Colors.YELLOW}  ╔═══════════════════════════════════════╗{Colors.RESET}",
        f"  {Colors.YELLOW}  ║  🧙 Spell Scroll — Mathematical Sigil  ║{Colors.RESET}",
        f"  {Colors.YELLOW}  ║  {Colors.CYAN}✦ Ancient Equation Glows on Parchment ✦{Colors.YELLOW}  ║{Colors.RESET}",
        f"  {Colors.YELLOW}  ╚═══════════════════════════════════════╝{Colors.RESET}",
        f"  {Colors.MAGENTA}  *  .  ·  ✦  ·  ·  ·  ·  ·  ✦  ·  .  *{Colors.RESET}",
    ],
    'ai_generic': [
        f"  {Colors.CYAN}  ┌──────────────────────────────────────────┐{Colors.RESET}",
        f"  {Colors.CYAN}  │  {Colors.YELLOW}⚡ Quantum Anomaly Detected ⚡{Colors.CYAN}              │{Colors.RESET}",
        f"  {Colors.CYAN}  │  {Colors.WHITE}Math energy field is unstable in this area.{Colors.CYAN}  │{Colors.RESET}",
        f"  {Colors.CYAN}  │  {Colors.GREEN}Solve the equation to stabilize the zone.{Colors.CYAN}    │{Colors.RESET}",
        f"  {Colors.CYAN}  └──────────────────────────────────────────┘{Colors.RESET}",
    ],
}

# ─────────────────────────────────────────────────────────────────────
#  Character Portrait Art
# ─────────────────────────────────────────────────────────────────────

_CHARACTERS = {
    'figaro': [
        f"  {Colors.YELLOW}     (\\ /){Colors.RESET}",
        f"  {Colors.YELLOW}     ( o.o ){Colors.RESET}   {Colors.WHITE}Professor Figaro{Colors.RESET}",
        f"  {Colors.YELLOW}    _( > < )_{Colors.RESET}   {Colors.DIM}Red Fox · Arithmos Scholar{Colors.RESET}",
        f"  {Colors.YELLOW}   /  🔭  [ ]/  {Colors.RESET}",
        f"  {Colors.YELLOW}  (___|___|___){Colors.RESET}",
    ],
    'mayor_tally': [
        f"  {Colors.WHITE}     (^  ^){Colors.RESET}",
        f"  {Colors.WHITE}    (  🎩 )  {Colors.RESET}   {Colors.WHITE}Mayor Tally{Colors.RESET}",
        f"  {Colors.WHITE}   /🦉  🦉 \\{Colors.RESET}   {Colors.DIM}Wise Owl · Village Chief{Colors.RESET}",
        f"  {Colors.WHITE}  ( parchment ){Colors.RESET}",
    ],
    'miner_max': [
        f"  {Colors.DIM}   ____{Colors.RESET}",
        f"  {Colors.DIM}  /🦡  \\{Colors.RESET}   {Colors.WHITE}Miner Max{Colors.RESET}",
        f"  {Colors.DIM}  | ⛏️  |{Colors.RESET}   {Colors.DIM}Badger · Mine Foreman{Colors.RESET}",
        f"  {Colors.DIM}  \\____/{Colors.RESET}",
    ],
    'oracle_sera': [
        f"  {Colors.BLUE}   /^\\{Colors.RESET}",
        f"  {Colors.BLUE}  (🔭)(🔭){Colors.RESET}   {Colors.WHITE}Oracle Sera{Colors.RESET}",
        f"  {Colors.BLUE}   ||🦢||{Colors.RESET}   {Colors.DIM}Crane · Pattern Seer{Colors.RESET}",
        f"  {Colors.BLUE}  /˜˜˜˜˜\\{Colors.RESET}",
    ],
    'miscalculus': [
        f"  {Colors.RED}  ╔══════╗{Colors.RESET}",
        f"  {Colors.RED}  ║ >:( ║{Colors.RESET}   {Colors.RED}{Colors.BOLD}Lord Miscalculus{Colors.RESET}",
        f"  {Colors.RED}  ║ ∞=✗  ║{Colors.RESET}   {Colors.DIM}Chaos Math Tyrant{Colors.RESET}",
        f"  {Colors.RED}  ╚══════╝{Colors.RESET}",
        f"  {Colors.MAGENTA}  ⚡ ⚡ ⚡{Colors.RESET}",
    ],
    'glitch_goblin': [
        f"  {Colors.GREEN}   ◉  ◉{Colors.RESET}",
        f"  {Colors.GREEN}  (≈  ≈ ){Colors.RESET}   {Colors.GREEN}Glitch Goblin{Colors.RESET}",
        f"  {Colors.GREEN}  ( ~@~ ){Colors.RESET}   {Colors.DIM}Number Thief{Colors.RESET}",
        f"  {Colors.GREEN}   /|  |\\{Colors.RESET}",
    ],
    'null_knight': [
        f"  {Colors.DIM}  ╔═════╗{Colors.RESET}",
        f"  {Colors.DIM}  ║ [0] ║{Colors.RESET}   {Colors.WHITE}Null Knight{Colors.RESET}",
        f"  {Colors.DIM}  ╠═════╣{Colors.RESET}   {Colors.DIM}Zero Guardian{Colors.RESET}",
        f"  {Colors.DIM}  ║ ▓▓▓ ║{Colors.RESET}",
        f"  {Colors.DIM}  ╚═════╝{Colors.RESET}",
    ],
    'error_sprite': [
        f"  {Colors.RED}   ✗  ✗{Colors.RESET}",
        f"  {Colors.RED}   (  ){Colors.RESET}   {Colors.RED}Error Sprite{Colors.RESET}",
        f"  {Colors.RED}  ~~~~~{Colors.RESET}   {Colors.DIM}Glitch Bug{Colors.RESET}",
    ],
    # AI Quest NPCs
    'ai_hologram': [
        f"  {Colors.CYAN}  ╔══════╗{Colors.RESET}",
        f"  {Colors.CYAN}  ║ ◈  ◈ ║{Colors.RESET}   {Colors.CYAN}S.A.M. Hologram{Colors.RESET}",
        f"  {Colors.CYAN}  ║  AI  ║{Colors.RESET}   {Colors.DIM}Ship AI · Navigator{Colors.RESET}",
        f"  {Colors.CYAN}  ╚══════╝{Colors.RESET}",
    ],
    'merchant': [
        f"  {Colors.YELLOW}  ¯\\_(ツ)_/¯{Colors.RESET}",
        f"  {Colors.YELLOW}  [Merchant]{Colors.RESET}   {Colors.WHITE}Wandering Merchant{Colors.RESET}",
        f"  {Colors.YELLOW}  |🛍️ 🪙 |{Colors.RESET}   {Colors.DIM}Sells rare items{Colors.RESET}",
    ],
}

# ─────────────────────────────────────────────────────────────────────
#  Weather / Ambient Overlays
# ─────────────────────────────────────────────────────────────────────

_WEATHER = {
    'sunny': [
        f"  {Colors.YELLOW}  \\  |  /   ☀️   \\  |  /{Colors.RESET}",
        f"  {Colors.YELLOW}  —  ☀️ — — — ☀️ — — ☀️ —{Colors.RESET}",
        f"  {Colors.YELLOW}  /  |  \\       /  |  \\{Colors.RESET}",
    ],
    'storm': [
        f"  {Colors.DIM}  ☁️ ☁️  ☁️   ☁️ ☁️  ☁️{Colors.RESET}",
        f"  {Colors.YELLOW}     ⚡    ⚡       ⚡{Colors.RESET}",
        f"  {Colors.BLUE}  ╲  ╲  ╲  ╲  ╲  ╲  ╲{Colors.RESET}",
    ],
    'cave': [
        f"  {Colors.DIM}  ╔═══╦═══╦═══╦═══╦═══╗{Colors.RESET}",
        f"  {Colors.DIM}  ║ ∴ ║ ∴ ║ ∴ ║ ∴ ║ ∴ ║  {Colors.YELLOW}💎{Colors.RESET}",
        f"  {Colors.DIM}  ╝   ╚   ╝   ╚   ╝   ╚{Colors.RESET}",
    ],
    'stars': [
        f"  {Colors.BLUE}  ✦  ·  ·  ★  ·  ·  ✦  ·  ★{Colors.RESET}",
        f"  {Colors.BLUE}  ·  ★  ·  ·  ✦  ·  ·  ★  ·{Colors.RESET}",
        f"  {Colors.BLUE}  ✦  ·  ★  ·  ·  ✦  ·  ·  ★{Colors.RESET}",
    ],
    'neon': [
        f"  {Colors.MAGENTA}  ▐█▌  ▐█▌  ▐█▌  ▐█▌  ▐█▌{Colors.RESET}",
        f"  {Colors.GREEN}  NEON  CITY  GRID  ACTIVE{Colors.RESET}",
        f"  {Colors.CYAN}  ■  ■  ■  ■  ■  ■  ■  ■{Colors.RESET}",
    ],
}

# ─────────────────────────────────────────────────────────────────────
#  Room type banners for AI Quest
# ─────────────────────────────────────────────────────────────────────

_ROOM_BANNERS = {
    1:  "🌅  ROOM {n}  — The Adventure Begins",
    2:  "🚪  ROOM {n}  — Deeper Into the Unknown",
    3:  "⚡  ROOM {n}  — Tension Rises",
    4:  "🔥  ROOM {n}  — The Stakes Are Higher",
    5:  "💀  ROOM {n}  — Danger Level: Critical",
    6:  "🌌  ROOM {n}  — Beyond the Threshold",
    7:  "👑  ROOM {n}  — Elite Challenge",
    8:  "🏆  ROOM {n}  — Legendary Territory",
}

def get_room_banner(room_num: int) -> str:
    """Return a themed room banner based on room number."""
    key = min(room_num, 8)
    return _ROOM_BANNERS.get(key, f"✦  ROOM {room_num}  — Infinite Quest").format(n=room_num)


# ─────────────────────────────────────────────────────────────────────
#  Public API
# ─────────────────────────────────────────────────────────────────────

def get_scene(scene_key: str) -> list:
    """Return the art lines for a named scene, or a generic fallback."""
    return _SCENES.get(scene_key, _SCENES['ai_generic'])


def get_character_art(character_key: str) -> list:
    """Return the art lines for a named character portrait, or empty list."""
    return _CHARACTERS.get(character_key, [])


def get_weather(weather_key: str) -> list:
    """Return ambient weather/environment lines."""
    return _WEATHER.get(weather_key, [])


def infer_scene_from_theme(theme: str) -> str:
    """Guess the best scene key from a free-text adventure theme."""
    theme_lower = theme.lower()
    if any(w in theme_lower for w in ['space', 'star', 'ship', 'rocket', 'orbit', 'planet', 'galaxy']):
        return 'ai_space'
    if any(w in theme_lower for w in ['dungeon', 'castle', 'dragon', 'rpg', 'knight', 'sword', 'ancient']):
        return 'ai_dungeon'
    if any(w in theme_lower for w in ['cyber', 'hack', 'neon', 'corp', 'digital', 'matrix', 'circuit']):
        return 'ai_cyber'
    if any(w in theme_lower for w in ['wizard', 'magic', 'spell', 'tower', 'arcane', 'potion', 'mage']):
        return 'ai_wizard'
    return 'ai_generic'


def infer_weather_from_scene(scene_key: str) -> str:
    """Suggest an ambient weather overlay for a scene key."""
    mapping = {
        'meadow': 'sunny',
        'village': 'sunny',
        'mines': 'cave',
        'spire': 'stars',
        'fortress': 'storm',
        'ai_space': 'stars',
        'ai_dungeon': 'cave',
        'ai_cyber': 'neon',
        'ai_wizard': 'stars',
        'ai_generic': 'stars',
    }
    return mapping.get(scene_key, 'stars')
