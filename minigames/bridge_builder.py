#!/usr/bin/env python3
"""
minigames/bridge_builder.py — Quantum Odyssey: The Arithmetic Saga
==================================================================

🏗️ BRIDGE BUILDER — Build a bridge across a chasm!

Gameplay:
---------
* Planks needed: 10.
* Each correct answer places 1 plank.
* Each wrong answer breaks 1 plank (reduces count by 1).
* Needs at least 7 planks at the end to cross safely.
* Dynamic bridge ASCII art rendering.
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
from puzzles.puzzle_factory import get_rapid_puzzle


def _draw_bridge(planks, total_planks):
    """Draw the bridge building screen with ASCII art."""
    clear_screen()
    print_minigame_header("BRIDGE BUILDER", icon='🏗️')
    fast_print("")
    
    # Render the bridge graphic
    bridge_visual = ""
    for idx in range(total_planks):
        if idx < planks:
            bridge_visual += "▓▓"
        else:
            bridge_visual += "░░"
            
    fast_print(f"  {Colors.BOLD}YOU{Colors.RESET} ═══╗              ╔═══ {Colors.GREEN}EXIT{Colors.RESET}")
    fast_print(f"         ║  {Colors.YELLOW}{bridge_visual}{Colors.RESET}  ║")
    fast_print(f"         ║   {Colors.RED}C H A S M{Colors.RESET}  ║")
    fast_print(f"         ║  {Colors.YELLOW}{bridge_visual}{Colors.RESET}  ║")
    fast_print(f"         ╚══════════════╝")
    fast_print("")
    
    planks_bar = render_progress_bar(planks, total_planks, length=10)
    fast_print(f"  Planks: {planks_bar} {planks}/{total_planks}")
    fast_print(f"  Status: {Colors.CYAN}Need 7+ planks to cross safely!{Colors.RESET}")
    fast_print("")


def play_bridge_builder(state, difficulty='beginner', planks_needed=10) -> dict:
    """Main function to run the Bridge Builder minigame."""
    planks = 0
    correct = 0
    total = 10
    
    type_print("  Welcome to Bridge Builder! You must construct a bridge of 10 planks.", Colors.CYAN)
    type_print("  Each correct answer adds a plank. Each wrong answer breaks a plank.", Colors.CYAN)
    type_print("  You need at least 7 planks to cross the chasm safely. Good luck!", Colors.CYAN)
    press_enter_to_continue()
    
    last_msg = ""
    for r in range(1, total + 1):
        _draw_bridge(planks, planks_needed)
        fast_print(f"  {Colors.BOLD}Plank {r}/{total}{Colors.RESET}")
        
        # Generate problem
        puzzle = get_rapid_puzzle(difficulty)
        question = puzzle['question']
        correct_ans = str(puzzle['answer'])
        
        fast_print(f"  {Colors.YELLOW}Solve: {question}{Colors.RESET}")
        
        # Timed response check (15s for beginner, down to 5s for master)
        time_limit = max(4, 15 - 2 * ['beginner', 'intermediate', 'advanced', 'expert', 'master'].index(difficulty))
        fast_print(f"  {Colors.DIM}(Time limit: {time_limit}s){Colors.RESET}")
        
        start_time = time.time()
        ans = prompt_answer("  > Answer: ", color=Colors.YELLOW)
        elapsed = time.time() - start_time
        
        if elapsed > time_limit:
            planks = max(0, planks - 1)
            _draw_bridge(planks, planks_needed)
            feedback = f"  {Colors.RED}❌ Timeout! The correct answer was {correct_ans}. Plank snaps!{Colors.RESET}"
            state.update_stats(puzzle.get('category', 'arithmetic'), False)
        elif normalize_and_check_answer(ans, correct_ans):
            planks = min(planks_needed, planks + 1)
            correct += 1
            _draw_bridge(planks, planks_needed)
            feedback = f"  {Colors.GREEN}✅ Correct! Plank placed successfully.{Colors.RESET}"
            state.update_stats(puzzle.get('category', 'arithmetic'), True)
        else:
            planks = max(0, planks - 1)
            _draw_bridge(planks, planks_needed)
            feedback = f"  {Colors.RED}❌ Incorrect! The answer was {correct_ans}. Plank breaks!{Colors.RESET}"
            state.update_stats(puzzle.get('category', 'arithmetic'), False)
            
        fast_print("")
        fast_print(feedback)
        dramatic_pause(1.2)

            
    # Draw final bridge state
    _draw_bridge(planks, planks_needed)
    if last_msg:
        fast_print(last_msg)
        fast_print("")
        
    dramatic_pause(1.0)
    
    # Determine result
    completed = planks >= 7
    perfect = planks == planks_needed
    
    if completed:
        fast_print(f"  {Colors.GREEN}{Colors.BOLD}🎉 Success! You carefully walk across the bridge... and reach the other side!{Colors.RESET}")
        if perfect:
            fast_print(f"  {Colors.YELLOW}🏆 Perfect construction! You receive a bonus.{Colors.RESET}")
    else:
        fast_print(f"  {Colors.RED}{Colors.BOLD}💥 Oh no! The bridge is too unstable. As you step on it, it collapses!{Colors.RESET}")
        fast_print(f"  {Colors.RED}You fall into the chasm and take 20 damage!{Colors.RESET}")
        state.take_damage(20)
        
    xp_earned = correct * 15 + (100 if completed else 0) + (100 if perfect else 0)
    gold_earned = correct * 10 + (50 if completed else 0) + (50 if perfect else 0)
    
    # Apply quick_calc skill bonus if any
    quick_calc_bonus = 1.0 + 0.10 * state.skills.get('quick_calc', 0)
    gold_earned = int(gold_earned * quick_calc_bonus)
    xp_earned = int(xp_earned * quick_calc_bonus)
    
    # Award gold and XP
    state.add_xp(xp_earned)
    state.add_gold(gold_earned)
    
    press_enter_to_continue()
    
    return {
        'completed': completed,
        'score': correct,
        'correct': correct,
        'total': total,
        'xp': xp_earned,
        'gold': gold_earned,
        'xp_earned': xp_earned,
        'gold_earned': gold_earned,
        'perfect': perfect
    }
