#!/usr/bin/env python3
"""
minigames/treasure_chest.py — Quantum Odyssey: The Arithmetic Saga
==================================================================

🎰 TREASURE CHEST GAMBLE — Solve to find treasure!

Gameplay:
---------
* 5 rounds of chest selection.
* Solve a math problem where the answer indicates the correct chest (A=1, B=2, C=3).
* Correct answers award gold and potential consumables.
* Wrong answers trigger a booby trap (dealing small damage).
"""

import sys
import time
import random

from engine.display import (
    Colors, type_print, fast_print, print_box, print_separator,
    print_minigame_header, clear_screen, countdown_timer,
    animate_gold_gain, dramatic_pause,
)
from engine.input_handler import prompt_answer, press_enter_to_continue
from engine.sound import play_sound
from puzzles.puzzle_factory import get_rapid_puzzle


def _draw_chests(round_num, max_rounds, current_loot, problem_text, chest_states=None):
    """Draw 3 chests with details."""
    clear_screen()
    print_minigame_header("TREASURE CHEST GAMBLE", icon='🎰')
    fast_print(f"  Round {round_num}/{max_rounds}  |  Accrued Gold: 🪙 {current_loot}")
    fast_print("")
    
    # Render 3 chests
    # If chest_states is provided, show open/closed/exploded chests
    if not chest_states:
        chest_states = ['closed', 'closed', 'closed']
        
    def get_chest_lines(state, label):
        if state == 'closed':
            return [
                " ┌─────┐ ",
                f" │  ?  │ ",
                f" │  {label}  │ ",
                " └─────┘ "
            ]
        elif state == 'opened':
            return [
                f" {Colors.GREEN}┌─────┐{Colors.RESET} ",
                f" {Colors.GREEN}│ 💎🪙 │{Colors.RESET} ",
                f" {Colors.GREEN}│  {label}  │{Colors.RESET} ",
                f" {Colors.GREEN}└─────┘{Colors.RESET} "
            ]
        else: # exploded / trapped
            return [
                f" {Colors.RED}┌─────┐{Colors.RESET} ",
                f" {Colors.RED}│ 💥💥 │{Colors.RESET} ",
                f" {Colors.RED}│  {label}  │{Colors.RESET} ",
                f" {Colors.RED}└─────┘{Colors.RESET} "
            ]
            
    c1 = get_chest_lines(chest_states[0], 'A')
    c2 = get_chest_lines(chest_states[1], 'B')
    c3 = get_chest_lines(chest_states[2], 'C')
    
    for idx in range(4):
        fast_print(f"    {c1[idx]}  {c2[idx]}  {c3[idx]}")
        
    fast_print("")
    fast_print(f"  {Colors.BOLD}Solve the calculation to find the chest (A=1, B=2, C=3):{Colors.RESET}")
    fast_print(f"  {Colors.YELLOW}{problem_text}{Colors.RESET}")
    fast_print("")


def play_treasure_chest(state, difficulty='beginner', num_rounds=5) -> dict:
    """Main function to run Treasure Chest Gamble."""
    loot_gold = 0
    correct = 0
    total = num_rounds
    
    type_print("  Welcome, Fortune Hunter! Three chests stand before you.", Colors.CYAN)
    type_print("  Solve the arithmetic puzzle. The answer matches one of the chests:", Colors.CYAN)
    type_print("  Chest A = 1  |  Chest B = 2  |  Chest C = 3", Colors.CYAN)
    type_print("  Warning: Wrong guesses trigger arrow traps or explosives!", Colors.CYAN)
    press_enter_to_continue()
    
    last_msg = ""
    for r in range(1, total + 1):
        # Generate a puzzle where the answer is 1, 2, or 3
        # We can construct it ourselves: select answer (1, 2, or 3) and make a simple problem
        correct_num = random.choice([1, 2, 3])
        chest_label = {1: 'A', 2: 'B', 3: 'C'}[correct_num]
        
        # Build simple rapid problems that result in 1, 2, or 3
        if correct_num == 1:
            a = random.randint(2, 20)
            problem_text = random.choice([
                f"{a} - {a-1} = ?",
                f"{a} ÷ {a} = ?",
                f"Square root of 1 = ?",
                f"3 - 2 = ?"
            ])
        elif correct_num == 2:
            a = random.randint(2, 10)
            problem_text = random.choice([
                f"{a} + {a} - {2*a-2} = ?",
                f"{2*a} ÷ {a} = ?",
                f"Half of 4 = ?",
                f"10 ÷ 5 = ?"
            ])
        else: # 3
            a = random.randint(1, 10)
            problem_text = random.choice([
                f"{a} × 3 ÷ {a} = ?",
                f"15 ÷ 5 = ?",
                f"9 - 6 = ?",
                f"1 + 2 = ?"
            ])
            
        chest_states = ['closed', 'closed', 'closed']
        _draw_chests(r, total, loot_gold, problem_text, chest_states)
            
        ans_input = prompt_answer("  Select Chest (A, B, C or 1, 2, 3): ", color=Colors.YELLOW).strip().upper()
        
        # Map input to 1, 2, or 3
        player_pick = None
        if ans_input in ('A', '1'):
            player_pick = 1
        elif ans_input in ('B', '2'):
            player_pick = 2
        elif ans_input in ('C', '3'):
            player_pick = 3
            
        # Draw open chest
        if player_pick:
            if player_pick == correct_num:
                chest_states[player_pick-1] = 'opened'
            else:
                chest_states[player_pick-1] = 'trapped'
                
        if player_pick == correct_num:
            play_sound('correct')
            correct += 1
            # Escalating rewards
            gold_found = r * 50
            loot_gold += gold_found
            
            # 25% item drop chance
            item_dropped = None
            if random.random() < 0.25:
                item_dropped = random.choice(['🧬 Hint Potion', '🛡️ Shield Crystal', '❤️ Health Potion'])
                state.add_item(item_dropped)
                
            _draw_chests(r, total, loot_gold, problem_text, chest_states)
            animate_gold_gain(gold_found)
            feedback = f"  {Colors.GREEN}✅ Correct! You open Chest {chest_label} and find 🪙 {gold_found} gold!{Colors.RESET}"
            if item_dropped:
                feedback += f"\n  {Colors.YELLOW}🎁 Found item: {item_dropped}!{Colors.RESET}"
            fast_print(feedback)
            state.update_stats('arithmetic', True)
        else:
            play_sound('wrong')
            # Trap damage scales with difficulty
            trap_dmg = {'beginner': 5, 'intermediate': 10, 'advanced': 15, 'expert': 20, 'master': 25}.get(difficulty, 10)
            state.take_damage(trap_dmg)
            _draw_chests(r, total, loot_gold, problem_text, chest_states)

            
            # Show trap lines
            feedback = f"  {Colors.RED}❌ Wrong! Chest {chest_label} was correct. Chest {ans_input if ans_input else '?'} triggered a gas trap!{Colors.RESET}"
            feedback += f"\n  {Colors.RED}You take {trap_dmg} damage! (Your HP: {state.hp}/{state.max_hp}){Colors.RESET}"
            fast_print(feedback)
            state.update_stats('arithmetic', False)
            
        dramatic_pause(1.2)

        
    clear_screen()
    print_minigame_header("TREASURE CHEST GAMBLE", icon='🎰')
    fast_print("")
    fast_print(f"  {Colors.BOLD}🎰 Final Loot: 🪙 {loot_gold} gold!{Colors.RESET}")
    fast_print("")
    
    perfect = correct == total
    completed = correct >= 3
    
    if completed:
        fast_print(f"  {Colors.GREEN}Great job! You leave the ruins with a heavy pouch.{Colors.RESET}")
    else:
        fast_print(f"  {Colors.RED}You triggered too many traps and left empty handed.{Colors.RESET}")
        # Wipe half accrued gold if failed
        loot_gold = loot_gold // 2
        
    # Apply quick_calc bonus
    quick_calc_bonus = 1.0 + 0.10 * state.skills.get('quick_calc', 0)
    loot_gold = int(loot_gold * quick_calc_bonus)
    
    xp_earned = correct * 20 + (100 if perfect else 0)
    
    state.add_gold(loot_gold)
    state.add_xp(xp_earned)
    
    press_enter_to_continue()
    
    return {
        'completed': completed,
        'score': correct,
        'correct': correct,
        'total': total,
        'xp': xp_earned,
        'gold': loot_gold,
        'xp_earned': xp_earned,
        'gold_earned': loot_gold,
        'perfect': perfect
    }
