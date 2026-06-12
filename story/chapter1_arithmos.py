#!/usr/bin/env python3
"""
story/chapter1_arithmos.py — Quantum Odyssey: The Arithmetic Saga
==================================================================

📖 CHAPTER 1: THE ARITHMOS PLAINS

Orchestrates the story progression through all 5 zones of Chapter 1.
Handles dialogue, story choice prompts, fights, and the final boss.
"""

import random
import time

from engine.display import (
    Colors, type_print, fast_print, clear_screen, print_box,
    print_separator, print_dialogue, dramatic_pause,
    print_chapter_banner, print_status_bar, slow_dots,
    print_game_over, print_victory,
    animate_damage, animate_xp_gain, animate_gold_gain,
)
from engine.input_handler import (
    prompt_choice, press_enter_to_continue, prompt_answer,
    prompt_yes_no, normalize_and_check_answer,
)
from engine.game_state import save_game, export_save_code
from engine.combat import run_battle, run_boss_battle
from engine.progression import display_skill_tree, display_achievements
from engine.scene_art import (
    animate_scene, get_scene, get_character_art, get_weather,
    print_scene, flash_scene,
)
from story.story_manager import (
    run_shop, run_random_event, process_rewards, run_minigame_arcade,
    show_chapter_hub,
)
from puzzles.puzzle_factory import generate_puzzle_for_chapter


def _ask_story_puzzle(state, zone_num, speaker_name, success_msg, failure_msg) -> bool:
    """Helper to generate and prompt for a puzzle from the story NPCs.
    
    Returns: True if correct, False if wrong/skipped.
    """
    puzzle = generate_puzzle_for_chapter(1, zone_num, state.difficulty)
    question = puzzle['question']
    correct_ans = str(puzzle['answer'])
    
    fast_print("")
    print_separator('─', 50, Colors.CYAN)
    fast_print(f"  {Colors.BOLD}Challenge Puzzle:{Colors.RESET}")
    fast_print(f"  {Colors.YELLOW}{question}{Colors.RESET}")
    if puzzle.get('hint'):
        fast_print(f"  {Colors.DIM}(Hint: {puzzle['hint']}){Colors.RESET}")
    print_separator('─', 50, Colors.CYAN)
    fast_print("")
    
    ans = prompt_answer("  Your answer: ")
    
    if normalize_and_check_answer(ans, correct_ans):
        state.record_answer(True)
        print_dialogue(speaker_name, success_msg, Colors.GREEN)
        # award minor XP for single puzzle
        rewards = {'xp': 30, 'gold': 15}
        process_rewards(state, rewards)
        return True
    else:
        state.record_answer(False)
        print_dialogue(speaker_name, f"{failure_msg} The correct answer was {correct_ans}.", Colors.RED)
        # small penalty: take 5 damage for story wrong answers
        fast_print(f"  {Colors.RED}You lose focus and take 5 damage!{Colors.RESET}")
        state.take_damage(5)
        dramatic_pause(1.0)
        return False



# ────────────────────────────────────────────────────────────────────
# Zone 1: The Awakening Meadow
# ────────────────────────────────────────────────────────────────────

def zone1_awakening_meadow(state) -> str:
    clear_screen()
    print_status_bar(state)
    print_chapter_banner(1, "THE ARITHMOS PLAINS", "Where Numbers Come Alive")

    # Scene reveal
    animate_scene(get_scene('meadow'), delay=0.05, color=Colors.RESET)
    fast_print("")

    type_print("  You open your eyes. Golden rays of sunlight wash over a lush, green meadow.", Colors.WHITE)
    type_print("  Everything is peaceful, yet floating in the air are glowing, numeric glyphs...", Colors.WHITE)
    dramatic_pause(1.0)

    type_print("  'Ah, you are finally awake!' a warm voice echoes.", Colors.CYAN)
    type_print("  Approaching you is a refined-looking red fox wearing small spectacles", Colors.CYAN)
    type_print("  and carrying a large wooden abacus. He bows politely.", Colors.CYAN)
    dramatic_pause(0.5)

    # Character portrait reveal
    fast_print("")
    animate_scene(get_character_art('figaro'), delay=0.04, color=Colors.YELLOW)
    fast_print("")
    print_dialogue("Professor Figaro", "Greetings, young traveler! I am Professor Figaro. You are in the Arithmos Plains.")
    print_dialogue("Professor Figaro", "Lord Miscalculus has stolen the Great Equations, scrambling math across the Numeriverse.")
    print_dialogue("Professor Figaro", "Only a true Numerist can restore the balance. Tell me, do you know how to add?")
    
    # Story choice
    options = [
        "Yes, addition is easy!",
        "I'm a bit rusty, but I can try.",
        "Where am I again?"
    ]
    choice = prompt_choice(options)
    
    if choice == 0:
        print_dialogue("Professor Figaro", "Excellent! Let us test your addition skills with a simple challenge.")
    elif choice == 1:
        print_dialogue("Professor Figaro", "No worries! Math is a journey of practice. Let's start with a warm-up.")
    else:
        print_dialogue("Professor Figaro", "This is the Arithmos Plains, the first realm of the Numeriverse. Now, let us try a puzzle.")
        
    # Puzzle 1
    _ask_story_puzzle(
        state, 1, "Professor Figaro",
        "Splendid! Your addition skills are sharp.",
        "Oh dear, let's try to focus on regrouping the numbers."
    )
    
    print_dialogue("Professor Figaro", "Excellent. Subtraction is next. It is the art of difference. Let's try this.")
    
    # Puzzle 2
    _ask_story_puzzle(
        state, 1, "Professor Figaro",
        "Remarkable! You grasp differences well.",
        "No matter, let us remember subtraction is simply backwards addition."
    )
    
    print_dialogue("Professor Figaro", "One final check. Let's see if you can solve this mixed challenge.")
    
    # Puzzle 3
    _ask_story_puzzle(
        state, 1, "Professor Figaro",
        "Marvellous! You are indeed ready. Take this map and shop potion.",
        "A small stumble, but practice makes perfect. Here are some basic supplies."
    )
    
    # Give starting items
    state.add_item("🧪 Hint Potion")
    state.add_item("❤️ Health Potion")
    fast_print(f"\n  {Colors.YELLOW}🎁 Gained: 1x Hint Potion, 1x Health Potion!{Colors.RESET}")
    
    state.current_zone = 2
    save_game(state)
    
    type_print("\n  Professor Figaro points toward a dust path. 'Go forth to the Village of Sums!'", Colors.CYAN)
    press_enter_to_continue()
    return 'completed'


# ────────────────────────────────────────────────────────────────────
# Zone 2: The Village of Sums
# ────────────────────────────────────────────────────────────────────

def zone2_village_of_sums(state) -> str:
    clear_screen()
    print_status_bar(state)
    print_chapter_banner(1, "ZONE 2: THE VILLAGE OF SUMS", "Numbers in Chaos")

    # Scene reveal
    animate_scene(get_scene('village'), delay=0.05, color=Colors.RESET)
    fast_print("")

    type_print("  You walk into a village where the houses look like wooden blocks with + and - signs.", Colors.WHITE)
    type_print("  The villagers, small blocky creatures, are rushing about in confusion.", Colors.WHITE)
    dramatic_pause(1.0)

    type_print("  An old owl wearing a tiny top-hat flies down to greet you.", Colors.CYAN)
    fast_print("")
    animate_scene(get_character_art('mayor_tally'), delay=0.04, color=Colors.WHITE)
    fast_print("")
    print_dialogue("Mayor Tally", "Welcome! I am Mayor Tally. Our sum-blocks have been jumbled up by a Glitch Goblin!")
    print_dialogue("Mayor Tally", "The ledger is incorrect. Please help us solve these word problems to balance our store accounts!")
    
    # Word Puzzles
    _ask_story_puzzle(
        state, 2, "Mayor Tally",
        "Thank you! That balances our apple cart account.",
        "Oh, that's not correct. The apples are still unbalanced!"
    )
    
    _ask_story_puzzle(
        state, 2, "Mayor Tally",
        "Spot on! The brick count for our town wall is correct now.",
        "Incorrect! The wall blocks might crumble if we use that count."
    )
    
    type_print("\n  Suddenly, a high-pitched cackle echoes from behind a block-house!", Colors.WHITE)
    type_print("  A mischievous green goblin caked in purple static jumps out, holding a bag of numbers!", Colors.RED)
    fast_print("")
    animate_scene(get_character_art('glitch_goblin'), delay=0.04, color=Colors.GREEN)
    fast_print("")
    dramatic_pause(1.0)
    
    print_dialogue("Glitch Goblin", "Hehehe! Numbers belong to Lord Miscalculus now! Fight me if you dare!")
    press_enter_to_continue("Prepare for battle!")
    
    # Combat
    battle_result = run_battle(state, 'glitch_goblin')
    
    if not state.is_alive():
        return 'game_over'
        
    if battle_result.get('won', False):
        process_rewards(state, battle_result)
        print_dialogue("Mayor Tally", "Hooray! The goblin has dropped our numbers. You saved our village!", Colors.GREEN)
        # Unlock achievement
        if state.unlock_achievement('first_steps'):
            fast_print(f"  {Colors.YELLOW}🏆 Achievement Unlocked: First Steps (Complete your first puzzle){Colors.RESET}")
            state.add_xp(50)
            
        state.current_zone = 3
        save_game(state)
        press_enter_to_continue()
        return 'completed'
    else:
        return 'game_over'


# ────────────────────────────────────────────────────────────────────
# Zone 3: The Multiplication Mines
# ────────────────────────────────────────────────────────────────────

def zone3_multiplication_mines(state) -> str:
    clear_screen()
    print_status_bar(state)
    print_chapter_banner(1, "ZONE 3: THE MULTIPLICATION MINES", "Crystals of × and ÷")

    # Scene reveal with cave ambient
    animate_scene(get_weather('cave'), delay=0.04, color=Colors.DIM)
    animate_scene(get_scene('mines'), delay=0.05, color=Colors.RESET)
    fast_print("")

    type_print("  Deep underground, glowing crystals shaped like 'X' and '÷' illuminate the cavern walls.", Colors.WHITE)
    type_print("  You hear the rhythmic clanging of pickaxes. A sturdy badger in miner gear waves.", Colors.CYAN)
    fast_print("")
    animate_scene(get_character_art('miner_max'), delay=0.04, color=Colors.DIM)
    fast_print("")
    dramatic_pause(0.8)
    
    print_dialogue("Miner Max", "Watch your step, kid! These mines are overrun with static Error Sprites.")
    print_dialogue("Miner Max", "We're trying to mine these multiplication gems, but our drills are jammed by math errors.")
    
    options = [
        "Let me help unjam the drills.",
        "I can fight off the Error Sprites for you.",
        "What do these gems do?"
    ]
    choice = prompt_choice(options)
    
    if choice == 2:
        print_dialogue("Miner Max", "These gems power the arithmetic gate to the Spire. We need them unjammed!")
        
    # Gem puzzle 1
    _ask_story_puzzle(
        state, 3, "Miner Max",
        "Gem unjammed! Look at it sparkle!",
        "Drill jammed tighter! Be careful."
    )
    
    # Gem puzzle 2
    _ask_story_puzzle(
        state, 3, "Miner Max",
        "Yes! Division gem extracted successfully.",
        "The crystal shattered! We need to calibrate our divisor."
    )
    
    type_print("\n  Two glowing fairy-like creatures caked in red bugs flutter down aggressively!", Colors.RED)
    fast_print("")
    animate_scene(get_character_art('error_sprite'), delay=0.04, color=Colors.RED)
    fast_print("")
    press_enter_to_continue("Error Sprites attack!")
    
    # Battle 1
    res1 = run_battle(state, 'error_sprite')
    if not state.is_alive():
        return 'game_over'
    if res1.get('won'):
        process_rewards(state, res1)
    else:
        return 'game_over'
        
    # Hidden treasure opportunity
    fast_print(f"\n  {Colors.CYAN}Miner Max points to a narrow side tunnel. 'There's a chest down there, but it's risky.'{Colors.RESET}")
    if prompt_yes_no("Explore the side tunnel?"):
        type_print("  You walk down the narrow tunnel. A locked iron chest sits in the corner.", Colors.WHITE)
        # Riddle / Lock puzzle
        _ask_story_puzzle(
            state, 3, "Chest Lock",
            "CLICK! The chest opens!",
            "BUZZ! The lock shocks your hand!"
        )
        # If unlocked
        if state.combo_count > 0: # last answer was correct
            state.add_gold(150)
            state.add_item("🛡️ Shield Crystal")
            fast_print(f"  {Colors.YELLOW}🎁 Found: 🪙 150 gold and 1x Shield Crystal!{Colors.RESET}")
            dramatic_pause(1.0)
            
    type_print("\n  Another Error Sprite blocks the mine exit!", Colors.RED)
    press_enter_to_continue("Defend yourself!")
    
    # Battle 2
    res2 = run_battle(state, 'error_sprite')
    if not state.is_alive():
        return 'game_over'
    if res2.get('won'):
        process_rewards(state, res2)
        print_dialogue("Miner Max", "Mining tracks are clear now. Safe travels up to the Spire!", Colors.GREEN)
        state.current_zone = 4
        save_game(state)
        press_enter_to_continue()
        return 'completed'
    else:
        return 'game_over'


# ────────────────────────────────────────────────────────────────────
# Zone 4: The Sequence Spire
# ────────────────────────────────────────────────────────────────────

def zone4_sequence_spire(state) -> str:
    clear_screen()
    print_status_bar(state)
    print_chapter_banner(1, "ZONE 4: THE SEQUENCE SPIRE", "Patterns Unlock the Path")

    # Scene reveal with star ambient
    animate_scene(get_weather('stars'), delay=0.04, color=Colors.BLUE)
    animate_scene(get_scene('spire'), delay=0.05, color=Colors.RESET)
    fast_print("")

    type_print("  A massive white marble tower stretches into the sky, wrapped in floating patterns.", Colors.WHITE)
    type_print("  Standing at the gates is a tall crane bird wearing a flowing blue cloak.", Colors.CYAN)
    fast_print("")
    animate_scene(get_character_art('oracle_sera'), delay=0.04, color=Colors.BLUE)
    fast_print("")
    dramatic_pause(1.0)
    
    print_dialogue("Oracle Sera", "Welcome, Numerist. I am Sera. This Spire resonates with sequence patterns.")
    print_dialogue("Oracle Sera", "Lord Miscalculus's general, the Null Knight, has locked the upper observatory.")
    print_dialogue("Oracle Sera", "Complete the sequence puzzles to unlock the steps of the spire.")
    
    # Base shop check
    if prompt_yes_no("Would you like to buy items from the Spire Merchant first?"):
        run_shop(state)
        
    # Sequence puzzle 1
    _ask_story_puzzle(
        state, 4, "Oracle Sera",
        "Correct! The stairs of the first floor align.",
        "Incorrect. The pattern breaks, and the step retracts."
    )
    
    # Sequence puzzle 2
    _ask_story_puzzle(
        state, 4, "Oracle Sera",
        "Outstanding! The second level gate opens.",
        "Error. The sequence is broken."
    )
    
    type_print("\n  At the top of the stairs, a lumbering knight in dark armor blocks the gate.", Colors.WHITE)
    type_print("  His shield carries a giant '0' symbol. The Null Knight!", Colors.RED)
    fast_print("")
    animate_scene(get_character_art('null_knight'), delay=0.04, color=Colors.DIM)
    fast_print("")
    press_enter_to_continue("Fight the Null Knight!")
    
    # Null Knight Battle
    battle_result = run_battle(state, 'null_knight')
    
    if not state.is_alive():
        return 'game_over'
        
    if battle_result.get('won', False):
        process_rewards(state, battle_result)
        print_dialogue("Oracle Sera", "The Null Knight is defeated. The portal to the Dark Fortress is open.", Colors.GREEN)
        
        state.current_zone = 5
        save_game(state)
        press_enter_to_continue()
        return 'completed'
    else:
        return 'game_over'


# ────────────────────────────────────────────────────────────────────
# Zone 5: Lord Miscalculus's Fortress (BOSS)
# ────────────────────────────────────────────────────────────────────

def zone5_boss_fortress(state) -> str:
    clear_screen()
    print_status_bar(state)
    print_chapter_banner(1, "ZONE 5: LORD MISCALCULUS'S FORTRESS", "The Final Battle")

    # Storm ambient + fortress
    animate_scene(get_weather('storm'), delay=0.04, color=Colors.DIM)
    flash_scene(get_scene('fortress'), times=2, color=Colors.RED)
    fast_print("")

    type_print("  You stand before the dark math citadel. Crimson storms rage above.", Colors.WHITE)
    type_print("  The main gate is locked with a glowing prime factorization lock.", Colors.CYAN)
    dramatic_pause(1.0)
    
    # Gate lock puzzle
    _ask_story_puzzle(
        state, 5, " citadel Gate",
        "The massive iron doors rumble and swing open!",
        "The gate shocks you. Try to find the prime factors!"
    )
    
    type_print("\n  Inside the throne room, Lord Miscalculus sits on a throne of jagged number blocks.", Colors.RED)
    type_print("  His eyes glow with chaotic purple light. He cackles madly.", Colors.RED)
    fast_print("")
    flash_scene(get_character_art('miscalculus'), times=3, color=Colors.RED)
    fast_print("")
    dramatic_pause(1.0)
    
    print_dialogue("Lord Miscalculus", "Mwahaha! You think your mental math can match my chaotic formulas?")
    print_dialogue("Lord Miscalculus", "I will scramble your mind and erase your equations!")
    press_enter_to_continue("The final boss battle begins!")
    
    # 3-Phase Boss Battle
    boss_phases = [
        {'name': 'Phase 1: Basic Chaos',   'difficulty': 'easy',   'hp': 60,  'attack': 10},
        {'name': 'Phase 2: Mixed Scramble',  'difficulty': 'medium', 'hp': 85,  'attack': 15},
        {'name': 'Phase 3: Order Overlord', 'difficulty': 'hard',   'hp': 110, 'attack': 22},
    ]
    
    boss_result = run_boss_battle(state, 'lord_miscalculus', phases=boss_phases)
    
    if not state.is_alive():
        return 'game_over'
        
    if boss_result.get('won', False):
        process_rewards(state, boss_result)
        
        # Unlock achievement
        if state.unlock_achievement('boss_slayer'):
            fast_print(f"  {Colors.YELLOW}🏆 Achievement Unlocked: Boss Slayer (Defeat your first boss){Colors.RESET}")
            state.add_xp(200)
        if state.unlock_achievement('chapter1_complete'):
            fast_print(f"  {Colors.YELLOW}🏆 Achievement Unlocked: Arithmos Champion (Complete Chapter 1){Colors.RESET}")
            state.add_xp(500)
            
        clear_screen()
        print_victory()
        
        type_print("  Lord Miscalculus screams as his chaotic glyphs shatter into pixels!", Colors.WHITE)
        type_print("  The skies clear. Sunlight returns to the Arithmos Plains.", Colors.WHITE)
        type_print("  Professor Figaro, Mayor Tally, Miner Max, and Sera arrive, cheering for you!", Colors.GREEN)
        print_dialogue("Professor Figaro", "Truly magnificent! The Arithmos Plains are restored.", Colors.GREEN)
        print_dialogue("Professor Figaro", "But this is just the beginning. The Fractonia Isles are still in chaos...")
        
        # Chapter complete markers
        state.chapters_completed.append(1)
        state.current_chapter = 2
        state.current_zone = 0
        save_game(state)
        
        press_enter_to_continue("Unlock Chapter 2: Fractonia Isles!")
        return 'completed'
    else:
        return 'game_over'


# ────────────────────────────────────────────────────────────────────
# Orchestrator
# ────────────────────────────────────────────────────────────────────

def play_chapter1(state) -> str:
    """Orchestrates all 5 zones of Chapter 1.
    
    Returns one of: 'completed', 'game_over', 'quit', 'save_quit'
    """
    while state.current_chapter == 1:
        zone = state.current_zone
        if zone == 0:
            zone = 1
            state.current_zone = 1
            save_game(state)
            
        # Chapter Hub choice between zones (except Zone 1)
        if zone > 1:
            hub_choice = show_chapter_hub(state)
            if hub_choice == 'shop':
                run_shop(state)
                continue
            elif hub_choice == 'skills':
                display_skill_tree(state)
                continue
            elif hub_choice == 'achievements':
                display_achievements(state)
                continue
            elif hub_choice == 'minigames':
                run_minigame_arcade(state)
                continue
            elif hub_choice == 'save':
                save_game(state)
                fast_print(f"  {Colors.GREEN}Game saved successfully!{Colors.RESET}")
                press_enter_to_continue()
                continue
            elif hub_choice == 'export':
                clear_screen()
                print_separator('═', 60, Colors.CYAN)
                fast_print(f"  {Colors.BOLD}{Colors.CYAN}📤 EXPORT SAVE CODE{Colors.RESET}")
                print_separator('═', 60, Colors.CYAN)
                code = export_save_code(state)
                fast_print("\n  Your game progress has been converted into a save code.")
                fast_print("  Copy and save this code to resume from any device!\n")
                print_box([code], color=Colors.GREEN, title="SAVE CODE")
                fast_print("")
                press_enter_to_continue()
                continue
            elif hub_choice == 'quit':
                return 'quit'
            elif hub_choice.startswith('zone_'):
                # Enter current zone
                pass
                
        # Play the zone
        if state.current_zone == 1:
            res = zone1_awakening_meadow(state)
        elif state.current_zone == 2:
            res = zone2_village_of_sums(state)
        elif state.current_zone == 3:
            res = zone3_multiplication_mines(state)
        elif state.current_zone == 4:
            res = zone4_sequence_spire(state)
        elif state.current_zone == 5:
            res = zone5_boss_fortress(state)
        else:
            res = 'completed'
            
        if res == 'game_over':
            print_game_over()
            press_enter_to_continue()
            return 'game_over'
        elif res == 'quit':
            return 'quit'
        elif res == 'save_quit':
            save_game(state)
            return 'quit'
            
    return 'completed'
