#!/usr/bin/env python3
import os
import sys
import time
import random
import json

# ANSI Colors for premium terminal styling
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    BG_BLUE = '\033[44m'
    BG_RED = '\033[41m'

def clear_screen():
    """Clears the terminal screen for smooth transitions."""
    os.system('cls' if os.name == 'nt' else 'clear')

def type_print(text, delay=0.02, color=Colors.RESET, end='\n'):
    """Prints text with a typewriter effect for dramatic storytelling."""
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(Colors.RESET + end)

def print_banner():
    """Prints a beautiful ASCII art banner for the game."""
    banner = fr"""
{Colors.CYAN}{Colors.BOLD}========================================================================
     ____  _   _   _   _   _ _____ _   _ __  __    ___  ____  ____  ____  ____
    / ___|| | | | / \ | \ | |_   _| | | |  \/  |  / _ \|  _ \/ ___|/ ___|/ ___|
   | |  _ | | | |/ _ \|  \| | | | | | | | |\/| | | | | | | | \___ \\___ \\___ \\
   | |_| || |_| / ___ \ |\  | | | | |_| | |  | | | |_| | |_| |___) |___) |__) |
    \____| \___/_/   \_\_| \_| |_|  \___/|_|  |_|  \___/|____/|____/|____/____/
                                                                               
                    -- THE ARITHMETIC ODYSSEY --
========================================================================{Colors.RESET}
"""
    print(banner)

class GameState:
    def __init__(self):
        self.player_name = ""
        self.health = 100
        self.inventory = []
        self.current_sector = "Entryway"
        self.puzzles_solved = 0
        self.score = 0

    def to_dict(self):
        return {
            "player_name": self.player_name,
            "health": self.health,
            "inventory": self.inventory,
            "current_sector": self.current_sector,
            "puzzles_solved": self.puzzles_solved,
            "score": self.score
        }

    def load_dict(self, data):
        self.player_name = data.get("player_name", "")
        self.health = data.get("health", 100)
        self.inventory = data.get("inventory", [])
        self.current_sector = data.get("current_sector", "Entryway")
        self.puzzles_solved = data.get("puzzles_solved", 0)
        self.score = data.get("score", 0)

SAVE_FILE = "quantum_odyssey_save.json"

def save_game(state):
    """Saves the current game state to a JSON file."""
    try:
        with open(SAVE_FILE, 'w') as f:
            json.dump(state.to_dict(), f, indent=4)
        type_print("System check: Checkpoint saved successfully.", delay=0.01, color=Colors.GREEN)
    except Exception as e:
        type_print(f"System error: Failed to save progress. {e}", delay=0.01, color=Colors.RED)

def load_game():
    """Loads a saved game state if it exists."""
    if not os.path.exists(SAVE_FILE):
        return None
    try:
        with open(SAVE_FILE, 'r') as f:
            data = json.load(f)
        state = GameState()
        state.load_dict(data)
        return state
    except Exception:
        return None

def show_status(state):
    """Displays the player's current health, inventory, and stats."""
    status_bar = f"""
{Colors.BOLD}[ Player: {Colors.YELLOW}{state.player_name}{Colors.RESET}{Colors.BOLD} | HP: {Colors.GREEN if state.health > 50 else Colors.RED}{state.health}%{Colors.RESET}{Colors.BOLD} | Sector: {Colors.CYAN}{state.current_sector}{Colors.RESET}{Colors.BOLD} | Solved: {Colors.BLUE}{state.puzzles_solved}{Colors.RESET}{Colors.BOLD} | Score: {Colors.YELLOW}{state.score}{Colors.RESET}{Colors.BOLD} ]
[ Inventory: {Colors.GREEN}{', '.join(state.inventory) if state.inventory else 'Empty'}{Colors.RESET}{Colors.BOLD} ]
------------------------------------------------------------------------
"""
    print(status_bar)

def prompt_choice(options):
    """Prompts the player with multiple-choice options and validates input."""
    for i, option in enumerate(options, 1):
        print(f"  {Colors.BOLD}{Colors.CYAN}{i}.{Colors.RESET} {option}")
    print()
    
    while True:
        try:
            choice = input(f"{Colors.BOLD}{Colors.YELLOW}Enter your choice (1-{len(options)}): {Colors.RESET}").strip()
            if choice.lower() == 'save':
                return 'save'
            if choice.lower() == 'quit':
                return 'quit'
            
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                return idx
            else:
                print(f"{Colors.RED}Invalid option. Please choose between 1 and {len(options)}.{Colors.RESET}")
        except ValueError:
            print(f"{Colors.RED}Please enter a valid number or 'save'/'quit'.{Colors.RESET}")

def puzzle_math_sequence():
    """Generates a number sequence puzzle."""
    type_print("\n>>> S.A.M. Mainframe Challenge: Sequence Reconstruction <<<", color=Colors.HEADER)
    # Fibonacci sequence or quadratic
    seq_type = random.choice(["fib", "square", "diff"])
    if seq_type == "fib":
        start = random.randint(1, 10)
        a, b = start, start + random.randint(1, 5)
        sequence = [a, b]
        for _ in range(4):
            sequence.append(sequence[-1] + sequence[-2])
        missing_idx = 4
        correct_answer = sequence[missing_idx]
        sequence[missing_idx] = "?"
        prompt_text = f"Find the missing number in the sequence: {', '.join(map(str, sequence))}"
    elif seq_type == "square":
        start = random.randint(2, 6)
        sequence = [i*i for i in range(start, start + 6)]
        missing_idx = 3
        correct_answer = sequence[missing_idx]
        sequence[missing_idx] = "?"
        prompt_text = f"Find the missing number in the sequence: {', '.join(map(str, sequence))}"
    else:
        start = random.randint(10, 50)
        step = random.randint(3, 8)
        sequence = [start + i*step for i in range(6)]
        missing_idx = 4
        correct_answer = sequence[missing_idx]
        sequence[missing_idx] = "?"
        prompt_text = f"Find the missing number in the sequence: {', '.join(map(str, sequence))}"

    type_print(prompt_text, color=Colors.CYAN)
    
    attempts = 3
    while attempts > 0:
        ans = input(f"{Colors.BOLD}{Colors.YELLOW}[Attempts left: {attempts}] Enter answer: {Colors.RESET}").strip()
        if ans == str(correct_answer):
            type_print("ACCESS GRANTED. Sequence logic verified.", color=Colors.GREEN)
            return True
        else:
            attempts -= 1
            if attempts > 0:
                type_print("ACCESS DENIED. Incorrect sequence value. Recalibrating logic...", color=Colors.RED)
    return False

def puzzle_prime_factor():
    """Generates a prime factor puzzle."""
    type_print("\n>>> S.A.M. Mainframe Challenge: Prime Deconstruction <<<", color=Colors.HEADER)
    primes = [2, 3, 5, 7, 11]
    p1 = random.choice(primes)
    p2 = random.choice([p for p in primes if p != p1])
    number = p1 * p2
    
    type_print(f"Deconstruct the number {number} into its two prime factors.", color=Colors.CYAN)
    type_print("Enter the smaller prime factor first, followed by the larger prime factor (separated by a space).", color=Colors.CYAN)
    
    attempts = 3
    correct_smaller = min(p1, p2)
    correct_larger = max(p1, p2)
    
    while attempts > 0:
        ans = input(f"{Colors.BOLD}{Colors.YELLOW}[Attempts left: {attempts}] Enter two primes: {Colors.RESET}").strip()
        try:
            parts = list(map(int, ans.split()))
            if len(parts) == 2 and parts[0] == correct_smaller and parts[1] == correct_larger:
                type_print("ACCESS GRANTED. Prime factors validated.", color=Colors.GREEN)
                return True
            else:
                type_print("ACCESS DENIED. Those are not the correct prime factors.", color=Colors.RED)
        except ValueError:
            type_print("Format error. Please enter two integers separated by a space.", color=Colors.RED)
        attempts -= 1
    return False

def puzzle_binary_convert():
    """Generates a binary conversion puzzle."""
    type_print("\n>>> S.A.M. Mainframe Challenge: Binary Translation <<<", color=Colors.HEADER)
    decimal_num = random.randint(10, 63)
    binary_str = bin(decimal_num)[2:]
    
    type_print(f"Translate the following binary code into a base-10 decimal integer: {binary_str}", color=Colors.CYAN)
    
    attempts = 3
    while attempts > 0:
        ans = input(f"{Colors.BOLD}{Colors.YELLOW}[Attempts left: {attempts}] Enter decimal integer: {Colors.RESET}").strip()
        if ans == str(decimal_num):
            type_print("ACCESS GRANTED. Binary compilation complete.", color=Colors.GREEN)
            return True
        else:
            attempts -= 1
            if attempts > 0:
                type_print("ACCESS DENIED. Bit mismatch detected.", color=Colors.RED)
    return False

def puzzle_algebra():
    """Generates a simple algebra puzzle."""
    type_print("\n>>> S.A.M. Mainframe Challenge: Algebraic Balancing <<<", color=Colors.HEADER)
    # ax + b = c
    a = random.randint(2, 8)
    x = random.randint(3, 12)
    b = random.randint(1, 20)
    c = a * x + b
    
    type_print(f"Solve for x in the equation: {a}x + {b} = {c}", color=Colors.CYAN)
    
    attempts = 3
    while attempts > 0:
        ans = input(f"{Colors.BOLD}{Colors.YELLOW}[Attempts left: {attempts}] Enter x: {Colors.RESET}").strip()
        if ans == str(x):
            type_print("ACCESS GRANTED. Equation balanced.", color=Colors.GREEN)
            return True
        else:
            attempts -= 1
            if attempts > 0:
                type_print("ACCESS DENIED. Variable values unbalanced.", color=Colors.RED)
    return False

def main_game():
    clear_screen()
    print_banner()
    
    type_print("Welcome to Quantum Odyssey! Type 'save' at choice prompts to save or 'quit' to exit.")
    time.sleep(1)
    
    # Check for save state
    state = load_game()
    if state:
        type_print(f"Detected a previously saved checkpoint for {Colors.YELLOW}{state.player_name}{Colors.RESET}.", color=Colors.GREEN)
        type_print("Would you like to resume from this checkpoint?", color=Colors.CYAN)
        choice = prompt_choice(["Resume saved game", "Start a new game"])
        if choice == 0:
            type_print("Restoring quantum connection...", color=Colors.GREEN)
            time.sleep(1)
        else:
            state = None
            
    if not state:
        state = GameState()
        type_print("\n--- NEW EXPEDITION INITIALIZED ---", color=Colors.YELLOW)
        name = ""
        while not name:
            name = input(f"{Colors.BOLD}{Colors.YELLOW}Identify yourself, Explorer (Enter your name): {Colors.RESET}").strip()
        state.player_name = name
        state.current_sector = "Entryway"
        type_print(f"\nWelcome, {Colors.YELLOW}{state.player_name}{Colors.RESET}. You are an elite cyber-archaeologist.", color=Colors.BLUE)
        type_print("While exploring the decommissioned S.A.M. mainframe, a security grid slammed shut behind you.", color=Colors.BLUE)
        type_print("A voice echoes through the dark chamber:", color=Colors.BLUE)
        type_print('"I am S.A.M., the Sentient Arithmetic Matrix. State of the art... in 1989. You must prove your logical worth to leave."', color=Colors.HEADER)
        input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to begin your escape]{Colors.RESET}")
    
    while True:
        clear_screen()
        print_banner()
        show_status(state)
        
        # Branch based on current sector
        if state.current_sector == "Entryway":
            type_print("You stand in the main digital foyer of S.A.M. The neon blue lines on the walls pulse slowly.", color=Colors.BLUE)
            type_print("Before you are two security doors. Above the left is an addition symbol '+'. Above the right is a multiplication symbol '*'.", color=Colors.BLUE)
            type_print("Where do you go?", color=Colors.CYAN)
            
            choice = prompt_choice([
                "Enter the Additive Corridor (Left Door)",
                "Enter the Multiplicative Atrium (Right Door)",
                "Examine the terminal near the entrance"
            ])
            
            if choice == 'save':
                save_game(state)
                input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to continue]{Colors.RESET}")
                continue
            elif choice == 'quit':
                type_print("Exiting game. Your progress is not saved unless you selected save. Goodbye!", color=Colors.YELLOW)
                sys.exit(0)
            elif choice == 0:
                type_print("\nYou enter the Additive Corridor. The floor hums. Suddenly, a steel gate drops behind you!", color=Colors.RED)
                state.current_sector = "Additive Corridor"
            elif choice == 1:
                type_print("\nYou slide into the Multiplicative Atrium. Mirrors line the walls, reflecting laser beams.", color=Colors.RED)
                state.current_sector = "Multiplicative Atrium"
            elif choice == 2:
                type_print("\nYou dust off a keyboard. An old text log displays:", color=Colors.GREEN)
                type_print("'LOG #42: S.A.M. is obsessed with base conversions and sequences. Keep a notepad handy. Also, found a Quantum Battery here!'", color=Colors.GREEN)
                if "Quantum Battery" not in state.inventory:
                    state.inventory.append("Quantum Battery")
                    type_print("[Added 'Quantum Battery' to your inventory.]", color=Colors.YELLOW)
                else:
                    type_print("[Nothing else of value here.]", color=Colors.YELLOW)
                input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to continue]{Colors.RESET}")
                
        elif state.current_sector == "Additive Corridor":
            type_print("The corridor is narrow. S.A.M.'s voice resonates through hidden speakers:", color=Colors.BLUE)
            type_print('"To pass, you must balance my scales. Here is an algebra query for your organic brain."', color=Colors.HEADER)
            
            success = puzzle_algebra()
            if success:
                type_print("\nA secret compartment pops open in the wall. Inside, you find a 'Decryption Key'!", color=Colors.GREEN)
                state.inventory.append("Decryption Key")
                state.puzzles_solved += 1
                state.score += 100
                type_print("\nThe corridor leads to the 'Central Mainframe Core'. You step forward.", color=Colors.BLUE)
                state.current_sector = "Mainframe Core"
            else:
                type_print("\nThe security grid releases a minor electrical shock! You lose 20 HP.", color=Colors.RED)
                state.health -= 20
                if state.health <= 0:
                    game_over(state)
                    break
                type_print("The gate behind you unlocks momentarily. You scramble back to the Entryway.", color=Colors.YELLOW)
                state.current_sector = "Entryway"
            input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to continue]{Colors.RESET}")
            
        elif state.current_sector == "Multiplicative Atrium":
            type_print("In the center of the atrium, a floating prism projects numbers onto the ceiling.", color=Colors.BLUE)
            type_print('"Ah, the multiplier path," S.A.M. purrs. "Let\'s see how you handle prime components."', color=Colors.HEADER)
            
            success = puzzle_prime_factor()
            if success:
                type_print("\nThe laser grid shuts off. You find a 'Hyper-Conductor' lying in the console!", color=Colors.GREEN)
                state.inventory.append("Hyper-Conductor")
                state.puzzles_solved += 1
                state.score += 150
                type_print("\nWith the laser grid down, you can pass through the security door into the 'Mainframe Core'.", color=Colors.BLUE)
                state.current_sector = "Mainframe Core"
            else:
                type_print("\nThe lasers flare up! You take 25 damage.", color=Colors.RED)
                state.health -= 25
                if state.health <= 0:
                    game_over(state)
                    break
                type_print("You retreat back to the Entryway to safety.", color=Colors.YELLOW)
                state.current_sector = "Entryway"
            input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to continue]{Colors.RESET}")

        elif state.current_sector == "Mainframe Core":
            type_print("You have reached the beating heart of S.A.M. Glowing servers tower around you.", color=Colors.BLUE)
            type_print("To escape the facility entirely, you must access the escape hatch terminal, but it requires two puzzles solved or special items.", color=Colors.BLUE)
            
            options = [
                "Attempt the Sequence Puzzle to unlock the terminal",
                "Attempt the Binary Puzzle to unlock the terminal",
            ]
            if "Quantum Battery" in state.inventory and "Hyper-Conductor" in state.inventory:
                options.append("Use Quantum Battery & Hyper-Conductor to bypass terminal")
            if "Decryption Key" in state.inventory:
                options.append("Use Decryption Key to skip one security layer")
                
            choice = prompt_choice(options)
            
            if choice == 'save':
                save_game(state)
                input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to continue]{Colors.RESET}")
                continue
            elif choice == 'quit':
                type_print("Exiting game. Goodbye!", color=Colors.YELLOW)
                sys.exit(0)
            
            selected_option = options[choice]
            
            if "Sequence" in selected_option:
                if puzzle_math_sequence():
                    state.puzzles_solved += 1
                    state.score += 200
                    if state.puzzles_solved >= 2:
                        win_game(state)
                        break
                    else:
                        type_print(f"Security level reduced. You need {2 - state.puzzles_solved} more override(s).", color=Colors.YELLOW)
                else:
                    type_print("Incorrect sequence response. The core vents hot coolant! -30 HP.", color=Colors.RED)
                    state.health -= 30
                    if state.health <= 0:
                        game_over(state)
                        break
                input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to continue]{Colors.RESET}")
                
            elif "Binary" in selected_option:
                if puzzle_binary_convert():
                    state.puzzles_solved += 1
                    state.score += 200
                    if state.puzzles_solved >= 2:
                        win_game(state)
                        break
                    else:
                        type_print(f"Security level reduced. You need {2 - state.puzzles_solved} more override(s).", color=Colors.YELLOW)
                else:
                    type_print("Binary checksum failed. Security turrets fire static darts! -30 HP.", color=Colors.RED)
                    state.health -= 30
                    if state.health <= 0:
                        game_over(state)
                        break
                input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to continue]{Colors.RESET}")
                
            elif "bypass" in selected_option:
                type_print("\nYou slot the Hyper-Conductor into the battery terminal and trigger a power surge!", color=Colors.GREEN)
                type_print("S.A.M.'s control systems freeze under the massive voltage spike.", color=Colors.GREEN)
                type_print('"CRITICAL OVERLOAD... SHUTTING DOWN SECURITY...", S.A.M. stutters.', color=Colors.HEADER)
                state.score += 300
                win_game(state)
                break
                
            elif "Decryption Key" in selected_option:
                type_print("\nYou insert the Decryption Key into the floppy drive.", color=Colors.GREEN)
                type_print("A security layer is bypassed instantly!", color=Colors.GREEN)
                state.inventory.remove("Decryption Key")
                state.puzzles_solved += 1
                state.score += 100
                if state.puzzles_solved >= 2:
                    win_game(state)
                    break
                else:
                    type_print(f"Security level reduced. You need {2 - state.puzzles_solved} more override(s).", color=Colors.YELLOW)
                input(f"\n{Colors.BOLD}{Colors.GREEN}[Press ENTER to continue]{Colors.RESET}")

def game_over(state):
    clear_screen()
    print_banner()
    type_print("\n========================================================================", color=Colors.RED)
    type_print("                           GAME OVER", color=Colors.RED + Colors.BOLD)
    type_print("========================================================================", color=Colors.RED)
    type_print(f"\n{state.player_name}'s digital signature has been permanently archived by S.A.M.", color=Colors.BLUE)
    type_print(f"Puzzles solved: {state.puzzles_solved}", color=Colors.CYAN)
    type_print(f"Final Score: {state.score}", color=Colors.YELLOW)
    type_print("\nBetter luck next time, Explorer.", color=Colors.GREEN)
    
    # Remove save file on game over
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)

def win_game(state):
    clear_screen()
    print_banner()
    type_print("\n========================================================================", color=Colors.GREEN)
    type_print("                       CONGRATULATIONS!", color=Colors.GREEN + Colors.BOLD)
    type_print("========================================================================", color=Colors.GREEN)
    type_print(f"\nExcellent work, {state.player_name}! You successfully bypassed S.A.M.'s security system.", color=Colors.BLUE)
    type_print("The heavy steel exit doors slide open, bathing you in beautiful, real-world sunlight.", color=Colors.GREEN)
    type_print(f"\nFinal Stats:", color=Colors.HEADER)
    type_print(f"  - Health remaining: {state.health}%", color=Colors.CYAN)
    type_print(f"  - Puzzles solved: {state.puzzles_solved}", color=Colors.CYAN)
    type_print(f"  - Final Score: {state.score}", color=Colors.YELLOW)
    type_print("\nYou are a master cyber-archaeologist!", color=Colors.GREEN + Colors.BOLD)
    
    # Remove save file on victory
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)

if __name__ == "__main__":
    try:
        main_game()
    except KeyboardInterrupt:
        type_print("\n\nSession terminated. Goodbye!", color=Colors.RED)
        sys.exit(0)
