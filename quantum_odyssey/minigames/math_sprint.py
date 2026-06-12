#!/usr/bin/env python3
"""
minigames/math_sprint.py — Quantum Odyssey: The Arithmetic Saga
================================================================

🏃 MATH SPRINT — 60-second speed challenge!

Gameplay
--------
* 60-second countdown (configurable).
* Answer as many problems as possible before time runs out.
* Problems start easy and get progressively harder on correct streaks.
* Combo multiplier: 3+ = 2×, 5+ = 3×, 10+ = 5×.
* Track progress bar, live timer, score, and streak display.
* Uses simple elapsed-time checks (no threading).

Main entry point
----------------
``play_math_sprint(state, difficulty='beginner', time_limit=60)``
    → result dict
"""

import sys
import time
import random

from engine.display import (
    Colors, type_print, fast_print, print_box, print_separator,
    print_minigame_header, clear_screen, countdown_timer,
    render_health_bar, render_progress_bar,
)
from engine.input_handler import prompt_answer, press_enter_to_continue, normalize_and_check_answer
from puzzles.arithmetic import generate_mixed, generate_mental_math
from puzzles.puzzle_factory import get_rapid_puzzle


# ──────────────────────────────────────────────────────────────────
# Difficulty escalation mapping
# ──────────────────────────────────────────────────────────────────

_DIFFICULTY_TIERS = ['beginner', 'intermediate', 'advanced', 'expert', 'master']


def _escalate_difficulty(base_difficulty, streak):
    """Return an escalated difficulty tier based on the current streak.

    Every 3 consecutive correct answers bumps the tier by one.
    """
    base_idx = _DIFFICULTY_TIERS.index(base_difficulty) if base_difficulty in _DIFFICULTY_TIERS else 0
    bump = streak // 3
    new_idx = min(base_idx + bump, len(_DIFFICULTY_TIERS) - 1)
    return _DIFFICULTY_TIERS[new_idx]


def _combo_multiplier(streak):
    """Return the score multiplier for the given streak count."""
    if streak >= 10:
        return 5
    elif streak >= 5:
        return 3
    elif streak >= 3:
        return 2
    return 1


def _combo_label(streak):
    """Return a human-readable combo label."""
    m = _combo_multiplier(streak)
    if m > 1:
        fires = '🔥' * min(streak, 10)
        return f"{fires} ({m}x!)"
    return ''


# ──────────────────────────────────────────────────────────────────
# Display helpers
# ──────────────────────────────────────────────────────────────────

def _render_sprint_hud(time_remaining, time_limit, score, streak,
                       answered, correct, last_msg=''):
    """Print the sprint heads-up display.

    Args:
        time_remaining: Seconds left.
        time_limit: Total seconds.
        score: Current score.
        streak: Current correct-answer streak.
        answered: Total questions answered.
        correct: Total correct answers.
        last_msg: Result of the last answer.
    """
    fast_print(f"{Colors.BOLD}{Colors.CYAN}"
               f"  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.RESET}")

    # Track progress bar (% of time used)
    pct_used = max(0, 1 - time_remaining / time_limit)
    track_bar = render_progress_bar(int(pct_used * 100), 100, length=30,
                                    color=Colors.GREEN)
    fast_print(f"  Track: {track_bar} {int(pct_used * 100)}%")

    # Time
    t_color = Colors.GREEN if time_remaining > 15 else (
        Colors.YELLOW if time_remaining > 5 else Colors.RED)
    fast_print(f"  Time:  {t_color}⏱  {int(time_remaining)}s remaining{Colors.RESET}")

    # Score + streak
    combo = _combo_label(streak)
    fast_print(f"  Score: {Colors.YELLOW}🏆 {score}{Colors.RESET}"
               f"  |  Streak: {Colors.RED}{combo if combo else '—'}{Colors.RESET}")

    # Accuracy
    if answered > 0:
        acc = int(correct / answered * 100)
        fast_print(f"  Answered: {answered}  |  Accuracy: {acc}%")

    if last_msg:
        fast_print(f"  {last_msg}")

    fast_print(f"{Colors.BOLD}{Colors.CYAN}"
               f"  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.RESET}")


# ──────────────────────────────────────────────────────────────────
# Main entry point
# ──────────────────────────────────────────────────────────────────

def play_math_sprint(state, difficulty='beginner', time_limit=60):
    """Play the Math Sprint minigame.

    Args:
        state: Game state object (see module-level docstring for API).
        difficulty: Base difficulty tier.
        time_limit: Seconds for the sprint (default 60).

    Returns:
        Result dict with keys: completed, score, correct, total,
        xp_earned, gold_earned, perfect.
    """
    clear_screen()
    print_minigame_header("MATH SPRINT", icon='🏃', color=Colors.GREEN)
    fast_print('')
    type_print("  🏃 MATH SPRINT — Race against the clock!", color=Colors.GREEN + Colors.BOLD)
    type_print(f"  Answer as many problems as you can in {time_limit} seconds!",
               color=Colors.WHITE)
    type_print("  Problems get HARDER as your streak grows!", color=Colors.YELLOW)
    fast_print('')
    type_print(f"  Combo multipliers:", color=Colors.CYAN)
    type_print(f"    3+ correct → 2× points", color=Colors.GREEN)
    type_print(f"    5+ correct → 3× points", color=Colors.GREEN)
    type_print(f"   10+ correct → 5× points", color=Colors.GREEN + Colors.BOLD)
    fast_print('')
    press_enter_to_continue("Press ENTER to start the sprint")

    clear_screen()
    countdown_timer(3, "GET SET")

    start_time = time.time()
    score = 0
    correct_count = 0
    total_answered = 0
    streak = 0
    best_streak = 0
    last_msg = ''

    while True:
        elapsed = time.time() - start_time
        remaining = time_limit - elapsed
        if remaining <= 0:
            break

        # ── Draw HUD ──
        clear_screen()
        print_minigame_header("MATH SPRINT", icon='🏃', color=Colors.GREEN)
        fast_print('')
        _render_sprint_hud(remaining, time_limit, score, streak,
                           total_answered, correct_count, last_msg)
        fast_print('')

        # ── Generate problem (difficulty escalates with streak) ──
        esc_diff = _escalate_difficulty(difficulty, streak)
        puzzle = get_rapid_puzzle(esc_diff)
        question = puzzle['question']
        correct_answer = str(puzzle['answer'])

        fast_print(f"  {Colors.BOLD}{Colors.YELLOW}  QUICK! {question}{Colors.RESET}")

        # ── Get answer ──
        q_start = time.time()
        answer = prompt_answer("  > ", color=Colors.YELLOW, allow_empty=True)
        q_elapsed = time.time() - q_start

        # Check time again
        total_elapsed = time.time() - start_time
        if total_elapsed > time_limit:
            # Ran out of time during this question
            fast_print(f"  {Colors.RED}⏱  TIME'S UP!{Colors.RESET}")
            time.sleep(0.5)
            break

        total_answered += 1

        if normalize_and_check_answer(answer, correct_answer):
            correct_count += 1
            streak += 1
            best_streak = max(best_streak, streak)
            multiplier = _combo_multiplier(streak)
            speed_bonus = max(0, int((10 - q_elapsed) * 5))
            round_pts = (100 + speed_bonus) * multiplier
            score += round_pts
            last_msg = (f"{Colors.GREEN}✓ CORRECT! +{round_pts} pts"
                        f" ({q_elapsed:.1f}s, {multiplier}×){Colors.RESET}")
            if hasattr(state, 'update_stats'):
                state.update_stats('arithmetic', True)
        else:
            streak = 0
            last_msg = (f"{Colors.RED}✗ WRONG! Answer: {correct_answer}"
                        f"{Colors.RESET}")
            if hasattr(state, 'update_stats'):
                state.update_stats('arithmetic', False)

    # ──────────────────────────────────────────────────────────────
    # Results
    # ──────────────────────────────────────────────────────────────
    perfect = total_answered > 0 and correct_count == total_answered
    completed = correct_count >= 5  # at least 5 correct to "complete"

    xp_earned = max(20, correct_count * 12 + (50 if perfect else 0))
    gold_earned = max(10, correct_count * 6 + (25 if perfect else 0))

    clear_screen()
    print_minigame_header("MATH SPRINT — RESULTS", icon='🏃', color=Colors.GREEN)
    fast_print('')

    if perfect and total_answered >= 5:
        type_print("  ⭐  PERFECT SPRINT!  ⭐", color=Colors.YELLOW + Colors.BOLD)
    elif correct_count >= 10:
        type_print("  🏅  INCREDIBLE SPEED!", color=Colors.GREEN + Colors.BOLD)
    elif correct_count >= 5:
        type_print("  👍  Good run!", color=Colors.CYAN + Colors.BOLD)
    else:
        type_print("  Keep practicing — you'll get faster!",
                   color=Colors.YELLOW)

    fast_print('')
    print_separator('─', 44, color=Colors.GREEN)
    fast_print(f"  {Colors.BOLD}SPRINT REPORT{Colors.RESET}", color=Colors.GREEN)
    print_separator('─', 44, color=Colors.GREEN)
    fast_print(f"  Problems answered : {Colors.CYAN}{total_answered}{Colors.RESET}")
    fast_print(f"  Correct answers   : {Colors.GREEN}{correct_count}{Colors.RESET}")
    if total_answered > 0:
        acc = int(correct_count / total_answered * 100)
        fast_print(f"  Accuracy          : {Colors.YELLOW}{acc}%{Colors.RESET}")
    fast_print(f"  Best streak       : {Colors.RED}🔥 {best_streak}{Colors.RESET}")
    fast_print(f"  Total score       : {Colors.YELLOW}🏆 {score}{Colors.RESET}")
    fast_print(f"  XP earned         : {Colors.GREEN}+{xp_earned}{Colors.RESET}")
    fast_print(f"  Gold earned       : {Colors.YELLOW}+{gold_earned}{Colors.RESET}")
    print_separator('─', 44, color=Colors.GREEN)

    if hasattr(state, 'add_xp'):
        state.add_xp(xp_earned)
    if hasattr(state, 'add_gold'):
        state.add_gold(gold_earned)

    press_enter_to_continue()

    return {
        'completed': completed,
        'score': score,
        'correct': correct_count,
        'total': total_answered,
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
        player_name = 'Speedster'
        combo_count = 0
        max_combo = 0
        def update_stats(self, cat, correct): pass
        def add_xp(self, n): pass
        def add_gold(self, n): pass
        def take_damage(self, n): pass
        def heal(self, n): pass

    result = play_math_sprint(_MockState())
    print(result)
