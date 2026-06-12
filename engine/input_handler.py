#!/usr/bin/env python3
"""
engine/input_handler.py — Quantum Odyssey: The Arithmetic Saga
════════════════════════════════════════════════════════════════
Centralised input utilities: choice menus, yes/no prompts,
free-text prompts, answer entry, inventory/stats viewers, and
press-enter-to-continue helpers.

Every user-facing input goes through this module so we can
consistently handle special commands ('save', 'quit') and
validate/retry on bad input.
"""

import os
import sys

# Platform-specific key reading imports
if os.name == 'nt':
    import msvcrt
else:
    import tty
    import termios

from engine.display import Colors, fast_print, print_separator, print_box
from engine.sound import play_sound
from engine.translation import tr


# ────────────────────────────────────────────────────────────────────
# Choice / Menu Prompt Keyboard Helpers
# ────────────────────────────────────────────────────────────────────

def read_key() -> str | None:
    """Reads a single keypress from the terminal, cross-platform and zero-dependency."""
    if not sys.stdin.isatty():
        return None

    if os.name == 'nt':
        ch = msvcrt.getch()
        if ch in (b'\x00', b'\xe0'):  # Special keys (arrows)
            ch2 = msvcrt.getch()
            if ch2 == b'H': return 'up'
            if ch2 == b'P': return 'down'
            if ch2 == b'K': return 'left'
            if ch2 == b'M': return 'right'
        if ch == b'\r': return 'enter'
        if ch == b'\x1b': return 'esc'
        try:
            return ch.decode('utf-8').lower()
        except:
            return None
    else:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
            if ch == '\x1b':
                # Escape sequence
                ch2 = sys.stdin.read(1)
                if ch2 == '[':
                    ch3 = sys.stdin.read(1)
                    if ch3 == 'A': return 'up'
                    elif ch3 == 'B': return 'down'
                    elif ch3 == 'C': return 'right'
                    elif ch3 == 'D': return 'left'
                elif ch2 == '\x1b':
                    return 'esc'
            elif ch in ('\r', '\n'):
                return 'enter'
            elif ch in ('\x7f', '\x08'):
                return 'backspace'
            elif ch == '\x1b':
                return 'esc'
            return ch.lower()
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def prompt_choice(options: list, allow_zero: bool = False, title: str = "Choose an option") -> int | str:
    """Show options and let player navigate using Up/Down arrows and ENTER.

    Special return values (strings):
        'save'  - player pressed 's' / selected save
        'quit'  - player pressed 'q' / selected quit
        'back'  - player cancelled/selected back
    """
    title = tr(title)
    options = [tr(opt) for opt in options]
    if not sys.stdin.isatty():
        # Fallback to standard numbered choice if not a TTY
        fast_print(f"\n  {Colors.BOLD}{Colors.CYAN}--- {title} ---{Colors.RESET}")
        for i, option in enumerate(options, 1):
            fast_print(f"    {Colors.BOLD}{Colors.CYAN}{i}.{Colors.RESET} {option}")
        if allow_zero:
            fast_print(f"    {Colors.BOLD}{Colors.CYAN}0.{Colors.RESET} Back / Cancel")
        fast_print("")
        
        while True:
            try:
                raw = input(f"{Colors.BOLD}{Colors.YELLOW}  ▶ Choose (1-{len(options)}): {Colors.RESET}").strip()
                low = raw.lower()
                if low == 'save': return 'save'
                if low in ('quit', 'q'): return 'quit'
                idx = int(raw)
                if allow_zero and idx == 0: return 'back'
                if 1 <= idx <= len(options): return idx - 1
            except ValueError:
                pass
            fast_print(f"  {Colors.RED}Invalid input. Please choose from the options above.{Colors.RESET}")

    selected = 0
    num_opts = len(options)
    total_choices = num_opts + (1 if allow_zero else 0)

    # Hide cursor
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

    try:
        # Header display
        fast_print("")
        print_separator('─', 60, Colors.CYAN)
        fast_print(f"  {Colors.BOLD}{Colors.YELLOW}▶ {title}{Colors.RESET}")
        print_separator('─', 60, Colors.CYAN)

        while True:
            # Render menu options
            for idx in range(num_opts):
                if idx == selected:
                    sys.stdout.write(f"  {Colors.BG_BLUE}{Colors.WHITE}{Colors.BOLD} ❯ {options[idx]} {Colors.RESET}\033[K\n")
                else:
                    sys.stdout.write(f"    {options[idx]}\033[K\n")

            if allow_zero:
                if selected == num_opts:
                    sys.stdout.write(f"  {Colors.BG_BLUE}{Colors.WHITE}{Colors.BOLD} ❯ 🔙 Back / Cancel {Colors.RESET}\033[K\n")
                else:
                    sys.stdout.write(f"    🔙 Back / Cancel\033[K\n")

            print_separator('─', 60, Colors.CYAN)
            fast_print(f"  {Colors.DIM}(Use ⬆/⬇ arrows, ENTER to select | [S]ave | [Q]uit){Colors.RESET}\033[K")

            key = read_key()

            # Clear menu display lines by moving cursor up to redraw
            lines_to_clear = total_choices + 2  # choices + bottom separator + helper text line
            sys.stdout.write(f"\033[{lines_to_clear}A")
            sys.stdout.flush()

            if key == 'up':
                play_sound('click')
                selected = (selected - 1) % total_choices
            elif key == 'down':
                play_sound('click')
                selected = (selected + 1) % total_choices
            elif key in ('backspace', 'esc'):
                play_sound('click')
                # Clean cursor position to end of menu
                sys.stdout.write(f"\033[{lines_to_clear}B\r")
                sys.stdout.flush()
                return 'back'
            elif key == 'enter':
                play_sound('click')
                sys.stdout.write(f"\033[{lines_to_clear}B\r")
                sys.stdout.flush()
                if allow_zero and selected == num_opts:
                    return 'back'
                return selected
            elif key == 's':
                play_sound('click')
                sys.stdout.write(f"\033[{lines_to_clear}B\r")
                sys.stdout.flush()
                return 'save'
            elif key == 'q':
                play_sound('click')
                sys.stdout.write(f"\033[{lines_to_clear}B\r")
                sys.stdout.flush()
                return 'quit'
    finally:
        # Show cursor again
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()



# ────────────────────────────────────────────────────────────────────
# Yes / No Prompt
# ────────────────────────────────────────────────────────────────────

def prompt_yes_no(question: str) -> bool:
    """Ask a yes/no question; return True for yes, False for no."""
    question = tr(question)
    while True:
        raw = input(f"\n  {Colors.BOLD}{Colors.YELLOW}{question} (y/n): {Colors.RESET}").strip().lower()
        if raw in ('y', 'yes'):
            return True
        if raw in ('n', 'no'):
            return False
        fast_print(f"  {Colors.RED}Please enter 'y' or 'n'.{Colors.RESET}")


# ────────────────────────────────────────────────────────────────────
# Free-Text Prompt
# ────────────────────────────────────────────────────────────────────

def prompt_text(prompt: str, allow_empty: bool = False) -> str:
    """Prompt the player for free-form text input."""
    prompt = tr(prompt)
    while True:
        raw = input(f"\n  {Colors.BOLD}{Colors.YELLOW}{prompt}: {Colors.RESET}").strip()
        if raw or allow_empty:
            return raw
        fast_print(f"  {Colors.RED}Please enter something.{Colors.RESET}")


# ────────────────────────────────────────────────────────────────────
# Answer Entry (numeric / text)
# ────────────────────────────────────────────────────────────────────

def prompt_answer(prompt: str = "Your answer", attempts: int = 3, color=Colors.YELLOW, allow_empty: bool = False) -> str:
    """Prompt for an answer string. Returns the raw string entered."""
    prompt = tr(prompt)
    while True:
        attempts_str = f"[Attempts left: {attempts}] " if attempts > 1 else ""
        try:
            ans = input(f"  {Colors.BOLD}{color}{attempts_str}{prompt}{Colors.RESET}").strip()
        except (KeyboardInterrupt, EOFError):
            return ""
        if ans or allow_empty:
            return ans
        fast_print(f"  {Colors.RED}Answer cannot be empty.{Colors.RESET}")
        if attempts > 1:
            attempts -= 1
        else:
            return ""


# ────────────────────────────────────────────────────────────────────
# Press ENTER
# ────────────────────────────────────────────────────────────────────

def press_enter_to_continue(message: str = "Press ENTER to continue") -> None:
    """Pause until the player presses Enter."""
    message = tr(message)
    input(f"\n  {Colors.BOLD}{Colors.GREEN}[{message}]{Colors.RESET}")


# ────────────────────────────────────────────────────────────────────
# Inventory & Stats Viewers
# ────────────────────────────────────────────────────────────────────

def show_inventory(state) -> None:
    """Pretty-print the player's current inventory."""
    fast_print(f"\n  {Colors.BOLD}{Colors.CYAN}🎒  {tr('INVENTORY')}{Colors.RESET}")
    print_separator('─', 40, Colors.CYAN)
    if not state.inventory:
        fast_print(f"  {Colors.DIM}({tr('empty')}){Colors.RESET}")
    else:
        counts: dict[str, int] = {}
        for item in state.inventory:
            counts[item] = counts.get(item, 0) + 1
        for item, qty in counts.items():
            fast_print(f"  • {item}  ×{qty}")
    print_separator('─', 40, Colors.CYAN)


def show_stats(state) -> None:
    """Pretty-print detailed player statistics."""
    fast_print(f"\n  {Colors.BOLD}{Colors.CYAN}📊  {tr('STATS')}{Colors.RESET}")
    print_separator('─', 40, Colors.CYAN)
    fast_print(f"  {tr('Name:')}           {state.player_name}")
    fast_print(f"  {tr('Level:')}          {state.level}")
    fast_print(f"  {tr('XP:')}             {state.xp} / {state.xp_to_next}")
    fast_print(f"  {tr('HP:')}             {state.hp} / {state.max_hp}")
    fast_print(f"  {tr('Gold:')}           {state.gold}")
    fast_print(f"  {tr('Problems Solved:')}{state.problems_solved}")
    fast_print(f"  {tr('Current Combo:')}  {state.combo}")
    fast_print(f"  {tr('Max Combo:')}      {state.max_combo}")
    fast_print(f"  {tr('Accuracy:')}       {state.accuracy_percent():.1f}%")
    print_separator('─', 40, Colors.CYAN)


def normalize_and_check_answer(user_ans: str, correct_ans: str) -> bool:
    """Robustly compare the user's answer to the correct answer.

    Handles leading/trailing whitespace, case insensitivity, float vs int
    equivalence, and sorted space/comma separated list matches.
    """
    u_str = user_ans.strip().lower()
    c_str = correct_ans.strip().lower()

    is_correct = False

    if u_str == c_str:
        is_correct = True
    else:
        # Attempt numeric evaluation
        try:
            if float(u_str) == float(c_str):
                is_correct = True
        except ValueError:
            pass

    if not is_correct:
        # Tokenized lists comparison (for lists of prime factors or coordinates, ignoring user order)
        def tokenize(s):
            s_clean = s.replace(',', ' ')
            return sorted(s_clean.split())

        u_tokens = tokenize(u_str)
        c_tokens = tokenize(c_str)

        if u_tokens and u_tokens == c_tokens:
            is_correct = True
        else:
            # Float conversion on tokens
            try:
                u_num_tokens = sorted([float(x) for x in u_tokens])
                c_num_tokens = sorted([float(x) for x in c_tokens])
                if u_num_tokens and u_num_tokens == c_num_tokens:
                    is_correct = True
            except ValueError:
                pass

    if is_correct:
        play_sound('correct')
    else:
        play_sound('wrong')

    return is_correct
