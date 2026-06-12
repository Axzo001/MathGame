"""
display.py — Visual Engine for Quantum Odyssey: The Arithmetic Saga

This module provides all terminal rendering, animation, and visual effects
for the game. Every visual element — from banners and health bars to
battle HUDs and dramatic animations — lives here.

Usage:
    from engine.display import Colors, type_print, print_main_banner, ...

Dependencies: os, sys, time (standard library only)
"""

import os
import sys
import time
from engine.sound import play_sound



# ─────────────────────────────────────────────────────────────────────
#  ANSI Color Definitions
# ─────────────────────────────────────────────────────────────────────

class Colors:
    """ANSI color codes for terminal styling."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[35m'
    WHITE = '\033[97m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    BG_BLUE = '\033[44m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'


# ─────────────────────────────────────────────────────────────────────
#  Screen Utilities
# ─────────────────────────────────────────────────────────────────────

def clear_screen():
    """Clear the terminal screen (cross-platform)."""
    os.system('cls' if os.name == 'nt' else 'clear')


# ─────────────────────────────────────────────────────────────────────
#  Text Output Functions
# ─────────────────────────────────────────────────────────────────────

_last_type_sound_time = 0.0


def type_print(text, delay=0.02, color=Colors.RESET, end='\n'):
    """Print text character-by-character with a typewriter effect.

    Args:
        text:  The string to print.
        delay: Seconds between characters (default 0.02).
        color: ANSI color code applied to the whole string.
        end:   String appended after the last character (default newline).
    """
    global _last_type_sound_time
    if isinstance(delay, str):
        color = delay
        delay = 0.02
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        if char not in (' ', '\n', '\r', '\t'):
            current_time = time.time()
            if current_time - _last_type_sound_time > 0.08:
                play_sound('type')
                _last_type_sound_time = current_time
        time.sleep(delay)
    sys.stdout.write(Colors.RESET + end)
    sys.stdout.flush()




def fast_print(text, color=Colors.RESET, end='\n'):
    """Instantly print colored text (no typewriter effect).

    Args:
        text:  The string to print.
        color: ANSI color code.
        end:   String appended after the text (default newline).
    """
    sys.stdout.write(f"{color}{text}{Colors.RESET}{end}")
    sys.stdout.flush()


# ─────────────────────────────────────────────────────────────────────
#  Banners & Separators
# ─────────────────────────────────────────────────────────────────────

def print_main_banner():
    """Display the epic main-menu ASCII art banner.

    The banner is ~68 characters wide and uses cyan + yellow colors
    for a vibrant, dramatic look.
    """
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
    ╔══════════════════════════════════════════════════════════════╗
    ║  {Colors.YELLOW}  ██████  ██    ██  █████  ███    ██ ████████ ██    ██ ███    ███{Colors.CYAN}  ║
    ║  {Colors.YELLOW}  ██    ██ ██    ██ ██   ██ ████   ██    ██    ██    ██ ████  ████{Colors.CYAN}  ║
    ║  {Colors.YELLOW}  ██    ██ ██    ██ ███████ ██ ██  ██    ██    ██    ██ ██ ████ ██{Colors.CYAN}  ║
    ║  {Colors.YELLOW}  ██ ▄▄ ██ ██    ██ ██   ██ ██  ██ ██    ██    ██    ██ ██  ██  ██{Colors.CYAN}  ║
    ║  {Colors.YELLOW}   ██████   ██████  ██   ██ ██   ████    ██     ██████  ██      ██{Colors.CYAN}  ║
    ║  {Colors.YELLOW}      ▀▀                                                         {Colors.CYAN}  ║
    ║                                                              ║
    ║  {Colors.WHITE}{Colors.BOLD}      ⊹ ✦  O D Y S S E Y  ✦ ⊹{Colors.CYAN}                              ║
    ║  {Colors.YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.CYAN}  ║
    ║                                                              ║
    ║  {Colors.WHITE}     ✧ T H E   A R I T H M E T I C   S A G A ✧{Colors.CYAN}               ║
    ║                                                              ║
    ║  {Colors.DIM}{Colors.CYAN}  "Where mathematics becomes an epic adventure..."{Colors.RESET}{Colors.CYAN}{Colors.BOLD}          ║
    ╚══════════════════════════════════════════════════════════════╝
{Colors.RESET}"""
    sys.stdout.write(banner)
    sys.stdout.flush()


def print_chapter_banner(chapter_num, chapter_name, subtitle=''):
    """Print a styled chapter title card with decorative border.

    Args:
        chapter_num:  Integer chapter number.
        chapter_name: Name of the chapter (e.g. 'THE ARITHMOS PLAINS').
        subtitle:     Optional subtitle displayed in quotes beneath the name.
    """
    title_text = f"✦ Chapter {chapter_num}: {chapter_name} ✦"
    width = max(50, len(title_text) + 6)
    bar = '━' * width

    sys.stdout.write(f"\n{Colors.YELLOW}{Colors.BOLD}")
    sys.stdout.write(f"  {bar}\n")
    sys.stdout.write(f"  {title_text.center(width)}\n")
    if subtitle:
        sub = f'"{subtitle}"'
        sys.stdout.write(f"  {sub.center(width)}\n")
    sys.stdout.write(f"  {bar}\n")
    sys.stdout.write(f"{Colors.RESET}\n")
    sys.stdout.flush()


def print_separator(char='═', length=60, color=Colors.CYAN):
    """Print a decorative separator line.

    Args:
        char:   The character used for the line (default '═').
        length: Number of characters (default 60).
        color:  ANSI color code.
    """
    sys.stdout.write(f"{color}{char * length}{Colors.RESET}\n")
    sys.stdout.flush()


def print_box(lines, color=Colors.CYAN, width=60, title=''):
    """Print text inside a decorative Unicode box.

    Args:
        lines: List of strings (each becomes a row inside the box).
        color: Border color.
        width: Outer width of the box (including border characters).
        title: Optional title rendered in the top border.
    """
    inner = width - 2  # space between the two border characters

    # Top border
    if title:
        title_segment = f" {title} "
        remaining = inner - len(title_segment)
        left_fill = remaining // 2
        right_fill = remaining - left_fill
        top = (
            f"{color}╔{'═' * left_fill}"
            f"{Colors.WHITE}{Colors.BOLD}{title_segment}{Colors.RESET}"
            f"{color}{'═' * right_fill}╗{Colors.RESET}"
        )
    else:
        top = f"{color}╔{'═' * inner}╗{Colors.RESET}"

    sys.stdout.write(top + '\n')

    # Content rows
    for line in lines:
        visible = _strip_ansi(line)
        padding = inner - len(visible) - 1  # -1 for the leading space
        if padding < 0:
            padding = 0
        sys.stdout.write(
            f"{color}║{Colors.RESET} {line}{' ' * padding}{color}║{Colors.RESET}\n"
        )

    # Bottom border
    sys.stdout.write(f"{color}╚{'═' * inner}╝{Colors.RESET}\n")
    sys.stdout.flush()


def _strip_ansi(text):
    """Remove ANSI escape codes from *text* so we can measure visible length."""
    import re
    return re.sub(r'\033\[[0-9;]*m', '', text)


# ─────────────────────────────────────────────────────────────────────
#  Status Bars & Gauges
# ─────────────────────────────────────────────────────────────────────

def render_health_bar(current, maximum, length=20, label='HP'):
    """Return a colored health bar string.

    Color changes based on percentage:
        >60 %  → green
        30-60% → yellow
        <30 %  → red

    Args:
        current: Current health value.
        maximum: Maximum health value.
        length:  Character width of the bar (default 20).
        label:   Label printed before the bar (default 'HP').

    Returns:
        A string like  ``HP: ████████░░░░ 80/100``
    """
    if maximum <= 0:
        maximum = 1
    ratio = max(0.0, min(1.0, current / maximum))
    filled = int(ratio * length)
    empty = length - filled

    if ratio > 0.6:
        bar_color = Colors.GREEN
    elif ratio > 0.3:
        bar_color = Colors.YELLOW
    else:
        bar_color = Colors.RED

    bar = f"{bar_color}{'█' * filled}{Colors.DIM}{'░' * empty}{Colors.RESET}"
    return f"{Colors.BOLD}{label}: {bar} {current}/{maximum}{Colors.RESET}"


def render_xp_bar(current, needed, length=20):
    """Return a blue XP progress bar string.

    Args:
        current: Current XP within this level.
        needed:  XP required to reach the next level.
        length:  Character width of the bar (default 20).

    Returns:
        A string like  ``XP: ██████░░░░░░ 3400/5000``
    """
    if needed <= 0:
        needed = 1
    ratio = max(0.0, min(1.0, current / needed))
    filled = int(ratio * length)
    empty = length - filled

    bar = f"{Colors.BLUE}{'█' * filled}{Colors.DIM}{'░' * empty}{Colors.RESET}"
    return f"{Colors.BOLD}XP: {bar} {current}/{needed}{Colors.RESET}"


def render_progress_bar(current, maximum, length=20, fill_char='█', empty_char='░', color=None) -> str:
    """Return a generic text-based progress bar string.

    Args:
        current: Current progress value.
        maximum: Maximum progress value.
        length:  Character width of the bar (default 20).
        fill_char: Character for the filled portion.
        empty_char: Character for the empty portion.
        color: Optional ANSI color code.
    """
    if maximum <= 0:
        maximum = 1
    pct = max(0.0, min(1.0, current / maximum))
    fill_len = int(pct * length)
    empty_len = length - fill_len
    bar = fill_char * fill_len + empty_char * empty_len
    if color:
        return f"{color}{bar}{Colors.RESET}"
    return bar



def render_gold_display(amount):
    """Return a formatted gold display string.

    Args:
        amount: Integer gold count.

    Returns:
        A string like  ``🪙 1,250 Gold``
    """
    return f"{Colors.YELLOW}🪙 {amount:,} Gold{Colors.RESET}"


def print_status_bar(state):
    """Print a full-width status bar with player information.

    Displays player name, level, title, HP bar, XP bar, gold,
    current chapter/zone, and a brief inventory summary.

    Args:
        state: A GameState object (or compatible duck-typed object) with
               attributes: player_name, level, title, health, max_health,
               xp, get_xp_for_next_level(), gold, current_chapter,
               current_zone, inventory.
    """
    xp_current, xp_needed = state.get_xp_progress()

    print_separator('─', 68, Colors.DIM)

    # Row 1: Name / Level / Title
    fast_print(
        f"  {Colors.BOLD}{Colors.CYAN}{state.player_name}{Colors.RESET}"
        f"  {Colors.DIM}Lv.{state.level}{Colors.RESET}"
        f"  {Colors.MAGENTA}{state.title}{Colors.RESET}"
    )

    # Row 2: HP and XP bars
    hp_bar = render_health_bar(state.health, state.max_health, length=15)
    xp_bar = render_xp_bar(xp_current, xp_needed, length=15)
    fast_print(f"  {hp_bar}   {xp_bar}")

    # Row 3: Gold / Chapter / Zone / Inventory count
    gold_str = render_gold_display(state.gold)
    ch_str = f"{Colors.WHITE}Ch.{state.current_chapter}{Colors.RESET}"
    zone_str = f"Zone {state.current_zone}" if state.current_zone > 0 else "Hub"
    inv_count = len(state.inventory)
    fast_print(f"  {gold_str}   {ch_str} – {zone_str}   🎒 {inv_count} items")

    print_separator('─', 68, Colors.DIM)


# ─────────────────────────────────────────────────────────────────────
#  Timing & Suspense Helpers
# ─────────────────────────────────────────────────────────────────────

def slow_dots(count=3, delay=0.4):
    """Print dots slowly to build suspense.

    Args:
        count: Number of dots to print.
        delay: Seconds between each dot.
    """
    for _ in range(count):
        sys.stdout.write('.')
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write('\n')
    sys.stdout.flush()


def dramatic_pause(seconds=1.5):
    """Pause execution for dramatic effect.

    Args:
        seconds: How long to wait (default 1.5).
    """
    time.sleep(seconds)


# ─────────────────────────────────────────────────────────────────────
#  Animations
# ─────────────────────────────────────────────────────────────────────

def flash_text(text, times=3, delay=0.2, color=Colors.YELLOW):
    """Flash text on and off in the terminal.

    Args:
        text:  The message to flash.
        times: How many times to flash (default 3).
        delay: Seconds each flash is visible / invisible (default 0.2).
        color: Color for the flash text.
    """
    visible_len = len(_strip_ansi(text))
    for _ in range(times):
        sys.stdout.write(f"\r{color}{Colors.BOLD}{text}{Colors.RESET}")
        sys.stdout.flush()
        time.sleep(delay)
        sys.stdout.write(f"\r{' ' * (visible_len + 4)}")
        sys.stdout.flush()
        time.sleep(delay)
    # Leave the text visible at the end
    sys.stdout.write(f"\r{color}{Colors.BOLD}{text}{Colors.RESET}\n")
    sys.stdout.flush()


def animate_damage(amount):
    """Show a dramatic damage animation in red.

    Args:
        amount: Damage value to display (integer).
    """
    play_sound('damage')
    damage_text = f"  💥 -{amount} HP!"
    visible_len = len(damage_text) + 4
    for _ in range(2):
        sys.stdout.write(f"\r{Colors.RED}{Colors.BOLD}{damage_text}{Colors.RESET}")
        sys.stdout.flush()
        time.sleep(0.15)
        sys.stdout.write(f"\r{' ' * visible_len}")
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write(f"\r{Colors.RED}{Colors.BOLD}{damage_text}{Colors.RESET}\n")
    sys.stdout.flush()
    time.sleep(0.3)


def animate_xp_gain(amount):
    """Show a sparkly XP gain animation.

    Args:
        amount: XP gained (integer).
    """
    play_sound('xp')
    frames = [
        f"  ✨ +{amount} XP ✨",
        f"  ⭐ +{amount} XP ⭐",
        f"  ✨ +{amount} XP ✨",
    ]
    for frame in frames:
        sys.stdout.write(f"\r{Colors.CYAN}{Colors.BOLD}{frame}{Colors.RESET}")
        sys.stdout.flush()
        time.sleep(0.25)
    sys.stdout.write('\n')
    sys.stdout.flush()


def animate_gold_gain(amount):
    """Show a gold coin gain animation.

    Args:
        amount: Gold gained (integer).
    """
    play_sound('gold')
    frames = [
        f"  🪙 +{amount} Gold",
        f"  💰 +{amount} Gold",
        f"  🪙 +{amount} Gold",
    ]
    for frame in frames:
        sys.stdout.write(f"\r{Colors.YELLOW}{Colors.BOLD}{frame}{Colors.RESET}")
        sys.stdout.flush()
        time.sleep(0.2)
    sys.stdout.write('\n')
    sys.stdout.flush()


def animate_level_up(new_level, new_title=''):
    """Display an epic level-up animation with ASCII art.

    Args:
        new_level: The player's new level (integer).
        new_title: Optional new title string to display.
    """
    play_sound('levelup')
    level_str = str(new_level)
    art_lines = [
        "",
        f"{Colors.YELLOW}{Colors.BOLD}",
        "    ╔══════════════════════════════════════════════════════╗",
        "    ║                                                      ║",
        "    ║       ⬆  ⬆  ⬆   L E V E L   U P !   ⬆  ⬆  ⬆       ║",
        "    ║                                                      ║",
        "    ║          ┌─────────────────────────────┐              ║",
        f"    ║          │       ★  LEVEL {level_str:<4} ★         │              ║",
        "    ║          └─────────────────────────────┘              ║",
        "    ║                                                      ║",
    ]

    if new_title:
        padded_title = new_title[:30].ljust(30)
        art_lines.append(
            f"    ║      New Title: {Colors.CYAN}{padded_title}{Colors.YELLOW}{Colors.BOLD}     ║"
        )
        art_lines.append(
            "    ║                                                      ║"
        )

    art_lines.extend([
        f"    ║    {Colors.WHITE}Max HP increased!  Hints restored!{Colors.YELLOW}{Colors.BOLD}               ║",
        "    ║                                                      ║",
        "    ╚══════════════════════════════════════════════════════╝",
        f"{Colors.RESET}",
        "",
    ])

    art = '\n'.join(art_lines)

    # Flash the art
    for _ in range(2):
        clear_screen()
        sys.stdout.write(art)
        sys.stdout.flush()
        time.sleep(0.5)
        clear_screen()
        time.sleep(0.2)

    sys.stdout.write(art)
    sys.stdout.flush()
    time.sleep(1.5)


def print_achievement_unlock(name, description):
    """Display an achievement unlock banner.

    Args:
        name:        Achievement name (e.g. '🌟 First Steps').
        description: Short description of the achievement.
    """
    width = 50
    bar = '═' * (width - 2)

    # Calculate visible lengths for padding
    name_visible = _strip_ansi(name)
    name_pad = max(0, width - 4 - len(name_visible))
    desc_pad = max(0, width - 4 - len(description))

    sys.stdout.write(f"\n{Colors.YELLOW}{Colors.BOLD}")
    sys.stdout.write(f"  ╔{bar}╗\n")
    sys.stdout.write(f"  ║{'🏆  ACHIEVEMENT UNLOCKED!  🏆'.center(width - 2)}║\n")
    sys.stdout.write(f"  ║{' ' * (width - 2)}║\n")
    sys.stdout.write(f"  ║ {name}{' ' * name_pad} ║\n")
    sys.stdout.write(
        f"  ║ {Colors.DIM}{description}{' ' * desc_pad}"
        f"{Colors.RESET}{Colors.YELLOW}{Colors.BOLD} ║\n"
    )
    sys.stdout.write(f"  ║{' ' * (width - 2)}║\n")
    sys.stdout.write(f"  ╚{bar}╝\n")
    sys.stdout.write(f"{Colors.RESET}\n")
    sys.stdout.flush()
    time.sleep(1.0)


# ─────────────────────────────────────────────────────────────────────
#  Battle & Mini-game HUDs
# ─────────────────────────────────────────────────────────────────────

def print_battle_header(enemy_name, enemy_hp, enemy_max_hp, player_hp, player_max_hp):
    """Print the battle HUD showing both combatants' health.

    Args:
        enemy_name:   Name of the enemy.
        enemy_hp:     Enemy's current HP.
        enemy_max_hp: Enemy's maximum HP.
        player_hp:    Player's current HP.
        player_max_hp: Player's maximum HP.
    """
    print_separator('━', 60, Colors.RED)
    fast_print(f"  {Colors.RED}{Colors.BOLD}👹 {enemy_name}{Colors.RESET}")
    fast_print(
        f"     {render_health_bar(enemy_hp, enemy_max_hp, length=25, label='Enemy HP')}"
    )
    fast_print("")
    fast_print(f"  {Colors.GREEN}{Colors.BOLD}🗡️  YOU{Colors.RESET}")
    fast_print(
        f"     {render_health_bar(player_hp, player_max_hp, length=25, label='Your HP')}"
    )
    print_separator('━', 60, Colors.RED)


def print_minigame_header(name, icon='🎮', color=Colors.MAGENTA):
    """Display a styled mini-game title header.

    Args:
        name: Name of the mini-game.
        icon: Emoji/icon displayed beside the title (default 🎮).
        color: ANSI color code for the border and text.
    """
    width = 50
    bar = '═' * width
    title = f"{icon}  {name}  {icon}"

    sys.stdout.write(f"\n{color}{Colors.BOLD}")
    sys.stdout.write(f"  {bar}\n")
    sys.stdout.write(f"  {title.center(width)}\n")
    sys.stdout.write(f"  {bar}\n")
    sys.stdout.write(f"{Colors.RESET}\n")
    sys.stdout.flush()


# ─────────────────────────────────────────────────────────────────────
#  Dialogue
# ─────────────────────────────────────────────────────────────────────

def print_dialogue(speaker, text, color=Colors.CYAN):
    """Print NPC dialogue with the speaker name highlighted.

    Format::

        [Professor Figaro]: "Welcome, young Numerist!"

    Args:
        speaker: Name of the speaking character.
        text:    What they say.
        color:   Color for the speaker name (default cyan).
    """
    sys.stdout.write(f"\n  {color}{Colors.BOLD}[{speaker}]{Colors.RESET}: ")
    sys.stdout.flush()
    type_print(f'"{text}"', delay=0.02, color=Colors.WHITE)
    sys.stdout.write('\n')
    sys.stdout.flush()


# ─────────────────────────────────────────────────────────────────────
#  Countdown
# ─────────────────────────────────────────────────────────────────────

def countdown_timer(seconds, title=""):
    """Visual countdown from *seconds* down to GO!

    Args:
        seconds: Starting number for the countdown (typically 3).
        title:   Optional description title shown above the countdown.
    """
    if title:
        fast_print(f"  {Colors.BOLD}{Colors.YELLOW}⏳  {title}{Colors.RESET}")
    for i in range(seconds, 0, -1):
        sys.stdout.write(f"\r{Colors.YELLOW}{Colors.BOLD}  ⏳  {i}...{Colors.RESET}  ")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write(f"\r{Colors.GREEN}{Colors.BOLD}  🚀  GO!       {Colors.RESET}\n")
    sys.stdout.flush()
    time.sleep(0.3)


# ─────────────────────────────────────────────────────────────────────
#  End-Game Screens
# ─────────────────────────────────────────────────────────────────────

def print_game_over():
    """Display a dramatic Game Over screen with ASCII art."""
    play_sound('gameover')
    clear_screen()
    art = f"""
{Colors.RED}{Colors.BOLD}
    ╔══════════════════════════════════════════════════════╗
    ║                                                      ║
    ║            ██████╗  █████╗ ███╗   ███╗███████╗       ║
    ║           ██╔════╝ ██╔══██╗████╗ ████║██╔════╝       ║
    ║           ██║  ███╗███████║██╔████╔██║█████╗         ║
    ║           ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝         ║
    ║           ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗       ║
    ║            ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝       ║
    ║                                                      ║
    ║            ██████╗ ██╗   ██╗███████╗██████╗          ║
    ║           ██╔═══██╗██║   ██║██╔════╝██╔══██╗         ║
    ║           ██║   ██║██║   ██║█████╗  ██████╔╝         ║
    ║           ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗         ║
    ║           ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║         ║
    ║            ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝         ║
    ║                                                      ║
    ║      {Colors.DIM}The numbers have overwhelmed you...{Colors.RESET}{Colors.RED}{Colors.BOLD}           ║
    ║    {Colors.YELLOW}But every great mathematician failed first.{Colors.RED}     ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
{Colors.RESET}"""
    sys.stdout.write(art)
    sys.stdout.flush()
    time.sleep(2)


def print_victory():
    """Display an epic victory screen with ASCII art trophy / fireworks."""
    play_sound('victory')
    clear_screen()
    art = f"""
{Colors.YELLOW}{Colors.BOLD}
        ★  ·  ✦  ·  ★  ·  ✦  ·  ★  ·  ✦  ·  ★  ·  ✦
    ╔══════════════════════════════════════════════════════╗
    ║                                                      ║
    ║           ██╗   ██╗██╗ ██████╗████████╗              ║
    ║           ██║   ██║██║██╔════╝╚══██╔══╝              ║
    ║           ██║   ██║██║██║        ██║                  ║
    ║           ╚██╗ ██╔╝██║██║        ██║                  ║
    ║            ╚████╔╝ ██║╚██████╗   ██║                  ║
    ║             ╚═══╝  ╚═╝ ╚═════╝   ╚═╝                  ║
    ║                                                      ║
    ║            ██████╗ ██████╗ ██╗   ██╗██╗              ║
    ║           ██╔═══██╗██╔══██╗╚██╗ ██╔╝██║              ║
    ║           ██║   ██║██████╔╝ ╚████╔╝ ██║              ║
    ║           ██║   ██║██╔══██╗  ╚██╔╝  ╚═╝              ║
    ║           ╚██████╔╝██║  ██║   ██║   ██╗              ║
    ║            ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚═╝              ║
    ║                                                      ║
    ║     {Colors.CYAN}🏆  You are a true Math Champion!  🏆{Colors.YELLOW}           ║
    ║                                                      ║
    ║   {Colors.WHITE}The Quantum Realm bows before your intellect!{Colors.YELLOW}    ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
        ★  ·  ✦  ·  ★  ·  ✦  ·  ★  ·  ✦  ·  ★  ·  ✦
{Colors.RESET}"""

    # Flash the victory screen
    for _ in range(3):
        clear_screen()
        sys.stdout.write(art)
        sys.stdout.flush()
        time.sleep(0.5)
        clear_screen()
        time.sleep(0.15)

    sys.stdout.write(art)
    sys.stdout.flush()
    time.sleep(2)
