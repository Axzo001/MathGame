#!/usr/bin/env python3
"""
engine/progression.py — Quantum Odyssey: The Arithmetic Saga
═════════════════════════════════════════════════════════════════
Achievement tracking, skill tree, and levelling helpers.

Achievements are loaded from ``data/achievements.json`` at import time.
The skill tree defines passive bonuses the player can unlock with
skill points earned on level-up.
"""

import json
import os

from engine.display import (
    Colors, fast_print, print_separator, print_achievement_unlock,
    animate_xp_gain, print_box, clear_screen,
)

# ────────────────────────────────────────────────────────────────────
# Load achievement definitions
# ────────────────────────────────────────────────────────────────────

_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')

def _load_achievements() -> dict:
    path = os.path.join(_DATA_DIR, 'achievements.json')
    try:
        with open(path) as fh:
            return json.load(fh)
    except Exception:
        return {}

ACHIEVEMENTS: dict = _load_achievements()


# ────────────────────────────────────────────────────────────────────
# Skill Tree
# ────────────────────────────────────────────────────────────────────

SKILL_TREE = {
    'mental_math': {
        'name': '⚔️ Mental Math',
        'description': 'Increases puzzle speed bonus. Faster answers deal more damage.',
        'max_level': 10,
        'cost_per_level': [0, 100, 200, 350, 500, 700, 1000, 1500, 2000, 3000]
    },
    'logic_shield': {
        'name': '🛡️ Logic Shield',
        'description': 'Reduces damage taken from wrong answers by 5% per level.',
        'max_level': 10,
        'cost_per_level': [0, 100, 200, 350, 500, 700, 1000, 1500, 2000, 3000]
    },
    'hint_oracle': {
        'name': '🔮 Hint Oracle',
        'description': 'Grants +1 hint per level at the start of each zone.',
        'max_level': 5,
        'cost_per_level': [200, 400, 700, 1200, 2000]
    },
    'quick_calc': {
        'name': '⚡ Quick Calc',
        'description': 'Increases score and gold earned by 10% per level.',
        'max_level': 10,
        'cost_per_level': [0, 150, 300, 500, 750, 1000, 1500, 2000, 3000, 5000]
    },
}


# ────────────────────────────────────────────────────────────────────
# Achievement Checking
# ────────────────────────────────────────────────────────────────────

def check_achievements(state) -> list[str]:
    """Check all achievement conditions and unlock any that are met.

    Returns a list of newly unlocked achievement keys.
    """
    newly_unlocked = []

    checks = {
        'first_steps':   lambda s: s.problems_solved >= 1,
        'on_fire':       lambda s: s.correct_streak >= 10,
        'century':       lambda s: s.problems_solved >= 100,
        'math_ninja':    lambda s: s.max_combo >= 25,
        'gold_hoarder':  lambda s: s.gold >= 5000,
        'level_10':      lambda s: s.level >= 10,
        'level_20':      lambda s: s.level >= 20,
        'comeback_kid':  lambda s: s.hp <= 10 and s.hp > 0,
        'no_damage':     lambda s: s.damage_taken_this_zone == 0,
        'big_brain':     lambda s: s.hints_used_this_zone == 0,
    }

    for key, condition in checks.items():
        if key in ACHIEVEMENTS and key not in state.achievements_unlocked:
            try:
                if condition(state):
                    state.achievements_unlocked.append(key)
                    ach = ACHIEVEMENTS[key]
                    print_achievement_unlock(ach['name'], ach['description'])
                    xp = ach.get('xp_reward', 0)
                    if xp:
                        state.add_xp(xp)
                        animate_xp_gain(xp)
                    newly_unlocked.append(key)
            except Exception:
                pass

    return newly_unlocked


# ────────────────────────────────────────────────────────────────────
# Display Helpers
# ────────────────────────────────────────────────────────────────────

def display_achievements(state) -> None:
    """Pretty-print all achievements with unlocked status."""
    fast_print(f"\n  {Colors.BOLD}{Colors.MAGENTA}🏆  ACHIEVEMENTS{Colors.RESET}")
    print_separator('─', 55, Colors.MAGENTA)
    for key, ach in ACHIEVEMENTS.items():
        if key in state.achievements_unlocked:
            status = f"{Colors.GREEN}✅ UNLOCKED{Colors.RESET}"
        else:
            status = f"{Colors.DIM}🔒 Locked{Colors.RESET}"
        fast_print(f"  {ach['name']}  —  {ach['description']}")
        fast_print(f"    {status}   (Reward: +{ach['xp_reward']} XP)")
    print_separator('─', 55, Colors.MAGENTA)
    unlocked = len(state.achievements_unlocked)
    total = len(ACHIEVEMENTS)
    fast_print(f"  {Colors.BOLD}Progress: {unlocked}/{total}{Colors.RESET}")


def display_skill_tree(state) -> None:
    """Pretty-print the skill tree with current levels and gold upgrade costs."""
    from engine.input_handler import prompt_choice, press_enter_to_continue
    while True:
        clear_screen()
        fast_print(f"\n  {Colors.BOLD}{Colors.CYAN}🌳  SKILL TREE (Upgrade with Gold){Colors.RESET}")
        fast_print(f"  {Colors.YELLOW}Gold Available: 🪙 {state.gold:,}{Colors.RESET}")
        print_separator('─', 65, Colors.CYAN)
        
        options = []
        keys = list(SKILL_TREE.keys())
        
        for key in keys:
            skill = SKILL_TREE[key]
            current = state.skills.get(key, 0)
            max_lv = skill['max_level']
            bar = '★' * current + '☆' * (max_lv - current)
            
            if current < max_lv:
                cost = skill['cost_per_level'][current]
                cost_str = f"🪙 {cost:,} Gold"
            else:
                cost_str = "MAXED"
                
            options.append(f"{skill['name']} (Lv.{current}/{max_lv}) [{bar}] — Upgrade: {cost_str}")
            
        options.append("🔙 Back")
        
        choice = prompt_choice(options, title="Select a skill to upgrade")
        if choice == 'back' or choice == len(options) - 1:
            break
        if choice == 'save' or choice == 'quit':
            break
            
        selected_key = keys[choice]
        upgrade_skill(state, selected_key)
        press_enter_to_continue()


def upgrade_skill(state, skill_key: str) -> bool:
    """Spend gold to upgrade *skill_key* by one level.  Returns True on success."""
    if skill_key not in SKILL_TREE:
        fast_print(f"  {Colors.RED}Unknown skill.{Colors.RESET}")
        return False
    skill = SKILL_TREE[skill_key]
    current = state.skills.get(skill_key, 0)
    if current >= skill['max_level']:
        fast_print(f"  {Colors.YELLOW}{skill['name']} is already at max level!{Colors.RESET}")
        return False
    cost = skill['cost_per_level'][current]
    if state.gold < cost:
        fast_print(f"  {Colors.RED}Not enough gold (need {cost} Gold, have {state.gold} Gold).{Colors.RESET}")
        return False
    state.gold -= cost
    state.skills[skill_key] = current + 1
    fast_print(f"  {Colors.GREEN}✅ {skill['name']} upgraded to Lv.{current + 1}!{Colors.RESET}")
    return True
