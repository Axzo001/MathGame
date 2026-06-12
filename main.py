#!/usr/bin/env python3
"""
main.py — Quantum Odyssey: The Arithmetic Saga
================================================

The main entry point for the game. Handles:
- Main menu, slot loading/saving, character setup, arcade-only quick start.
- Orchestrates chapter transitions and skill displays.
"""

import os
import sys
import time

# Ensure project root is on Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from engine.display import (
    Colors, type_print, fast_print, clear_screen, print_main_banner,
    print_separator, print_box, dramatic_pause, print_status_bar,
    print_game_over, print_victory,
)
from engine.game_state import (
    GameState, save_game, load_game, list_saves, delete_save, import_save_code,
)
from engine.ai_engine import configure_ai_menu
from story.ai_quest import run_ai_quest
from engine.input_handler import (
    prompt_choice, prompt_text, prompt_yes_no, press_enter_to_continue,
    show_inventory, show_stats,
)
from engine.progression import (
    display_achievements, display_skill_tree,
)
from story.story_manager import (
    show_world_map, show_chapter_hub, run_shop, run_minigame_arcade,
)
from story.chapter1_arithmos import play_chapter1
from engine.translation import tr


def new_game():
    """Start a new game: create character, play intro, start chapter 1."""
    clear_screen()
    print_main_banner()
    fast_print("")
    
    type_print(tr("Welcome, initiate! The Numeriverse is in grave danger."), Colors.CYAN)
    type_print(tr("Lord Miscalculus has scattered the math equations of power."), Colors.CYAN)
    type_print(tr("What is your name, brave Numerist?"), Colors.CYAN)
    fast_print("")
    
    name = ""
    while not name:
        name = prompt_text(tr("Enter your name: ")).strip()
        if len(name) < 2:
            fast_print(f"  {Colors.RED}{tr('Name must be at least 2 characters long.')}{Colors.RESET}")
            name = ""
            
    # Setup state
    state = GameState()
    state.player_name = name
    state.current_chapter = 1
    state.current_zone = 1
    
    clear_screen()
    print_box([
        tr("CHARACTER CREATED!"),
        "",
        f"{tr('Name:  ')}{state.player_name}",
        f"{tr('Title: ')}{state.title}",
        f"{tr('Level: ')}{state.level}",
        f"{tr('HP:    ')}{state.hp}/{state.max_hp}",
    ], color=Colors.GREEN, title=tr("STATUS"))
    
    dramatic_pause(1.0)
    type_print(tr("\n  'Let the odyssey begin!' Figaro's voice calls in the wind..."), Colors.YELLOW)
    press_enter_to_continue()
    
    # Save initially
    save_game(state, slot=1)
    
    game_loop(state)


def continue_game():
    """Show save slots and load game state."""
    while True:
        clear_screen()
        print_separator('═', 50, Colors.YELLOW)
        fast_print(f"  {Colors.BOLD}{Colors.YELLOW}📂 LOAD SAVE GAME{Colors.RESET}")
        print_separator('═', 50, Colors.YELLOW)
        fast_print("")
        
        saves = list_saves()
        options = []
        for s in saves:
            meta = f"Slot {s['slot']} | {s['player_name']} (Lv.{s['level']}) | Ch.{s['chapter']} | {s.get('last_played', 'Unknown')}"
            options.append(meta)
            
        options.append("📥 Import Save Code")
        options.append("🔙 Back to Main Menu")
        choice = prompt_choice(options, title="Select Save Slot / Action")
        
        if choice == 'back' or choice == len(options) - 1:
            return
            
        if choice == len(options) - 2:
            # Import Save Code
            clear_screen()
            print_separator('═', 50, Colors.CYAN)
            fast_print(f"  {Colors.BOLD}{Colors.CYAN}📥 IMPORT SAVE CODE{Colors.RESET}")
            print_separator('═', 50, Colors.CYAN)
            fast_print("\n  Please paste your compressed Base64 Save Code below:")
            code = prompt_text("  Save Code").strip()
            if code:
                state = import_save_code(code)
                if state:
                    fast_print(f"\n  {Colors.GREEN}✅ Save code successfully decoded! Loading...{Colors.RESET}")
                    dramatic_pause(1.0)
                    game_loop(state)
                    return
                else:
                    fast_print(f"\n  {Colors.RED}❌ Invalid or corrupt Save Code. Please try again.{Colors.RESET}")
                    press_enter_to_continue()
            continue
            
        selected_slot = saves[choice]['slot']
        state = load_game(selected_slot)
        if state:
            fast_print(f"\n  {Colors.GREEN}Game loaded successfully!{Colors.RESET}")
            dramatic_pause(1.0)
            game_loop(state)
            return
        else:
            fast_print(f"\n  {Colors.RED}Failed to load save in slot {selected_slot}.{Colors.RESET}")
            press_enter_to_continue()


def game_loop(state):
    """Main gameplay loop orchestrating chapter progression."""
    while True:
        if state.current_chapter == 1:
            res = play_chapter1(state)
            if res == 'quit':
                return
        else:
            # Future chapters (2-5)
            clear_screen()
            print_box([
                "🌟 COMING SOON 🌟",
                "",
                "You have restored the Arithmos Plains!",
                "Chapter 2: Fractonia Isles is currently locked.",
                "",
                "Keep practicing in the Minigame Arcade!",
                "Thanks for playing Quantum Odyssey!"
            ], color=Colors.CYAN, title="EPILOGUE")
            
            options = [
                "🕹️ Visit Minigame Arcade",
                "🌳 Visit Skill Tree",
                "🏆 View Achievements",
                "🎒 View Stats & Inventory",
                "💾 Save Game",
                "❌ Exit to Main Menu"
            ]
            choice = prompt_choice(options)
            if choice == 0:
                run_minigame_arcade(state)
            elif choice == 1:
                display_skill_tree(state)
            elif choice == 2:
                display_achievements(state)
            elif choice == 3:
                clear_screen()
                show_stats(state)
                show_inventory(state)
                press_enter_to_continue()
            elif choice == 4:
                save_game(state)
                fast_print(f"  {Colors.GREEN}Game saved!{Colors.RESET}")
                press_enter_to_continue()
            else:
                return


def main_menu():
    """Main menu entry point."""
    while True:
        clear_screen()
        print_main_banner()
        fast_print("")
        
        options = [
            "⚔️  New Game (Slot 1)",
            "📂  Continue / Load Game",
            "🌌  AI Infinite Quest",
            "⚙️  Settings & Gemini AI",
            "🎮  Minigame Arcade (Quick Play)",
            "🏆  Achievements & Stats",
            "❌  Exit"
        ]
        
        choice = prompt_choice(options, title="Main Menu")
        
        if choice == 0:
            new_game()
        elif choice == 1:
            continue_game()
        elif choice == 2:
            state = GameState()
            state.player_name = "Guest Numerist"
            state.difficulty = "beginner"
            run_ai_quest(state)
        elif choice == 3:
            configure_ai_menu()
        elif choice == 4:
            # Quick play with dummy state
            state = GameState()
            state.player_name = "Guest Numerist"
            state.difficulty = "beginner"
            run_minigame_arcade(state)
        elif choice == 5:
            # View achievements for guest/general stats
            state = GameState()
            display_achievements(state)
        elif choice == 6 or choice == 'quit':
            clear_screen()
            fast_print("\n  Thank you for playing Quantum Odyssey! Goodbye.")
            sys.exit(0)


if __name__ == '__main__':
    try:
        main_menu()
    except KeyboardInterrupt:
        clear_screen()
        fast_print("\n  Game terminated by user (KeyboardInterrupt). Goodbye!")
        sys.exit(0)
