#!/usr/bin/env python3
"""
minigames/number_ninja.py — Quantum Odyssey: The Arithmetic Saga
================================================================

⚡ NUMBER NINJA — Slice the correct answers!

Gameplay:
---------
* 5 rounds of number-slicing action.
* In each round, several numbers are shown.
* The player is given a target criteria (primes, multiples, squares, etc.).
* Enter the correct numbers matching the criteria (separated by spaces).
"""

import sys
import time
import random
import math

from engine.display import (
    Colors, type_print, fast_print, print_box, print_separator,
    print_minigame_header, clear_screen, countdown_timer,
    dramatic_pause,
)
from engine.input_handler import prompt_answer, press_enter_to_continue
from puzzles.number_theory import is_prime


def _generate_ninja_round(difficulty):
    """Generate options and correct answers based on a random math criteria."""
    categories = ['multiples', 'primes', 'squares', 'even_greater', 'divisible_both']
    category = random.choice(categories)
    
    options = []
    correct_answers = []
    description = ""
    
    # Ranges based on difficulty
    limit = 100 if difficulty in ('expert', 'master') else 50
    
    if category == 'multiples':
        n = random.choice([3, 4, 6, 7, 8, 9])
        description = f"Which are multiples of {n}?"
        # Generate 6 numbers, 2-3 correct
        while len(options) < 6:
            val = random.randint(n, limit)
            if val not in options:
                options.append(val)
        for opt in options:
            if opt % n == 0:
                correct_answers.append(opt)
        # If no correct answers generated, force one
        if not correct_answers:
            correct_val = n * random.randint(1, limit // n)
            options[0] = correct_val
            correct_answers.append(correct_val)
            
    elif category == 'primes':
        description = "Which are prime numbers?"
        # Generate 6 numbers
        while len(options) < 6:
            val = random.randint(2, limit)
            if val not in options:
                options.append(val)
        for opt in options:
            if is_prime(opt):
                correct_answers.append(opt)
        if not correct_answers:
            primes_pool = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
            val = random.choice([p for p in primes_pool if p <= limit])
            options[0] = val
            correct_answers.append(val)
            
    elif category == 'squares':
        description = "Which are perfect squares?"
        while len(options) < 6:
            val = random.randint(1, limit)
            if val not in options:
                options.append(val)
        for opt in options:
            sr = int(math.isqrt(opt))
            if sr * sr == opt:
                correct_answers.append(opt)
        if not correct_answers:
            val = random.choice([1, 4, 9, 16, 25, 36, 49, 64, 81, 100])
            options[0] = val
            correct_answers.append(val)
            
    elif category == 'even_greater':
        n = random.choice([10, 15, 20, 25, 30])
        description = f"Which are even numbers greater than {n}?"
        while len(options) < 6:
            val = random.randint(2, limit)
            if val not in options:
                options.append(val)
        for opt in options:
            if opt > n and opt % 2 == 0:
                correct_answers.append(opt)
        if not correct_answers:
            val = 2 * random.randint(n // 2 + 1, limit // 2)
            options[0] = val
            correct_answers.append(val)
            
    elif category == 'divisible_both':
        a, b = random.choice([(2, 3), (2, 5), (3, 4), (3, 5)])
        description = f"Which numbers are divisible by both {a} and {b}?"
        while len(options) < 6:
            val = random.randint(2, limit)
            if val not in options:
                options.append(val)
        for opt in options:
            if opt % a == 0 and opt % b == 0:
                correct_answers.append(opt)
        if not correct_answers:
            val = a * b * random.randint(1, limit // (a * b))
            options[0] = val
            correct_answers.append(val)
            
    # Shuffle options
    random.shuffle(options)
    
    return {
        'description': description,
        'options': options,
        'correct': sorted(correct_answers),
        'category': category
    }


def _draw_ninja_screen(round_num, max_rounds, score, category_desc, options):
    """Draw the Ninja slicing board."""
    clear_screen()
    print_minigame_header("NUMBER NINJA", icon='⚡')
    fast_print(f"  Round {round_num}/{max_rounds}  |  Ninja Score: {score}")
    fast_print("")
    fast_print(f"  {Colors.BOLD}{Colors.CYAN}SLICE THE CORRECT ANSWERS!{Colors.RESET}")
    fast_print(f"  {Colors.YELLOW}{category_desc}{Colors.RESET}")
    fast_print("")
    
    # Render options inside boxes
    row = "  "
    for opt in options:
        row += f" ┌────┐ "
    fast_print(row)
    
    row = "  "
    for opt in options:
        # Centering the number
        num_str = f"{opt:^4}"
        row += f" │{num_str}│ "
    fast_print(row)
    
    row = "  "
    for opt in options:
        row += f" └────┘ "
    fast_print(row)
    fast_print("")


def play_number_ninja(state, difficulty='beginner', num_rounds=5) -> dict:
    """Main function to run Number Ninja."""
    score = 0
    total = num_rounds
    
    type_print("  Welcome, Number Ninja! You must slice the correct numbers.", Colors.CYAN)
    type_print("  For each round, type the correct values separated by spaces.", Colors.CYAN)
    type_print("  Slicing ALL correct answers earns max points. Speed grants bonuses!", Colors.CYAN)
    press_enter_to_continue()
    
    correct_rounds = 0
    last_msg = ""
    for r in range(1, total + 1):
        round_data = _generate_ninja_round(difficulty)
        options = round_data['options']
        correct_list = round_data['correct']
        
        _draw_ninja_screen(r, total, score, round_data['description'], options)
            
        start_time = time.time()
        ans_input = prompt_answer("  Slice (space-separated): ", color=Colors.YELLOW)
        elapsed = time.time() - start_time
        
        # Parse user answer
        try:
            player_list = sorted([int(x) for x in ans_input.split()])
        except ValueError:
            player_list = []
            
        if player_list == correct_list:
            correct_rounds += 1
            # Speed bonus
            speed_bonus = 0
            if elapsed < 4.0:
                speed_bonus = 50
                feedback = f"  {Colors.GREEN}⚔️ *SHING!* Ultra Fast Slice! Correct! +100 +50 speed bonus!{Colors.RESET}"
            elif elapsed < 7.0:
                speed_bonus = 20
                feedback = f"  {Colors.GREEN}⚔️ *SHING!* Fast Slice! Correct! +100 +20 speed bonus!{Colors.RESET}"
            else:
                feedback = f"  {Colors.GREEN}⚔️ *SHING!* Correct slice! +100 points.{Colors.RESET}"
            score += 100 + speed_bonus
            state.update_stats('logic', True)
        elif set(player_list).issubset(set(correct_list)) and len(player_list) > 0:
            points = 50
            score += points
            feedback = f"  {Colors.YELLOW}⚔️ *SLASH* Partial cut. Some correct, but missed some. Answers: {', '.join(map(str, correct_list))} (+50 pts){Colors.RESET}"
            state.update_stats('logic', True)
        else:
            feedback = f"  {Colors.RED}❌ *WHIFF* Missed! Correct answers: {', '.join(map(str, correct_list))}{Colors.RESET}"
            state.update_stats('logic', False)

        fast_print("")
        fast_print(feedback)
        dramatic_pause(1.2)

            
    # Final display
    clear_screen()
    print_minigame_header("NUMBER NINJA", icon='⚡')
    fast_print("")
    fast_print(f"  {Colors.BOLD}🥷 Final Ninja Score: {score} points!{Colors.RESET}")
    fast_print("")
    
    perfect = correct_rounds == total
    completed = correct_rounds >= 3
    
    if completed:
        fast_print(f"  {Colors.GREEN}Great job! You have passed the Ninja Trial.{Colors.RESET}")
    else:
        fast_print(f"  {Colors.RED}Your reflexes weren't sharp enough. Practice more!{Colors.RESET}")
        
    xp_earned = int(score * 0.4) + (50 if completed else 0)
    gold_earned = int(score * 0.3) + (30 if completed else 0)
    
    quick_calc_bonus = 1.0 + 0.10 * state.skills.get('quick_calc', 0)
    gold_earned = int(gold_earned * quick_calc_bonus)
    xp_earned = int(xp_earned * quick_calc_bonus)
    
    state.add_xp(xp_earned)
    state.add_gold(gold_earned)
    
    press_enter_to_continue()
    
    return {
        'completed': completed,
        'score': score,
        'correct': correct_rounds,
        'total': total,
        'xp': xp_earned,
        'gold': gold_earned,
        'xp_earned': xp_earned,
        'gold_earned': gold_earned,
        'perfect': perfect
    }
