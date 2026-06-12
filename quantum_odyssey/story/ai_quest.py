"""
story/ai_quest.py — Limitless AI Quest Mode for Quantum Odyssey
==============================================================
Orchestrates the dynamic storytelling mode where Gemini AI generates
limitless custom adventures and math puzzles based on user-defined themes.
When AI is unavailable, falls back to the built-in offline narrative engine.
"""

import json
import random
from engine.display import (
    Colors, type_print, fast_print, print_separator, clear_screen,
    dramatic_pause, print_status_bar, print_game_over, print_dialogue,
)
from engine.input_handler import (
    prompt_choice, prompt_answer, press_enter_to_continue,
    prompt_text, normalize_and_check_answer,
)
from engine.game_state import save_game
from engine.ai_engine import check_ai_available, query_gemini
from engine.translation import (
    tr, get_language, get_math_material, get_target_level, get_ai_difficulty,
)
from engine.scene_art import (
    animate_scene, get_scene, get_weather, infer_scene_from_theme,
    infer_weather_from_scene, get_room_banner,
)
from story.offline_narrative import OfflineNarrativeEngine
from puzzles.puzzle_factory import generate_puzzle

def run_ai_quest(state) -> None:
    """Run an interactive, AI-generated infinite math adventure loop."""
    if not check_ai_available():
        clear_screen()
        print_separator('═', 60, Colors.RED)
        fast_print(f"  {Colors.BOLD}{Colors.RED}{tr('🤖 GEMINI AI IS NOT CONFIGURED')}{Colors.RESET}")
        print_separator('═', 60, Colors.RED)
        fast_print("\n  " + tr('AI Infinite Quest requires a Google Gemini API Key.'))
        fast_print("  " + tr("Please select 'Configure Gemini AI' in the main menu to set it up."))
        fast_print("\n  " + tr('You can get a free key from Google AI Studio (aistudio.google.com).'))
        fast_print("")
        press_enter_to_continue()
        return

    clear_screen()
    print_separator('═', 60, Colors.CYAN)
    fast_print(f"  {Colors.BOLD}{Colors.CYAN}{tr('DYNAMIC AI INFINITE QUEST')}{Colors.RESET}")
    print_separator('═', 60, Colors.CYAN)
    fast_print("\n  " + tr('Describe the theme of your adventure! Examples:'))
    fast_print("  " + tr("- 'A starship escaping a black hole'"))
    fast_print("  " + tr("- 'A wizard climbing a tower of elemental dragons'"))
    fast_print("  " + tr("- 'A cyber-hacker infiltrating a neon megacorp vault'"))
    fast_print("")
    
    theme = ""
    while not theme:
        theme = prompt_text("  " + tr('Enter your custom adventure theme:') + " ").strip()
        if len(theme) < 4:
            fast_print(f"  {Colors.RED}" + tr('Theme description must be at least 4 characters long.') + f"{Colors.RESET}")
            theme = ""
            
    # Setup quest session state
    room_count = 1
    story_history = []  # Maintain conversation flow

    # Infer and build the scene for this theme
    scene_key = infer_scene_from_theme(theme)
    weather_key = infer_weather_from_scene(scene_key)
    offline_engine = OfflineNarrativeEngine(theme)
    clear_screen()
    fast_print(f"\n  {Colors.CYAN}{tr('Generating initial scene for theme:')} '{theme}'...{Colors.RESET}")
    fast_print(f"  ({tr('Connecting to Gemini AI matrix...')})\n")
    
    lang = get_language()
    material = get_math_material()
    grade = get_target_level()
    ai_diff = get_ai_difficulty()

    if material == "Mixed":
        topic_desc_en = "any topic (Arithmetic, Pre-Algebra, Algebra, Number Theory, Geometry, Probability & Statistics, Calculus, Trigonometry, Matrix & Linear Algebra, Discrete Mathematics)"
        topic_desc_id = "topik apa saja secara acak (Aritmatika, Pra-Aljabar, Aljabar, Teori Bilangan, Geometri, Probabilitas & Statistika, Kalkulus, Trigonometri, Matriks & Aljabar Linear, Matematika Diskrit)"
    else:
        topic_desc_en = material
        topic_desc_id = material

    if lang == 'id':
        system_prompt = (
            "Anda adalah Game Master dari 'Quantum Odyssey', RPG edukasi matematika untuk siswa.\n"
            "Hasilkan cerita perkembangan ruang/lantai dan tantangan matematika yang sesuai.\n"
            "Anda WAJIB merespon HANYA dengan objek JSON (tanpa blok kode markdown). Struktur kunci JSON harus tetap dalam Bahasa Inggris:\n"
            "{\n"
            "  \"narrative\": \"Deskripsi detail tentang latar suasana, lingkungan, atau peristiwa (2-3 kalimat dalam Bahasa Indonesia).\",\n"
            "  \"speaker\": \"Nama NPC atau karakter (e.g. AI hologram, pendamping, bandit dalam Bahasa Indonesia).\",\n"
            "  \"dialogue\": \"Kalimat dialog yang diucapkan karakter (1-2 kalimat dalam Bahasa Indonesia).\",\n"
            "  \"question\": \"Pertanyaan tantangan matematika yang jelas dan sesuai situasi (dalam Bahasa Indonesia).\",\n"
            "  \"answer\": \"Jawaban numerik atau jawaban singkat (e.g. '12' atau 'ya').\",\n"
            "  \"hint\": \"Petunjuk langkah awal untuk menyelesaikan tantangan tersebut (dalam Bahasa Indonesia).\",\n"
            "  \"explanation\": \"Langkah-langkah penjelasan solusi matematika secara detail (dalam Bahasa Indonesia).\",\n"
            "  \"choices\": [\n"
            "    \"Opsi Aksi Pilihan 1 (dalam Bahasa Indonesia)\",\n"
            "    \"Opsi Aksi Pilihan 2 (dalam Bahasa Indonesia)\",\n"
            "    \"Opsi Aksi Pilihan 3 (dalam Bahasa Indonesia)\"\n"
            "  ]\n"
            "}"
        )
        current_prompt = (
            f"Mulai petualangan baru. Tema: '{theme}'.\n"
            f"Nama Pemain: {state.player_name}. Level: {state.level}.\n"
            f"Parameter Matematika Pendidikan:\n"
            f"- Tingkat Pendidikan Target: {grade}.\n"
            f"- Topik/Materi Pelajaran: {topic_desc_id}.\n"
            f"- Tingkat Kesulitan Soal: {ai_diff}.\n"
            f"- Pastikan tingkat kesulitan matematika dan cakupan angka sesuai untuk kriteria tersebut.\n"
            f"Hasilkan Ruang {room_count}."
        )
    else:
        system_prompt = (
            "You are the Game Master of 'Quantum Odyssey', an educational RPG for students.\n"
            "Generate a story progression room/node and a corresponding math challenge.\n"
            "You MUST respond ONLY with a JSON object. Do not include markdown code blocks. Structure:\n"
            "{\n"
            "  \"narrative\": \"Description of the scene, environment, or event (2-3 sentences).\",\n"
            "  \"speaker\": \"Name of the NPC or character (e.g. holographic AI, helper sprite, bandit).\",\n"
            "  \"dialogue\": \"Line of dialogue spoken by that character (1-2 sentences).\",\n"
            "  \"question\": \"A clear, level-appropriate math word problem related to the current situation.\",\n"
            "  \"answer\": \"The numerical or single-word correct answer (e.g. '12' or 'yes').\",\n"
            "  \"hint\": \"A helpful tip or method to solve it.\",\n"
            "  \"explanation\": \"A short explanation of the math solution.\",\n"
            "  \"choices\": [\n"
            "    \"Action Option 1\",\n"
            "    \"Action Option 2\",\n"
            "    \"Action Option 3\"\n"
            "  ]\n"
            "}"
        )
        current_prompt = (
            f"Start a new adventure. Theme: '{theme}'.\n"
            f"Player Name: {state.player_name}. Level: {state.level}.\n"
            f"Math difficulty parameters:\n"
            f"- Target student grade level: {grade}.\n"
            f"- Math Material/Topic: {topic_desc_en}.\n"
            f"- Math Difficulty: {ai_diff}.\n"
            f"- Keep the numbers age-appropriate based on difficulty '{ai_diff}' and level '{grade}'.\n"
            f"Generate Room {room_count}."
        )
    
    while True:
        # Query AI
        node = None
        try:
            # We append the history of player actions to keep story coherent
            full_prompt = current_prompt
            if story_history:
                full_prompt += "\n\nAdventure History (User choices taken):\n" + "\n".join(story_history[-6:])
            
            node = query_gemini(full_prompt, system_prompt)
        except Exception:
            pass
            
        # Fallback offline generator if connection fails — uses rich narrative engine
        if not node:
            local_puzzle = generate_puzzle(state.difficulty)
            node = offline_engine.next_room(local_puzzle, room_count)
            scene_key = offline_engine.scene_key
            
        # Display room UI
        clear_screen()
        print_status_bar(state)

        # Animated scene reveal for this room
        animate_scene(get_weather(weather_key), delay=0.03)
        animate_scene(get_scene(scene_key), delay=0.04)
        fast_print("")

        # Room header banner
        banner = get_room_banner(room_count)
        print_separator('═', 60, Colors.YELLOW)
        fast_print(f"  {Colors.BOLD}{Colors.YELLOW}{banner}{Colors.RESET}")
        fast_print(f"  {Colors.DIM}Theme: {theme}{Colors.RESET}")
        print_separator('═', 60, Colors.YELLOW)
        fast_print("")
        
        # Narrative
        type_print(f"  {node['narrative']}", Colors.WHITE)
        dramatic_pause(0.5)
        
        # Speaker
        print_dialogue(node['speaker'], node['dialogue'], Colors.CYAN)
        
        # Puzzle Challenge
        print_separator('─', 60, Colors.CYAN)
        fast_print(f"  {Colors.BOLD}{Colors.YELLOW}PUZZLE CHALLENGE:{Colors.RESET}")
        fast_print(f"  {node['question']}")
        if node.get('hint'):
            fast_print(f"  {Colors.DIM}(Hint: {node['hint']}){Colors.RESET}")
        print_separator('─', 60, Colors.CYAN)
        fast_print("")
        
        # Answer entry
        ans = prompt_answer("  Your answer: ")
        correct_ans = str(node['answer'])
        
        if normalize_and_check_answer(ans, correct_ans):

            state.record_answer(True)
            fast_print(f"\n  {Colors.GREEN}✅ CORRECT! Level-appropriate logic verified.{Colors.RESET}")
            
            # Central reward logic with combo bonuses
            xp_gained = 50 + int(state.get_skill_bonus('quick_calc') * 5)
            gold_gained = 25 + int(state.get_skill_bonus('quick_calc') * 3)
            
            # Skill tree check and level ups
            leveled, new_lvl = state.add_xp(xp_gained)
            state.add_gold(gold_gained)
            
            # Animate gains
            from engine.display import animate_xp_gain, animate_gold_gain, animate_level_up
            animate_xp_gain(xp_gained)
            animate_gold_gain(gold_gained)
            if leveled:
                animate_level_up(new_lvl, state.title)
                
            fast_print(f"  {Colors.GREEN}Explanation: {node['explanation']}{Colors.RESET}")
            press_enter_to_continue()
        else:
            state.record_answer(False)
            fast_print(f"\n  {Colors.RED}❌ INCORRECT! The correct answer was: {node['answer']}{Colors.RESET}")
            fast_print(f"  {Colors.RED}Explanation: {node['explanation']}{Colors.RESET}")
            
            # Take damage (reduced by Logic Shield)
            damage = 15
            alive = state.take_damage(damage)
            from engine.display import animate_damage
            animate_damage(damage)
            
            if not alive:
                print_game_over()
                press_enter_to_continue()
                return
            press_enter_to_continue()
            
        # Select action choices
        choices = node.get("choices", ["Continue forward", "Explore environment", "Prepare defences"])
        choice_idx = prompt_choice(choices, title="What do you do next?")
        
        if choice_idx == 'save':
            save_game(state)
            press_enter_to_continue()
            continue
        elif choice_idx == 'quit':
            return
        elif choice_idx == 'back':
            # Default fallback action
            selected_choice = choices[0]
        else:
            selected_choice = choices[choice_idx]
            
        # Append action to history
        action_desc = f"Room {room_count} choice: Player selected '{selected_choice}'."
        story_history.append(action_desc)
        
        # Advance
        room_count += 1
        if lang == 'id':
            current_prompt = (
                f"Lanjutkan tema '{theme}'.\n"
                f"Nama Pemain: {state.player_name}. Level: {state.level}.\n"
                f"Parameter Matematika Pendidikan:\n"
                f"- Tingkat Pendidikan Target: {grade}.\n"
                f"- Topik/Materi Pelajaran: {topic_desc_id}.\n"
                f"- Tingkat Kesulitan Soal: {ai_diff}.\n"
                f"Hasilkan Ruang {room_count}. Pemain baru saja memilih aksi: '{selected_choice}'."
            )
        else:
            current_prompt = (
                f"Continue the theme '{theme}'.\n"
                f"Player Name: {state.player_name}. Level: {state.level}.\n"
                f"Math difficulty parameters:\n"
                f"- Target student grade level: {grade}.\n"
                f"- Math Material/Topic: {topic_desc_en}.\n"
                f"- Math Difficulty: {ai_diff}.\n"
                f"Generate Room {room_count}. The player just selected the action: '{selected_choice}'."
            )
        
        # Auto-save after each room success
        save_game(state)
