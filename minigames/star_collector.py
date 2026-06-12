#!/usr/bin/env python3
"""
minigames/star_collector.py — Quantum Odyssey: The Arithmetic Saga
==================================================================

🌌 STAR COLLECTOR — Find number combinations!

Gameplay:
---------
* 5 rounds of subset-sum puzzle action.
* In each round, several numbered stars are displayed.
* Select a subset of star values that sum exactly to a target value.
* Entering a valid subset awards points.
* Finding the shortest subset (fewest numbers) awards extra bonus points.
"""

import sys
import time
import random

from engine.display import (
    Colors, type_print, fast_print, print_box, print_separator,
    print_minigame_header, clear_screen, countdown_timer,
    dramatic_pause,
)
from engine.input_handler import prompt_answer, press_enter_to_continue


def _generate_star_round(difficulty):
    """Generate target sum, solution set, and distractor star values."""
    # Target and count ranges based on difficulty
    if difficulty == 'beginner':
        target = random.randint(15, 40)
        subset_size = 2
        num_stars = 6
    elif difficulty == 'intermediate':
        target = random.randint(30, 80)
        subset_size = random.choice([2, 3])
        num_stars = 7
    elif difficulty == 'advanced':
        target = random.randint(50, 150)
        subset_size = 3
        num_stars = 8
    else: # expert / master
        target = random.randint(100, 300)
        subset_size = random.choice([3, 4])
        num_stars = 8
        
    # Generate a valid subset
    subset = []
    current_sum = 0
    for idx in range(subset_size - 1):
        rem = target - current_sum - (subset_size - 1 - idx)
        val = random.randint(1, max(2, rem // 2))
        subset.append(val)
        current_sum += val
    subset.append(target - current_sum)
    
    # Generate distractors
    stars = list(subset)
    while len(stars) < num_stars:
        val = random.randint(1, target - 2)
        if val not in stars:
            stars.append(val)
            
    # Shuffle star values
    random.shuffle(stars)
    return {
        'target': target,
        'stars': stars,
        'solution': subset
    }


def _draw_star_field(round_num, max_rounds, score, target, stars):
    """Render the stars in a beautiful layout."""
    clear_screen()
    print_minigame_header("STAR COLLECTOR", icon='🌌')
    fast_print(f"  Round {round_num}/{max_rounds}  |  Star Score: {score}")
    fast_print("")
    fast_print(f"  {Colors.BOLD}{Colors.CYAN}Find star values that sum exactly to {target}!{Colors.RESET}")
    fast_print("")

    # Draw stars scattered on grid coordinates safely
    star_strings = [f"★({x})" for x in stars]

    # Render them in nicely spaced rows of 3
    for i in range(0, len(star_strings), 3):
        row = star_strings[i:i+3]
        row_str = "      ".join(row)
        fast_print(f"       {row_str}")

    fast_print("")
    fast_print(f"  {Colors.BOLD}Target Sum: {Colors.YELLOW}{target}{Colors.RESET}")
    fast_print("")


def _find_all_subsets(numbers, target):
    """Find all subsets of numbers that sum to target."""
    result = []
    
    def dfs(index, current_path, current_sum):
        if current_sum == target:
            result.append(list(current_path))
            return
        if current_sum > target or index >= len(numbers):
            return
            
        # Exclude current element
        dfs(index + 1, current_path, current_sum)
        # Include current element
        current_path.append(numbers[index])
        dfs(index + 1, current_path, current_sum + numbers[index])
        current_path.pop()
        
    dfs(0, [], 0)
    # Sort by length to easily find shortest solutions
    result.sort(key=len)
    return result


def play_star_collector(state, difficulty='beginner', num_rounds=5) -> dict:
    """Main entry point to run Star Collector."""
    score = 0
    correct_rounds = 0
    total = num_rounds
    
    type_print("  Welcome, Star Cartographer! The constellations are out.", Colors.CYAN)
    type_print("  Each star contains a numeric charge. Select a group of stars", Colors.CYAN)
    type_print("  that combine (sum) to match the target value exactly.", Colors.CYAN)
    type_print("  Tip: Shortest answers (fewest stars) yield substantial bonus scores!", Colors.CYAN)
    press_enter_to_continue()
    
    last_msg = ""
    for r in range(1, total + 1):
        round_data = _generate_star_round(difficulty)
        target = round_data['target']
        stars = round_data['stars']
        
        _draw_star_field(r, total, score, target, stars)
            
        ans_input = prompt_answer("  Enter star values (space-separated): ", color=Colors.YELLOW)
        
        # Parse inputs
        try:
            player_set = [int(x) for x in ans_input.split()]
        except ValueError:
            player_set = []
            
        # Verify subset exists in stars
        temp_stars = list(stars)
        valid_subset = True
        for val in player_set:
            if val in temp_stars:
                temp_stars.remove(val)
            else:
                valid_subset = False
                break
                
        # Calculate all correct subsets for comparison
        all_subsets = _find_all_subsets(stars, target)
        shortest_len = min([len(s) for s in all_subsets]) if all_subsets else 999
        
        if valid_subset and sum(player_set) == target:
            correct_rounds += 1
            pts = 100
            
            # Shortest answer check
            is_shortest = len(player_set) <= shortest_len
            if is_shortest:
                pts += 50
                feedback = f"  {Colors.GREEN}✨ Correct! Sum is {target}. Shortest subset bonus! (+150 pts){Colors.RESET}"
            else:
                feedback = f"  {Colors.GREEN}✨ Correct! Sum is {target}. (+100 pts){Colors.RESET}"
                
            score += pts
            state.update_stats('logic', True)
        else:
            correct_sample = all_subsets[0] if all_subsets else round_data['solution']
            feedback = f"  {Colors.RED}❌ Incorrect! Sum was {sum(player_set) if valid_subset else 'invalid'}. A correct combination: {' + '.join(map(str, correct_sample))} = {target}{Colors.RESET}"
            state.update_stats('logic', False)
            
        fast_print("")
        fast_print(feedback)
        dramatic_pause(1.2)

        
    clear_screen()
    print_minigame_header("STAR COLLECTOR", icon='🌌')
    fast_print("")
    fast_print(f"  {Colors.BOLD}🌌 Final Score: {score} points!{Colors.RESET}")
    fast_print("")
    
    perfect = correct_rounds == total
    completed = correct_rounds >= 3
    
    if completed:
        fast_print(f"  {Colors.GREEN}Successfully completed! The stars align.{Colors.RESET}")
    else:
        fast_print(f"  {Colors.RED}The stars fade out. Better luck next time!{Colors.RESET}")
        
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
