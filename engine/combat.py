#!/usr/bin/env python3
"""
engine/combat.py — Quantum Odyssey: The Arithmetic Saga
═══════════════════════════════════════════════════════════
Turn-based math-combat system.

Enemies have HP and attack power.  Each turn the player must solve a
math problem.  A correct answer deals damage to the enemy; a wrong
answer (or timeout) lets the enemy attack.

Boss battles support multiple phases, each with its own difficulty
tier and enemy stat scaling.
"""

import random
import time
from engine.display import (
    Colors, fast_print, type_print, print_battle_header,
    animate_damage, animate_xp_gain, animate_gold_gain,
    print_separator, dramatic_pause, clear_screen, print_status_bar,
)
from engine.input_handler import prompt_answer, press_enter_to_continue, normalize_and_check_answer


# ────────────────────────────────────────────────────────────────────
# Enemy Templates
# ────────────────────────────────────────────────────────────────────

ENEMIES = {
    'glitch_goblin': {
        'name': '👹 Glitch Goblin',
        'hp': 40, 'attack': 8,
        'xp_reward': 30, 'gold_reward': 25,
        'difficulty': 'easy',
    },
    'error_sprite': {
        'name': '🧚 Error Sprite',
        'hp': 50, 'attack': 10,
        'xp_reward': 40, 'gold_reward': 30,
        'difficulty': 'easy',
    },
    'null_knight': {
        'name': '🛡️ Null Knight',
        'hp': 80, 'attack': 15,
        'xp_reward': 70, 'gold_reward': 60,
        'difficulty': 'medium',
    },
    'lord_miscalculus': {
        'name': '👿 Lord Miscalculus',
        'hp': 150, 'attack': 20,
        'xp_reward': 200, 'gold_reward': 300,
        'difficulty': 'hard',
    },
}


def _generate_problem(difficulty: str = 'easy'):
    """Return (question_str, correct_answer_int) for *difficulty*."""
    if difficulty == 'easy':
        a = random.randint(2, 20)
        b = random.randint(2, 20)
        op = random.choice(['+', '-'])
        if op == '+':
            return f"{a} + {b}", a + b
        else:
            if a < b:
                a, b = b, a
            return f"{a} - {b}", a - b

    elif difficulty == 'medium':
        kind = random.choice(['mul', 'div', 'mixed'])
        if kind == 'mul':
            a = random.randint(2, 12)
            b = random.randint(2, 12)
            return f"{a} × {b}", a * b
        elif kind == 'div':
            b = random.randint(2, 12)
            ans = random.randint(2, 12)
            a = b * ans
            return f"{a} ÷ {b}", ans
        else:
            a = random.randint(5, 30)
            b = random.randint(2, 15)
            c = random.randint(1, 10)
            return f"{a} + {b} × {c}", a + b * c

    else:  # hard
        kind = random.choice(['order_of_ops', 'multi_step'])
        if kind == 'order_of_ops':
            a = random.randint(2, 10)
            b = random.randint(2, 10)
            c = random.randint(1, 10)
            d = random.randint(1, 5)
            expr = f"{a} × {b} + {c} - {d}"
            ans = a * b + c - d
            return expr, ans
        else:
            a = random.randint(2, 8)
            b = random.randint(2, 8)
            c = random.randint(2, 5)
            expr = f"({a} + {b}) × {c}"
            ans = (a + b) * c
            return expr, ans


# ────────────────────────────────────────────────────────────────────
# Normal Battle
# ────────────────────────────────────────────────────────────────────

def run_battle(state, enemy_key: str) -> dict:
    """Run a turn-based battle and return a result dict.

    Result keys:
        won (bool), xp (int), gold (int), damage_taken (int)
    """
    template = ENEMIES.get(enemy_key, ENEMIES['glitch_goblin'])
    enemy_name = template['name']
    enemy_hp = template['hp']
    enemy_max_hp = template['hp']
    enemy_atk = template['attack']
    difficulty = template['difficulty']
    damage_taken = 0
    player_damage = 15 + state.level * 3  # scales with level

    fast_print(f"\n  {Colors.RED}{Colors.BOLD}⚔️  A wild {enemy_name} appears!  ⚔️{Colors.RESET}")
    dramatic_pause(0.8)

    while enemy_hp > 0 and state.is_alive():
        print_battle_header(enemy_name, enemy_hp, enemy_max_hp, state.hp, state.max_hp)
        print_separator('─', 45, Colors.DIM)

        question, answer = _generate_problem(difficulty)
        fast_print(f"\n  {Colors.BOLD}Solve: {Colors.YELLOW}{question}{Colors.RESET}")

        attempts = 2
        solved = False
        while attempts > 0:
            raw = prompt_answer("Your answer", attempts)
            if normalize_and_check_answer(raw, str(answer)):
                solved = True
                break
            attempts -= 1
            if attempts > 0:
                fast_print(f"  {Colors.RED}Wrong! Try again.{Colors.RESET}")

        if solved:
            state.record_answer(True)
            dmg = player_damage + random.randint(0, 5)
            enemy_hp -= dmg
            animate_damage(dmg)
            if state.combo > 1:
                fast_print(f"  {Colors.MAGENTA}🔥 Combo ×{state.combo}!{Colors.RESET}")
        else:
            state.record_answer(False)
            fast_print(f"  {Colors.DIM}The answer was {answer}.{Colors.RESET}")
            hit = enemy_atk + random.randint(0, 3)
            state.take_damage(hit)
            damage_taken += hit
            animate_damage(hit)

    won = enemy_hp <= 0
    result = {
        'won': won,
        'xp': template['xp_reward'] if won else 0,
        'gold': template['gold_reward'] if won else 0,
        'damage_taken': damage_taken,
    }
    if won:
        fast_print(f"\n  {Colors.GREEN}{Colors.BOLD}🎉 {enemy_name} defeated!{Colors.RESET}")
    else:
        fast_print(f"\n  {Colors.RED}You have been defeated by {enemy_name}...{Colors.RESET}")
    return result


# ────────────────────────────────────────────────────────────────────
# Boss Battle (multi-phase)
# ────────────────────────────────────────────────────────────────────

def run_boss_battle(state, enemy_key: str, phases: list[dict] | None = None) -> dict:
    """Run a multi-phase boss battle.

    *phases* is a list of dicts with keys: name, difficulty, hp, attack.
    If not provided, defaults for *enemy_key* are used.
    """
    template = ENEMIES.get(enemy_key, ENEMIES['lord_miscalculus'])
    boss_name = template['name']
    damage_taken = 0
    player_damage = 15 + state.level * 3

    if phases is None:
        phases = [
            {'name': 'Phase 1', 'difficulty': 'easy',   'hp': 50,  'attack': 10},
            {'name': 'Phase 2', 'difficulty': 'medium', 'hp': 60,  'attack': 15},
            {'name': 'Phase 3', 'difficulty': 'hard',   'hp': 70,  'attack': 20},
        ]

    clear_screen()
    fast_print(f"""
{Colors.RED}{Colors.BOLD}
  ╔══════════════════════════════════════════╗
  ║        ⚔️  BOSS BATTLE  ⚔️              ║
  ║                                          ║
  ║        {boss_name:<30}   ║
  ║                                          ║
  ╚══════════════════════════════════════════╝
{Colors.RESET}""")
    dramatic_pause(1.5)

    for phase_idx, phase in enumerate(phases):
        p_name = phase.get('name', f'Phase {phase_idx + 1}')
        difficulty = phase.get('difficulty', 'easy')
        phase_hp = phase.get('hp', 50)
        phase_max = phase_hp
        phase_atk = phase.get('attack', 10)

        fast_print(f"\n  {Colors.YELLOW}{Colors.BOLD}── {p_name} ──{Colors.RESET}")
        dramatic_pause(0.5)

        while phase_hp > 0 and state.is_alive():
            print_battle_header(f"{boss_name} ({p_name})", phase_hp, phase_max, state.hp, state.max_hp)
            print_separator('─', 45, Colors.DIM)

            question, answer = _generate_problem(difficulty)
            fast_print(f"\n  {Colors.BOLD}Solve: {Colors.YELLOW}{question}{Colors.RESET}")

            attempts = 2
            solved = False
            while attempts > 0:
                raw = prompt_answer("Your answer", attempts)
                if normalize_and_check_answer(raw, str(answer)):
                    solved = True
                    break
                attempts -= 1
                if attempts > 0:
                    fast_print(f"  {Colors.RED}Wrong! Try again.{Colors.RESET}")

            if solved:
                state.record_answer(True)
                dmg = player_damage + random.randint(0, 8)
                phase_hp -= dmg
                animate_damage(dmg)
                if state.combo > 1:
                    fast_print(f"  {Colors.MAGENTA}🔥 Combo ×{state.combo}!{Colors.RESET}")
            else:
                state.record_answer(False)
                fast_print(f"  {Colors.DIM}The answer was {answer}.{Colors.RESET}")
                hit = phase_atk + random.randint(0, 5)
                state.take_damage(hit)
                damage_taken += hit
                animate_damage(hit)

        if not state.is_alive():
            break

        if phase_hp <= 0 and phase_idx < len(phases) - 1:
            fast_print(f"\n  {Colors.YELLOW}{Colors.BOLD}{boss_name} staggers!  Entering next phase...{Colors.RESET}")
            dramatic_pause(1.0)

    won = state.is_alive()
    result = {
        'won': won,
        'xp': template['xp_reward'] if won else 0,
        'gold': template['gold_reward'] if won else 0,
        'damage_taken': damage_taken,
    }
    if won:
        fast_print(f"\n  {Colors.GREEN}{Colors.BOLD}🏆 {boss_name} has been DEFEATED!{Colors.RESET}")
    else:
        fast_print(f"\n  {Colors.RED}You have fallen to {boss_name}...{Colors.RESET}")
    return result
