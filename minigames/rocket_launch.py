#!/usr/bin/env python3
"""
minigames/rocket_launch.py — Quantum Odyssey: The Arithmetic Saga
==================================================================

🚀 ROCKET LAUNCH — Rapid-fire math to fuel a rocket!

Gameplay
--------
* Goal: reach 10,000 m altitude.
* 10 rapid-fire arithmetic problems.
* Correct answer → +1,000 m and fuel boost.
* Wrong answer   → −500 m (fuel leak!).
* Time limit per question scales with difficulty.
* Dramatic 3-2-1 countdown, ASCII rocket that rises each round,
  fuel gauge, and altitude meter.

Main entry point
----------------
``play_rocket_launch(state, difficulty='beginner', num_problems=10)``
    → result dict
"""

import sys
import time
import random

from engine.display import (
    Colors, type_print, fast_print, print_box, print_separator,
    print_minigame_header, clear_screen, countdown_timer,
    render_health_bar, render_progress_bar, dramatic_pause,
)
from engine.input_handler import prompt_answer, press_enter_to_continue, normalize_and_check_answer
from puzzles.arithmetic import generate_mixed, generate_mental_math
from puzzles.puzzle_factory import get_rapid_puzzle


# ──────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────

_MAX_ALTITUDE = 10_000
_ALT_PER_CORRECT = 1_000
_ALT_PER_WRONG = -500

_TIME_LIMITS = {
    'beginner':     15,
    'intermediate': 10,
    'advanced':     7,
    'expert':       5,
    'master':       4,
}

# ──────────────────────────────────────────────────────────────────
# ASCII art helpers
# ──────────────────────────────────────────────────────────────────

def _rocket_art(altitude, max_alt, flames_size=1):
    """Return a list of strings depicting the rocket at a height.

    The rocket is always drawn the same, but the number of flame
    lines and a ground-distance indicator change with altitude.

    Args:
        altitude: Current altitude in metres.
        max_alt: Target altitude.
        flames_size: 1-3 controlling flame intensity.

    Returns:
        List of strings (one per line).
    """
    # Height ratio determines vertical blank offset (0-8 blank lines)
    ratio = max(0, min(altitude / max_alt, 1.0))
    pad_lines = int(ratio * 8)

    rocket = [
        f"{Colors.WHITE}           /\\{Colors.RESET}",
        f"{Colors.WHITE}          /  \\{Colors.RESET}",
        f"{Colors.CYAN}         / 🚀 \\{Colors.RESET}",
        f"{Colors.WHITE}        /______\\{Colors.RESET}",
        f"{Colors.BLUE}        |      |{Colors.RESET}",
        f"{Colors.BLUE}        |      |{Colors.RESET}",
        f"{Colors.CYAN}        | MATH |{Colors.RESET}",
        f"{Colors.CYAN}        |ROCKET|{Colors.RESET}",
        f"{Colors.BLUE}        |______|{Colors.RESET}",
        f"{Colors.WHITE}       /|      |\\{Colors.RESET}",
        f"{Colors.WHITE}      / |______| \\{Colors.RESET}",
    ]

    # Flames grow with altitude
    if flames_size >= 3:
        flames = [
            f"{Colors.RED}        🔥🔥🔥{Colors.RESET}",
            f"{Colors.YELLOW}       🔥🔥🔥🔥🔥{Colors.RESET}",
            f"{Colors.RED}      🔥🔥🔥🔥🔥🔥🔥{Colors.RESET}",
        ]
    elif flames_size >= 2:
        flames = [
            f"{Colors.RED}        🔥🔥🔥{Colors.RESET}",
            f"{Colors.YELLOW}       🔥🔥🔥🔥🔥{Colors.RESET}",
        ]
    else:
        flames = [
            f"{Colors.RED}         🔥🔥{Colors.RESET}",
        ]

    lines = []
    # Blank lines to push rocket "up"
    for _ in range(pad_lines):
        lines.append('')
    lines.extend(rocket)
    lines.extend(flames)

    return lines


def _render_dashboard(altitude, fuel_pct, question_num, total_questions,
                      last_result_msg=''):
    """Print the mission dashboard panel.

    Args:
        altitude: Current altitude in metres.
        fuel_pct: Fuel percentage 0-100.
        question_num: Current question number (1-indexed).
        total_questions: Total questions.
        last_result_msg: Optional string describing last answer result.
    """
    fast_print(f"{Colors.BOLD}{Colors.CYAN}"
               f"  ┌──────────────────────────────────────────┐{Colors.RESET}")
    fast_print(f"{Colors.CYAN}"
               f"  │  MISSION CONTROL          Q {question_num}/{total_questions}"
               f"          │{Colors.RESET}")
    fast_print(f"{Colors.CYAN}"
               f"  ├──────────────────────────────────────────┤{Colors.RESET}")

    # Altitude bar
    alt_bar = render_progress_bar(max(altitude, 0), _MAX_ALTITUDE, length=20,
                                  color=Colors.GREEN)
    alt_str = f"{max(altitude, 0):,}m / {_MAX_ALTITUDE:,}m"
    fast_print(f"{Colors.CYAN}  │{Colors.RESET}  ALT:  {alt_bar} {alt_str}")

    # Fuel bar
    fuel_filled = int(fuel_pct / 100 * 20)
    fuel_empty = 20 - fuel_filled
    if fuel_pct > 60:
        fc = Colors.GREEN
    elif fuel_pct > 30:
        fc = Colors.YELLOW
    else:
        fc = Colors.RED
    fuel_bar = f"{fc}{'█' * fuel_filled}{Colors.DIM}{'░' * fuel_empty}{Colors.RESET}"
    fast_print(f"{Colors.CYAN}  │{Colors.RESET}  FUEL: {fuel_bar} {int(fuel_pct)}%")

    if last_result_msg:
        fast_print(f"{Colors.CYAN}  │{Colors.RESET}  {last_result_msg}")

    fast_print(f"{Colors.CYAN}"
               f"  └──────────────────────────────────────────┘{Colors.RESET}")


# ──────────────────────────────────────────────────────────────────
# Main entry point
# ──────────────────────────────────────────────────────────────────

def play_rocket_launch(state, difficulty='beginner', num_problems=10):
    """Play the Rocket Launch minigame.

    Args:
        state: The game state object. Must support:
            - state.difficulty, state.level, state.player_name
            - state.update_stats(category, correct_bool)
            - state.combo_count, state.max_combo
            - state.add_xp(amount), state.add_gold(amount)
            - state.take_damage(amount), state.heal(amount)
        difficulty: Difficulty tier string.
        num_problems: How many math problems to answer.

    Returns:
        dict with keys: completed, score, correct, total,
        xp_earned, gold_earned, perfect.
    """
    clear_screen()
    print_minigame_header("ROCKET LAUNCH", icon='🚀', color=Colors.CYAN)
    type_print("  Fuel your rocket with MATH POWER!", delay=0.02, color=Colors.YELLOW)
    type_print(f"  Solve {num_problems} problems to reach {_MAX_ALTITUDE:,}m altitude!",
               delay=0.02, color=Colors.WHITE)
    type_print("  Each correct answer = +1,000m 🚀",
               delay=0.02, color=Colors.GREEN)
    type_print("  Each wrong answer  = −500m  💥",
               delay=0.02, color=Colors.RED)
    fast_print('')
    press_enter_to_continue("Press ENTER to begin launch sequence")

    # ── Countdown ──
    clear_screen()
    fast_print('')
    rocket_lines = _rocket_art(0, _MAX_ALTITUDE, flames_size=1)
    for line in rocket_lines:
        fast_print(line)
    fast_print('')
    countdown_timer(3, "LAUNCH SEQUENCE INITIATED")

    time_limit = _TIME_LIMITS.get(difficulty, 15)
    altitude = 0
    fuel_pct = 100.0
    correct_count = 0
    score = 0
    last_msg = ''

    for q_num in range(1, num_problems + 1):
        # ── Draw screen ──
        clear_screen()
        print_minigame_header("ROCKET LAUNCH", icon='🚀', color=Colors.CYAN)

        # Rocket art — flame size scales with altitude
        if altitude >= 7000:
            fs = 3
        elif altitude >= 4000:
            fs = 2
        else:
            fs = 1
        rocket_lines = _rocket_art(altitude, _MAX_ALTITUDE, flames_size=fs)
        for line in rocket_lines:
            fast_print(line)

        fast_print('')
        _render_dashboard(altitude, fuel_pct, q_num, num_problems, last_msg)
        fast_print('')

        # ── Generate problem ──
        puzzle = get_rapid_puzzle(difficulty)
        question = puzzle['question']
        correct_answer = str(puzzle['answer'])

        fast_print(f"  {Colors.BOLD}{Colors.YELLOW}  {question}{Colors.RESET}")
        fast_print(f"  {Colors.DIM}  (You have {time_limit}s to answer){Colors.RESET}")

        # ── Get timed answer ──
        start_time = time.time()
        answer = prompt_answer("  > Answer", color=Colors.YELLOW, allow_empty=True)
        elapsed = time.time() - start_time
        timed_out = elapsed > time_limit

        # ── Evaluate ──
        if timed_out:
            altitude += _ALT_PER_WRONG
            fuel_pct = max(0, fuel_pct - 10)
            last_msg = (f"{Colors.RED}⏱  TIME'S UP! Fuel leak! "
                        f"(Answer was {correct_answer}){Colors.RESET}")
            if hasattr(state, 'update_stats'):
                state.update_stats('arithmetic', False)
        elif normalize_and_check_answer(answer, correct_answer):
            correct_count += 1
            altitude += _ALT_PER_CORRECT
            fuel_pct = min(100, fuel_pct + 5)
            bonus = max(0, int((time_limit - elapsed) * 10))
            round_score = 100 + bonus
            score += round_score
            last_msg = (f"{Colors.GREEN}✓  CORRECT! +1,000m! "
                        f"(+{round_score} pts, {elapsed:.1f}s){Colors.RESET}")
            if hasattr(state, 'update_stats'):
                state.update_stats('arithmetic', True)
        else:
            altitude += _ALT_PER_WRONG
            fuel_pct = max(0, fuel_pct - 8)
            last_msg = (f"{Colors.RED}✗  WRONG! Fuel leak! −500m  "
                        f"(Answer was {correct_answer}){Colors.RESET}")
            if hasattr(state, 'update_stats'):
                state.update_stats('arithmetic', False)

        # Clamp altitude
        altitude = max(-2000, altitude)

        # Redraw screen to show updated rocket, fuel, altitude, and feedback immediately
        clear_screen()
        print_minigame_header("ROCKET LAUNCH", icon='🚀', color=Colors.CYAN)
        if altitude >= 7000:
            fs = 3
        elif altitude >= 4000:
            fs = 2
        else:
            fs = 1
        rocket_lines = _rocket_art(altitude, _MAX_ALTITUDE, flames_size=fs)
        for line in rocket_lines:
            fast_print(line)
        fast_print('')
        _render_dashboard(altitude, fuel_pct, q_num, num_problems, last_msg)
        fast_print('')
        dramatic_pause(1.2)
        
        last_msg = ''


    # ──────────────────────────────────────────────────────────────
    # Final results
    # ──────────────────────────────────────────────────────────────
    clear_screen()
    print_minigame_header("ROCKET LAUNCH", icon='🚀', color=Colors.CYAN)

    success = altitude >= _MAX_ALTITUDE
    perfect = correct_count == num_problems

    if success:
        # Show rocket at max height
        rocket_lines = _rocket_art(_MAX_ALTITUDE, _MAX_ALTITUDE, flames_size=3)
        for line in rocket_lines:
            fast_print(line)
        fast_print('')
        type_print("  ✨  MISSION COMPLETE!  ✨", color=Colors.GREEN + Colors.BOLD,
                   delay=0.04)
        type_print(f"  You reached {altitude:,}m — orbit achieved!",
                   color=Colors.GREEN)
        xp_earned = 150 + (50 if perfect else 0)
        gold_earned = 80 + (30 if perfect else 0)
    else:
        rocket_lines = _rocket_art(max(altitude, 0), _MAX_ALTITUDE, flames_size=1)
        for line in rocket_lines:
            fast_print(line)
        fast_print('')
        type_print("  💥  MISSION FAILED  💥", color=Colors.RED + Colors.BOLD,
                   delay=0.04)
        type_print(f"  Altitude reached: {max(altitude, 0):,}m / {_MAX_ALTITUDE:,}m",
                   color=Colors.RED)
        xp_earned = max(30, correct_count * 15)
        gold_earned = max(10, correct_count * 8)

    if perfect:
        type_print("  🏆  PERFECT LAUNCH — Every answer correct!",
                   color=Colors.YELLOW + Colors.BOLD)

    # Stats summary
    fast_print('')
    print_separator('─', 44, color=Colors.CYAN)
    fast_print(f"  {Colors.BOLD}MISSION REPORT{Colors.RESET}", color=Colors.CYAN)
    print_separator('─', 44, color=Colors.CYAN)
    fast_print(f"  Correct answers : {Colors.GREEN}{correct_count}{Colors.RESET}"
               f" / {num_problems}")
    fast_print(f"  Final altitude  : {Colors.CYAN}{max(altitude, 0):,}m{Colors.RESET}")
    fast_print(f"  Score           : {Colors.YELLOW}{score}{Colors.RESET}")
    fast_print(f"  XP earned       : {Colors.GREEN}+{xp_earned}{Colors.RESET}")
    fast_print(f"  Gold earned     : {Colors.YELLOW}+{gold_earned}{Colors.RESET}")
    print_separator('─', 44, color=Colors.CYAN)

    # Apply rewards to state
    if hasattr(state, 'add_xp'):
        state.add_xp(xp_earned)
    if hasattr(state, 'add_gold'):
        state.add_gold(gold_earned)

    press_enter_to_continue()

    return {
        'completed': success,
        'score': score,
        'correct': correct_count,
        'total': num_problems,
        'xp_earned': xp_earned,
        'gold_earned': gold_earned,
        'perfect': perfect,
    }


# ──────────────────────────────────────────────────────────────────
# Standalone test
# ──────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    class _MockState:
        difficulty = 'beginner'
        level = 1
        player_name = 'TestPilot'
        combo_count = 0
        max_combo = 0
        def update_stats(self, cat, correct): pass
        def add_xp(self, n): pass
        def add_gold(self, n): pass
        def take_damage(self, n): pass
        def heal(self, n): pass

    result = play_rocket_launch(_MockState())
    print(result)
