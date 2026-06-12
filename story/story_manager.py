#!/usr/bin/env python3
"""
story/story_manager.py — Quantum Odyssey: The Arithmetic Saga
══════════════════════════════════════════════════════════════════
Story-flow orchestrator: shop, chapter hub, world map, minigame
arcade, random events, and the central reward processor.

Every chapter/zone file delegates hub menus, shopping, and reward
handling to this module.
"""

import json
import os
import random
import time

from engine.display import (
    Colors, type_print, fast_print, print_box, print_separator,
    clear_screen, print_dialogue, dramatic_pause, print_chapter_banner,
    print_main_banner, print_status_bar, print_achievement_unlock,
    animate_xp_gain, animate_gold_gain, animate_level_up,
    print_minigame_header,
)
from engine.input_handler import (
    prompt_choice, prompt_yes_no, press_enter_to_continue,
    show_inventory, show_stats, prompt_answer, normalize_and_check_answer,
)
from engine.game_state import save_game
from engine.progression import (
    check_achievements, display_achievements, display_skill_tree,
    upgrade_skill, ACHIEVEMENTS, SKILL_TREE,
)

from minigames.rocket_launch import play_rocket_launch
from minigames.math_sprint import play_math_sprint
from minigames.bridge_builder import play_bridge_builder
from minigames.number_ninja import play_number_ninja
from minigames.treasure_chest import play_treasure_chest
from minigames.star_collector import play_star_collector
from minigames.pattern_dj import play_pattern_dj


# ────────────────────────────────────────────────────────────────────
# Data Paths
# ────────────────────────────────────────────────────────────────────

_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')


def _load_shop_items() -> dict:
    path = os.path.join(_DATA_DIR, 'shop_items.json')
    try:
        with open(path) as fh:
            return json.load(fh)
    except Exception:
        return {}


# ────────────────────────────────────────────────────────────────────
# 1.  THE SHOP
# ────────────────────────────────────────────────────────────────────

def run_shop(state) -> None:
    """Interactive shop where the player can buy consumable items with gold.

    Loads item catalogue from ``data/shop_items.json``, displays prices,
    and processes purchases.  Items that grant immediate effects (health
    potions) are applied on purchase.
    """
    items = _load_shop_items()
    if not items:
        fast_print(f"\n  {Colors.RED}The shop is closed today...{Colors.RESET}")
        return

    item_keys = list(items.keys())

    while True:
        clear_screen()
        # ── header ──
        lines = [
            f"       🏪 THE NUMERIST'S SHOP",
            f"  ───────────────────────────────────────",
            f"  Your Gold: 🪙 {state.gold:,}",
            f"",
        ]
        for idx, key in enumerate(item_keys, 1):
            itm = items[key]
            name_str = f"{itm['name']}"
            cost_str = f"🪙 {itm['cost']}"
            lines.append(f"  {idx}. {name_str} {'.' * max(1, 30 - len(name_str))} {cost_str}")
        lines.append(f"")
        lines.append(f"  0. Leave Shop")

        print_box(lines, width=50, color=Colors.YELLOW)
        fast_print("")

        raw = input(f"  {Colors.BOLD}{Colors.YELLOW}▶ Choose an item (0 to leave): {Colors.RESET}").strip()

        if raw == '0':
            type_print("  The shopkeeper waves goodbye!", delay=0.02, color=Colors.CYAN)
            dramatic_pause(0.5)
            return

        try:
            choice_idx = int(raw) - 1
        except ValueError:
            fast_print(f"  {Colors.RED}Please enter a number.{Colors.RESET}")
            dramatic_pause(0.5)
            continue

        if choice_idx < 0 or choice_idx >= len(item_keys):
            fast_print(f"  {Colors.RED}Invalid selection.{Colors.RESET}")
            dramatic_pause(0.5)
            continue

        key = item_keys[choice_idx]
        itm = items[key]
        cost = itm['cost']
        name = itm['name']

        if state.gold < cost:
            fast_print(f"  {Colors.RED}Not enough gold! You need 🪙 {cost} but only have 🪙 {state.gold}.{Colors.RESET}")
            press_enter_to_continue()
            continue

        # Confirm purchase
        if not prompt_yes_no(f"Buy {name} for 🪙 {cost}?"):
            continue

        # Process purchase
        state.spend_gold(cost)
        fast_print(f"\n  {Colors.GREEN}✅ Purchased {name}!{Colors.RESET}")

        # Immediate effects
        if key == 'health_potion':
            state.heal(30)
            fast_print(f"  {Colors.GREEN}❤️ Restored 30 HP! (HP: {state.hp}/{state.max_hp}){Colors.RESET}")
        elif key == 'full_heal':
            state.hp = state.max_hp
            fast_print(f"  {Colors.GREEN}💖 Fully healed! (HP: {state.hp}/{state.max_hp}){Colors.RESET}")
        else:
            # Add consumable to inventory for later use
            state.add_item(name)
            fast_print(f"  {Colors.CYAN}Added to inventory.{Colors.RESET}")

        # Achievement check
        check_achievements(state)
        press_enter_to_continue()


# ────────────────────────────────────────────────────────────────────
# 2.  CHAPTER HUB
# ────────────────────────────────────────────────────────────────────

_CHAPTER_NAMES = {
    1: "⚔️  The Arithmos Plains",
    2: "🏝️  Fractonia Isles",
    3: "🏰  Algebria Fortress",
    4: "💎  Geometrix Caverns",
    5: "🌌  Calculon Nexus",
}

_ZONE_NAMES = {
    1: {
        1: "🌿 The Awakening Meadow",
        2: "🏘️ The Village of Sums",
        3: "⛏️ The Multiplication Mines",
        4: "🗼 The Sequence Spire",
        5: "🏰 Lord Miscalculus's Fortress",
    },
}


def show_chapter_hub(state) -> str:
    """Display the chapter hub and return the player's choice.

    Returns one of:
        'zone_<n>'      — enter zone n
        'shop'          — visit the shop
        'skills'        — skill tree
        'achievements'  — achievement board
        'minigames'     — minigame arcade
        'map'           — world map
        'inventory'     — view inventory
        'stats'         — view stats
        'save'          — save game
        'quit'          — quit to main menu
    """
    ch = state.current_chapter
    ch_name = _CHAPTER_NAMES.get(ch, f"Chapter {ch}")
    zones = _ZONE_NAMES.get(ch, {})

    clear_screen()
    print_separator('═', 60, Colors.YELLOW)
    fast_print(f"  {Colors.BOLD}{Colors.YELLOW}CHAPTER {ch}: {ch_name}{Colors.RESET}")
    print_separator('═', 60, Colors.YELLOW)
    fast_print("")

    # Show zones
    fast_print(f"  {Colors.BOLD}{Colors.CYAN}ZONES:{Colors.RESET}")
    zone_options = []
    for zn in sorted(zones.keys()):
        z_name = zones[zn]
        if state.is_zone_completed(ch, zn):
            status = f"{Colors.GREEN}✅ Complete{Colors.RESET}"
        elif zn <= state.current_zone:
            status = f"{Colors.YELLOW}🔓 Available{Colors.RESET}"
        else:
            status = f"{Colors.DIM}🔒 Locked{Colors.RESET}"
        fast_print(f"    {zn}. {z_name}  {status}")
        zone_options.append(z_name)

    fast_print("")
    print_separator('─', 60, Colors.CYAN)

    options = []
    # If there's an available zone, offer to enter it
    if state.current_zone <= len(zones):
        options.append(f"▶️  Enter Zone {state.current_zone}: {zones.get(state.current_zone, '???')}")
    options.extend([
        "🏪  Visit Shop",
        "🌳  Skill Tree",
        "🏆  Achievements",
        "🎮  Minigame Arcade",
        "🗺️  World Map",
        "🎒  Inventory",
        "📊  Stats",
        "💾  Save Game",
        "📤  Export Save Code",
        "❌  Quit to Menu",
    ])

    choice = prompt_choice(options, title="Select Destination / Action")
    if choice == 'save':
        return 'save'
    if choice == 'quit':
        return 'quit'

    # Map choice index to return value
    has_zone = state.current_zone <= len(zones)
    if has_zone:
        mapping = ['zone', 'shop', 'skills', 'achievements', 'minigames', 'map',
                    'inventory', 'stats', 'save', 'export', 'quit']
    else:
        mapping = ['shop', 'skills', 'achievements', 'minigames', 'map',
                    'inventory', 'stats', 'save', 'export', 'quit']

    result = mapping[choice] if isinstance(choice, int) and choice < len(mapping) else choice
    if result == 'zone':
        return f'zone_{state.current_zone}'
    return result


# ────────────────────────────────────────────────────────────────────
# 3.  MINIGAME ARCADE
# ────────────────────────────────────────────────────────────────────

class RewardBypasser:
    """Wraps GameState to intercept direct add_xp and add_gold calls made by minigames."""
    def __init__(self, state):
        object.__setattr__(self, '_state', state)
    def __getattr__(self, name):
        return getattr(self._state, name)
    def __setattr__(self, name, value):
        setattr(self._state, name, value)
    def add_xp(self, amount):
        pass
    def add_gold(self, amount):
        pass
    def record_answer(self, correct):
        if hasattr(self._state, 'record_answer'):
            self._state.record_answer(correct)


def _run_quick_minigame(game_type: str, state) -> dict:
    """Run a self-contained minigame and return result dict.

    Returns: {'score': int, 'perfect': bool, 'xp': int, 'gold': int}
    """
    bypass_state = RewardBypasser(state)
    diff = state.difficulty

    if game_type == '🚀 Rocket Launch':
        return play_rocket_launch(bypass_state, difficulty=diff)
    elif game_type == '🏃 Math Sprint':
        return play_math_sprint(bypass_state, difficulty=diff)
    elif game_type == '🏗️ Bridge Builder':
        return play_bridge_builder(bypass_state, difficulty=diff)
    elif game_type == '⚡ Number Ninja':
        return play_number_ninja(bypass_state, difficulty=diff)
    elif game_type == '🎰 Treasure Chest':
        return play_treasure_chest(bypass_state, difficulty=diff)
    elif game_type == '🌌 Star Collector':
        return play_star_collector(bypass_state, difficulty=diff)
    elif game_type == '🎵 Pattern DJ':
        return play_pattern_dj(bypass_state, difficulty=diff)
    else:
        fast_print(f"  {Colors.DIM}(Unknown minigame){Colors.RESET}")
        return {'score': 0, 'perfect': False, 'xp': 0, 'gold': 0}



def run_minigame_arcade(state) -> None:
    """Let the player choose and play a minigame from the arcade menu."""
    while True:
        clear_screen()
        fast_print(f"""
{Colors.MAGENTA}{Colors.BOLD}
  ╔══════════════════════════════════════════╗
  ║         🎮  MINIGAME ARCADE  🎮         ║
  ╚══════════════════════════════════════════╝
{Colors.RESET}""")

        games = [
            '🚀 Rocket Launch',
            '🏃 Math Sprint',
            '🏗️ Bridge Builder',
            '⚡ Number Ninja',
            '🎰 Treasure Chest',
            '🌌 Star Collector',
            '🎵 Pattern DJ',
        ]
        options = games + ['🔙 Back']
        choice = prompt_choice(options)

        if choice == 'save' or choice == 'quit':
            return
        if choice == len(games):  # Back
            return

        game_type = games[choice]
        result = _run_quick_minigame(game_type, state)
        process_rewards(state, result)

        # Check for perfectionist achievement
        if result.get('perfect', False):
            if 'perfectionist' not in state.achievements_unlocked:
                state.achievements_unlocked.append('perfectionist')
                ach = ACHIEVEMENTS.get('perfectionist', {})
                if ach:
                    from engine.display import print_achievement_unlock as pau
                    pau(ach['name'], ach.get('description', ach.get('desc', '')))
                    state.add_xp(ach.get('xp_reward', 0))

        check_achievements(state)
        press_enter_to_continue()


# ────────────────────────────────────────────────────────────────────
# 4.  WORLD MAP
# ────────────────────────────────────────────────────────────────────

def show_world_map(state) -> None:
    """Display the ASCII world map showing chapter unlock status."""
    clear_screen()
    chapters = [
        (1, "⚔️  Arithmos Plains"),
        (2, "🏝️  Fractonia Isles"),
        (3, "🏰  Algebria Fortress"),
        (4, "💎  Geometrix Caverns"),
        (5, "🌌  Calculon Nexus"),
    ]

    fast_print(f"""
{Colors.BOLD}{Colors.CYAN}
    🗺️   THE NUMERIVERSE   🗺️
    ═══════════════════════════
{Colors.RESET}""")

    for idx, (ch_num, ch_name) in enumerate(chapters):
        if ch_num <= state.chapters_unlocked:
            status = f"{Colors.GREEN}✅ UNLOCKED{Colors.RESET}"
        else:
            status = f"{Colors.DIM}🔒 LOCKED{Colors.RESET}"

        indent = "    " + "     " * idx
        connector = "└──→ " if idx > 0 else ""
        fast_print(f"{indent}{connector}[{ch_num}] {ch_name}  {status}")

    fast_print("")
    press_enter_to_continue()


# ────────────────────────────────────────────────────────────────────
# 5.  RANDOM EVENTS
# ────────────────────────────────────────────────────────────────────

def run_random_event(state) -> bool:
    """Attempt to trigger a random event (30% chance).

    Returns True if an event occurred.
    """
    if random.random() > 0.30:
        return False

    event = random.choice([
        'wandering_merchant',
        'found_treasure',
        'riddle_challenge',
        'mysterious_stranger',
        'health_spring',
    ])

    fast_print(f"\n  {Colors.MAGENTA}{Colors.BOLD}✨ RANDOM EVENT! ✨{Colors.RESET}")
    dramatic_pause(0.5)

    if event == 'wandering_merchant':
        items_pool = _load_shop_items()
        if items_pool:
            key = random.choice(list(items_pool.keys()))
            itm = items_pool[key]
            discount_price = max(10, itm['cost'] // 2)
            print_dialogue("Wandering Merchant", f"Psst! I have a {itm['name']} for just 🪙 {discount_price}! Interested?")
            if prompt_yes_no("Buy it?") and state.spend_gold(discount_price):
                if key in ('health_potion',):
                    state.heal(30)
                    fast_print(f"  {Colors.GREEN}❤️ Healed 30 HP!{Colors.RESET}")
                elif key == 'full_heal':
                    state.hp = state.max_hp
                    fast_print(f"  {Colors.GREEN}💖 Full heal!{Colors.RESET}")
                else:
                    state.add_item(itm['name'])
                fast_print(f"  {Colors.GREEN}✅ Purchased {itm['name']}!{Colors.RESET}")
            elif state.gold < discount_price:
                fast_print(f"  {Colors.RED}Not enough gold.{Colors.RESET}")
            else:
                fast_print(f"  {Colors.DIM}The merchant shrugs and walks away.{Colors.RESET}")

    elif event == 'found_treasure':
        gold_found = random.randint(20, 80)
        state.add_gold(gold_found)
        fast_print(f"  {Colors.YELLOW}You stumble upon a hidden treasure chest!{Colors.RESET}")
        animate_gold_gain(gold_found)

    elif event == 'riddle_challenge':
        a = random.randint(5, 25)
        b = random.randint(5, 25)
        answer = a + b
        print_dialogue("Riddle Sphinx", f"I am the sum of {a} and {b}. What number am I?")
        raw = prompt_answer("Your answer: ")
        if normalize_and_check_answer(raw, str(answer)):
            xp = random.randint(30, 60)
            state.add_xp(xp)
            state.record_answer(True)
            fast_print(f"  {Colors.GREEN}✅ Correct!{Colors.RESET}")
            animate_xp_gain(xp)
        else:
            state.record_answer(False)
            fast_print(f"  {Colors.RED}❌ The answer was {answer}. Better luck next time!{Colors.RESET}")

    elif event == 'mysterious_stranger':
        tips = [
            "The boss has three phases. Pace yourself and keep your HP high.",
            "Combos are more powerful than you think. Chain correct answers!",
            "The shop sells Shield Crystals — they can save your life in boss fights.",
            "Don't forget to check the skill tree. Every point counts!",
            "Accuracy matters more than speed. Think before you answer.",
        ]
        print_dialogue("Mysterious Stranger",
                        f"A word of advice, Numerist: {random.choice(tips)}")

    elif event == 'health_spring':
        heal_amt = random.randint(15, 35)
        state.heal(heal_amt)
        fast_print(f"  {Colors.CYAN}💧 You find a bubbling health spring!{Colors.RESET}")
        fast_print(f"  {Colors.GREEN}❤️ Restored {heal_amt} HP! (HP: {state.hp}/{state.max_hp}){Colors.RESET}")

    press_enter_to_continue()
    return True


# ────────────────────────────────────────────────────────────────────
# 6.  CENTRAL REWARD PROCESSOR
# ────────────────────────────────────────────────────────────────────

def process_rewards(state, result_dict: dict) -> None:
    """Process rewards from a battle, puzzle, or minigame.

    Expected keys in *result_dict*:
        xp (int), gold (int)
    Optional:
        won (bool), damage_taken (int), score (int), perfect (bool)
    """
    xp = result_dict.get('xp', 0)
    gold = result_dict.get('gold', 0)

    # quick_calc skill: +10% gold per level (replaces phantom gold_magnet)
    skills = getattr(state, 'skills', {})
    quick_calc_lv = skills.get('quick_calc', 0)
    if quick_calc_lv > 0:
        bonus = int(gold * 0.10 * quick_calc_lv)
        gold += bonus

    # Combo XP bonus: +5% per combo count, using quick_calc as multiplier
    combo = getattr(state, 'combo_count', 0)
    if quick_calc_lv > 0 and combo > 0:
        bonus = int(xp * 0.05 * min(combo, 10))
        xp += min(bonus, xp)  # cap at 2× base

    if xp > 0:
        animate_xp_gain(xp)
        levelled_up, new_level = state.add_xp(xp)
        if levelled_up:
            animate_level_up(new_level, state.title)

    if gold > 0:
        animate_gold_gain(gold)
        state.add_gold(gold)

    # Check achievements after rewards
    check_achievements(state)
