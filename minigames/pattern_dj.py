#!/usr/bin/env python3
"""
minigames/pattern_dj.py — Quantum Odyssey: The Arithmetic Saga
==============================================================

🎵 PATTERN DJ — Complete patterns to keep the beat!

Gameplay:
---------
* 8 rounds of sequence completion.
* Dynamic DJ turntable ASCII display.
* Beat streak system: multipliers scale with consecutive correct answers.
* Integrates directly with the sequences puzzle engine.
"""

import sys
import time
import random

from engine.display import (
    Colors, type_print, fast_print, print_box, print_separator,
    print_minigame_header, clear_screen, countdown_timer,
    dramatic_pause,
)
from engine.input_handler import prompt_answer, press_enter_to_continue, normalize_and_check_answer
from puzzles.sequences import generate_mixed_sequence


def _draw_dj_console(round_num, max_rounds, score, beat_streak, display_seq):
    """Draw the DJ turntables and beat display."""
    clear_screen()
    print_minigame_header("PATTERN DJ", icon='🎵')
    fast_print(f"  Track {round_num}/{max_rounds}  |  Score: {score}")
    fast_print("")
    
    # Render vinyl turntables
    turntable_art = [
        r"     ┌───────────┐   ┌───────────┐",
        r"     │  ╭─────╮  │   │  ╭─────╮  │",
        r"     │  │  ●  │  │   │  │  ●  │  │",
        r"     │  ╰─────╯  │   │  ╰─────╯  │",
        r"     └───────────┘   └───────────┘",
    ]
    for line in turntable_art:
        fast_print(f" {Colors.MAGENTA}{line}{Colors.RESET}")
        
    fast_print("")
    fast_print(f"  {Colors.BOLD}{Colors.CYAN}Complete the pattern to keep the music going!{Colors.RESET}")
    
    # Format sequence string (replace commas with quarter notes)
    # E.g. "2, 4, 6, ?, 10" -> "2 ♩ 4 ♩ 6 ♩ ? ♩ 10"
    seq_clean = display_seq.replace(", ", " ♩ ")
    fast_print(f"\n    {Colors.GREEN}🔊 ♩ {seq_clean} ♩{Colors.RESET}")
    fast_print("")
    
    # Beat streak multiplier
    mult = 1
    if beat_streak >= 7:
        mult = 4
    elif beat_streak >= 5:
        mult = 3
    elif beat_streak >= 3:
        mult = 2
        
    if beat_streak > 0:
        streak_fire = "🔥" * min(5, beat_streak)
        fast_print(f"  Beat streak: {streak_fire} ({mult}x Multiplier!)")
    else:
        fast_print(f"  Beat streak: {Colors.DIM}None (Find the rhythm!){Colors.RESET}")
        
    fast_print("")


def play_pattern_dj(state, difficulty='beginner', num_rounds=8) -> dict:
    """Main function to run Pattern DJ."""
    score = 0
    correct_count = 0
    total = num_rounds
    beat_streak = 0
    
    type_print("  Welcome to the Mixing Desk, DJ! Time to drop some math beats.", Colors.CYAN)
    type_print("  Complete each number sequence. Keep a clean streak to", Colors.CYAN)
    type_print("  multiply your score. 3+ streak = 2x, 5+ = 3x, 7+ = 4x points!", Colors.CYAN)
    press_enter_to_continue()
    
    last_msg = ""
    for r in range(1, total + 1):
        # Generate sequence puzzle
        puzzle = generate_mixed_sequence(difficulty)
        question = puzzle['question']
        correct_ans = str(puzzle['answer'])
        
        # Extract sequence from question "Find the missing number in the sequence: 2, 4, 6, ?, 10"
        seq_part = question.split(": ")[-1]
        
        _draw_dj_console(r, total, score, beat_streak, seq_part)
        fast_print("")
            
        ans_input = prompt_answer("  What comes next? ", color=Colors.YELLOW)
        
        # Calculate points multiplier
        mult = 1
        if beat_streak >= 6: # this answer makes it 7
            mult = 4
        elif beat_streak >= 4: # this answer makes it 5
            mult = 3
        elif beat_streak >= 2: # this answer makes it 3
            mult = 2
            
        if normalize_and_check_answer(ans_input, correct_ans):
            correct_count += 1
            beat_streak += 1
            pts = 50 * mult
            score += pts
            feedback = f"  {Colors.GREEN}✅ 🎶 Perfect beat! +{pts} points!{Colors.RESET}"
            state.update_stats('sequences', True)
        else:
            beat_streak = 0
            feedback = f"  {Colors.RED}❌ Off-beat! The answer was {correct_ans}. DJ scratched!{Colors.RESET}"
            state.update_stats('sequences', False)
            
        fast_print("")
        fast_print(feedback)
        dramatic_pause(1.2)

        
    clear_screen()
    print_minigame_header("PATTERN DJ", icon='🎵')
    fast_print("")
    fast_print(f"  {Colors.BOLD}🎵 Final DJ Score: {score} points!{Colors.RESET}")
    fast_print("")
    
    perfect = correct_count == total
    completed = correct_count >= 5
    
    if completed:
        fast_print(f"  {Colors.GREEN}The crowd goes wild! You mixed a perfect set!{Colors.RESET}")
    else:
        fast_print(f"  {Colors.RED}The music sputtered. Practice the sequence patterns!{Colors.RESET}")
        
    xp_earned = int(score * 0.5) + (100 if completed else 0)
    gold_earned = int(score * 0.4) + (50 if completed else 0)
    
    quick_calc_bonus = 1.0 + 0.10 * state.skills.get('quick_calc', 0)
    gold_earned = int(gold_earned * quick_calc_bonus)
    xp_earned = int(xp_earned * quick_calc_bonus)
    
    state.add_xp(xp_earned)
    state.add_gold(gold_earned)
    
    press_enter_to_continue()
    
    return {
        'completed': completed,
        'score': score,
        'correct': correct_count,
        'total': total,
        'xp': xp_earned,
        'gold': gold_earned,
        'xp_earned': xp_earned,
        'gold_earned': gold_earned,
        'perfect': perfect
    }
