"""
ai_engine.py — Gemini AI Core Integration for Quantum Odyssey
============================================================
Handles connection, configuration, query packaging, and dynamic content
generation using Google's Gemini API (configurable model).
Uses urllib.request to preserve zero-dependency design.
"""

import os
import json
import urllib.request
import urllib.error
from engine.display import Colors, fast_print, type_print
from engine.translation import _load_config, _update_config_key

def get_api_key() -> str:
    """Retrieve API key from env variable or local configuration."""
    env_key = os.environ.get("GEMINI_API_KEY")
    if env_key:
        return env_key.strip()
    return _load_config().get("gemini_api_key", "").strip()


def set_api_key(key: str) -> None:
    """Save API key locally to config.json."""
    _update_config_key("gemini_api_key", key.strip())


def get_model_name() -> str:
    """Retrieve model name from local configuration, defaulting to gemini-1.5-flash."""
    return _load_config().get("gemini_model", "gemini-1.5-flash").strip()


def set_model_name(model: str) -> None:
    """Save model name locally to config.json."""
    _update_config_key("gemini_model", model.strip())



def check_ai_available() -> bool:
    """Verify if AI mode is configured with a key."""
    return len(get_api_key()) > 0

def test_api_connection(api_key: str, model: str = None) -> bool:
    """Perform a simple check to verify if the API key and model work."""
    if not model:
        model = get_model_name()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": "Respond only with the word OK."}]}]
    }
    
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            method='POST'
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            res_data = json.loads(response.read().decode('utf-8'))
            text = res_data['candidates'][0]['content']['parts'][0]['text']
            return "ok" in text.lower()
    except Exception:
        return False

def query_gemini(prompt: str, system_instruction: str = None) -> dict | None:
    """Query Gemini model and return raw JSON dictionary if valid."""
    api_key = get_api_key()
    if not api_key:
        return None
    
    model = get_model_name()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseMimeType": "application/json"
        }
    }
    
    if system_instruction:
        payload["systemInstruction"] = {
            "parts": [{"text": system_instruction}]
        }
        
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            method='POST'
        )
        with urllib.request.urlopen(req, timeout=12) as response:
            res_data = json.loads(response.read().decode('utf-8'))
            candidate = res_data['candidates'][0]['content']['parts'][0]['text']
            return json.loads(candidate.strip())
    except Exception:
        return None

# ─────────────────────────────────────────────────────────────────────
# Dynamic Generators
# ─────────────────────────────────────────────────────────────────────

def generate_ai_story_node(state, custom_theme: str = None) -> dict | None:
    from engine.translation import get_language, get_math_material, get_target_level, get_ai_difficulty
    lang = get_language()
    material = get_math_material()
    grade = get_target_level()
    ai_diff = get_ai_difficulty()
    
    theme_desc = f"themed around '{custom_theme}'" if custom_theme else "in the Arithmos Plains region"
    
    if material == "Mixed":
        topic_desc_en = "any topic (Arithmetic, Pre-Algebra, Algebra, Number Theory, Geometry, Probability & Statistics, Calculus, Trigonometry, Matrix & Linear Algebra, Discrete Mathematics)"
        topic_desc_id = "topik apa saja secara acak (Aritmatika, Pra-Aljabar, Aljabar, Teori Bilangan, Geometri, Probabilitas & Statistika, Kalkulus, Trigonometri, Matriks & Aljabar Linear, Matematika Diskrit)"
    else:
        topic_desc_en = material
        topic_desc_id = material
    
    if lang == 'id':
        system_instruction = (
            "Anda adalah Game Master dari 'Quantum Odyssey', sebuah RPG edukasi matematika untuk siswa sekolah dasar hingga universitas.\n"
            "Hasilkan cuplikan cerita petualangan dan tantangan matematika yang relevan.\n"
            "Anda WAJIB membalas HANYA dengan objek JSON (tanpa blok kode markdown). Struktur kunci JSON harus tetap dalam Bahasa Inggris:\n"
            "{\n"
            "  \"narrative\": \"Deskripsi detail tentang latar suasana, lingkungan, atau peristiwa (2-3 kalimat dalam Bahasa Indonesia).\",\n"
            "  \"speaker\": \"Nama karakter yang berbicara (e.g. Figaro, Sera, atau musuh dalam Bahasa Indonesia).\",\n"
            "  \"dialogue\": \"Kalimat dialog yang diucapkan karakter (1-2 kalimat dalam Bahasa Indonesia).\",\n"
            "  \"question\": \"Pertanyaan tantangan matematika yang jelas dan sesuai topik (dalam Bahasa Indonesia).\",\n"
            "  \"answer\": \"Jawaban numerik atau jawaban singkat (e.g. '12' atau 'ya').\",\n"
            "  \"hint\": \"Petunjuk langkah awal untuk menyelesaikan tantangan tersebut (dalam Bahasa Indonesia).\",\n"
            "  \"explanation\": \"Langkah-langkah penjelasan solusi matematika secara detail (dalam Bahasa Indonesia).\"\n"
            "}"
        )
        prompt = (
            f"Hasilkan adegan petualangan dengan tema '{theme_desc}'.\n"
            f"Nama Pemain: {state.player_name}\n"
            f"Level Pemain: {state.level}\n"
            f"Parameter Matematika Pendidikan:\n"
            f"- Target Siswa: Tingkat sekolah/pendidikan '{grade}' (e.g. SD, SMP, SMA, Universitas).\n"
            f"- Topik/Materi Pelajaran: '{topic_desc_id}'.\n"
            f"- Tingkat Kesulitan Soal: '{ai_diff}' (e.g. beginner, intermediate, advanced, expert, master, olympiad/insane).\n"
            f"- Pastikan tingkat kesulitan matematika dan cakupan angka sesuai untuk kriteria tersebut."
        )
    else:
        system_instruction = (
            "You are the Game Master of 'Quantum Odyssey', an educational RPG for elementary to university students.\n"
            "Generate a story progression scene and a corresponding math challenge.\n"
            "You MUST respond ONLY with a JSON object. Do not include markdown code blocks. Structure:\n"
            "{\n"
            "  \"narrative\": \"Description of the scene, environment, or event (2-3 sentences).\",\n"
            "  \"speaker\": \"Name of the character speaking (e.g. Figaro, Sera, a merchant, or an enemy).\",\n"
            "  \"dialogue\": \"Line of dialogue spoken by the character (1-2 sentences).\",\n"
            "  \"question\": \"A clear, level-appropriate math word problem related to the narrative.\",\n"
            "  \"answer\": \"The numerical or single-word correct answer (e.g. '12' or 'yes').\",\n"
            "  \"hint\": \"A helpful tip or method to solve it.\",\n"
            "  \"explanation\": \"A short explanation of the math solution.\"\n"
            "}"
        )
        prompt = (
            f"Generate a scene {theme_desc}.\n"
            f"Player Name: {state.player_name}\n"
            f"Player Level: {state.level}\n"
            f"Math difficulty parameters:\n"
            f"- Target student level: {grade}.\n"
            f"- Math Material/Topic: {topic_desc_en}.\n"
            f"- Math Difficulty: {ai_diff} (choices: beginner, intermediate, advanced, expert, master, olympiad/insane).\n"
            f"- Keep the numbers age-appropriate based on difficulty '{ai_diff}' and level '{grade}'."
        )
    
    return query_gemini(prompt, system_instruction)

def generate_ai_puzzle(category: str, difficulty: str, level: int) -> dict | None:
    from engine.translation import get_language, get_target_level, get_ai_difficulty, get_math_material
    lang = get_language()
    grade = get_target_level()
    ai_diff = get_ai_difficulty()
    material = get_math_material()
    
    if category == 'Mixed' or category == 'arithmetic':
        category = material

    if category == 'Mixed':
        topic_desc_en = "any topic (Arithmetic, Pre-Algebra, Algebra, Number Theory, Geometry, Probability & Statistics, Calculus, Trigonometry, Matrix & Linear Algebra, Discrete Mathematics)"
        topic_desc_id = "topik apa saja secara acak (Aritmatika, Pra-Aljabar, Aljabar, Teori Bilangan, Geometri, Probabilitas & Statistika, Kalkulus, Trigonometri, Matriks & Aljabar Linear, Matematika Diskrit)"
    else:
        topic_desc_en = category
        topic_desc_id = category
    
    if lang == 'id':
        system_instruction = (
            "Anda adalah penghasil teka-teki matematika. Hasilkan tantangan matematika yang sesuai kategori dan kesulitan.\n"
            "Anda WAJIB membalas HANYA dengan objek JSON (tanpa blok kode markdown). Struktur kunci JSON harus tetap dalam Bahasa Inggris:\n"
            "{\n"
            "  \"question\": \"Teks pertanyaan teka-teki (dalam Bahasa Indonesia, bisa aljabar, teori bilangan, pola, dll).\",\n"
            "  \"answer\": \"Jawaban yang tepat (angka atau kata sederhana dalam Bahasa Indonesia).\",\n"
            "  \"hint\": \"Petunjuk untuk mendekati pemecahan teka-teki (dalam Bahasa Indonesia).\",\n"
            "  \"explanation\": \"Penjelasan langkah-demi-langkah dari solusi matematika tersebut (dalam Bahasa Indonesia).\"\n"
            "}"
        )
        prompt = (
            f"Hasilkan teka-teki matematika kategori '{topic_desc_id}' dengan kesulitan '{ai_diff}' yang cocok untuk level pemain {level}.\n"
            f"Gunakan kerangka kreatif (e.g. portal sihir, fiksi ilmiah, kode kuno).\n"
            f"Tingkat pendidikan target: {grade}."
        )
    else:
        system_instruction = (
            "You are a math puzzle matrix. Generate a math challenge matching the specified category and difficulty.\n"
            "You MUST respond ONLY with a JSON object. Structure:\n"
            "{\n"
            "  \"question\": \"The puzzle question text (can be algebraic, number theory, sequence or word problem).\",\n"
            "  \"answer\": \"The exact answer as a string (keep it simple, e.g. a number or space-separated numbers).\",\n"
            "  \"hint\": \"A hint on how to approach the puzzle.\",\n"
            "  \"explanation\": \"Step by step math breakdown.\"\n"
            "}"
        )
        prompt = (
            f"Generate a puzzle of type '{topic_desc_en}' with difficulty '{ai_diff}' suited for a level {level} player.\n"
            f"Use engaging, creative framing (e.g. sci-fi, archaeology, magic portal codes).\n"
            f"Target grade level: {grade}."
        )
    
    return query_gemini(prompt, system_instruction)

def generate_boss_taunt(state, boss_name: str, phase: int) -> dict | None:
    from engine.translation import get_language
    lang = get_language()
    
    if lang == 'id':
        system_instruction = (
            "Anda adalah bos dramatis dan humoris dalam sebuah game matematika. Tulis dialog ejekan singkat kepada pemain.\n"
            "Anda WAJIB membalas HANYA dengan objek JSON. Struktur:\n"
            "{\n"
            "  \"taunt\": \"Teks ejekan bos dalam Bahasa Indonesia (1-2 kalimat).\"\n"
            "}"
        )
        prompt = (
            f"Nama Bos: {boss_name}. Fase pertarungan: {phase}/3.\n"
            f"Nama Pemain: {state.player_name}. Level: {state.level}. HP Saat Ini: {state.hp}/{state.max_hp}.\n"
            f"Akurasi: {state.accuracy_percent():.1f}%."
        )
    else:
        system_instruction = (
            "You are a dramatic, humorous boss in a math game. Write dialogue mock-taunting the player.\n"
            "You MUST respond ONLY with a JSON object. Structure:\n"
            "{\n"
            "  \"taunt\": \"The boss dialogue text.\"\n"
            "}"
        )
        prompt = (
            f"Boss Name: {boss_name}. Phase of battle: {phase}/3.\n"
            f"Player Name: {state.player_name}. Level: {state.level}. Current Health: {state.hp}/{state.max_hp}.\n"
            f"Puzzles solved so far: {state.puzzles_solved}. Accuracy: {state.accuracy_percent():.1f}%."
        )
    
    return query_gemini(prompt, system_instruction)

# ─────────────────────────────────────────────────────────────────────
# UI Configuration Menu
# ─────────────────────────────────────────────────────────────────────

def configure_ai_menu() -> None:
    """Interactive CLI menu to configure Gemini API Key and Model Name."""
    from engine.translation import (
        get_language, set_language, get_math_material, set_math_material,
        get_target_level, set_target_level, get_ai_difficulty, set_ai_difficulty, tr
    )
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        fast_print(f"{Colors.YELLOW}{Colors.BOLD}")
        fast_print(f"  ╔══════════════════════════════════════════════════════╗")
        fast_print(f"  ║        {tr('GEMINI AI CONFIGURATION').center(46)}║")
        fast_print(f"  ╚══════════════════════════════════════════════════════╝")
        fast_print(f"{Colors.RESET}")
        
        current_key = get_api_key()
        current_model = get_model_name()
        masked_key = f"{current_key[:6]}...{current_key[-4:]}" if len(current_key) > 10 else f"({tr('(not set)')})"
        
        current_lang = get_language()
        current_material = get_math_material()
        current_grade = get_target_level()
        current_diff = get_ai_difficulty()
        lang_str = "Bahasa Indonesia 🇮🇩" if current_lang == 'id' else "English 🇬🇧"
        
        fast_print(f"  {tr('Current Status:')} {'🟢 ' + tr('AI ENABLED') if current_key else '🔴 ' + tr('OFFLINE / LOCAL MODE')}")
        fast_print(f"  {tr('Saved API Key:')}  {masked_key}")
        fast_print(f"  {tr('Active Model:')}   {Colors.CYAN}{current_model}{Colors.RESET}")
        fast_print(f"  {tr('Active Language:')} {Colors.CYAN}{lang_str}{Colors.RESET}")
        fast_print(f"  {tr('Set Math Material')}:     {Colors.CYAN}{tr(current_material)}{Colors.RESET}")
        fast_print(f"  {tr('Set Grade Level')}:    {Colors.CYAN}{tr(current_grade)}{Colors.RESET}")
        fast_print(f"  {tr('Set Math Difficulty')}:   {Colors.CYAN}{tr(current_diff)}{Colors.RESET}\n")
        
        options = [
            "🔑 Update / Set API Key",
            "⚙️  Change active Model",
            "🌐 Toggle Language",
            "📚 Set Math Material",
            "🎓 Set Grade Level",
            "🔥 Set Math Difficulty",
            "⚡ Test Connection",
            "🔴 Clear API Key (Disable AI)",
            "🔙 Back to Main Menu"
        ]
        
        # Translate option labels
        options = [tr(opt) for opt in options]
        
        from engine.input_handler import prompt_choice, prompt_text, press_enter_to_continue
        choice = prompt_choice(options, title=tr("Configure AI Mode"))
        
        if choice == 0:
            fast_print(f"\n  {tr('Enter your Gemini API Key from Google AI Studio:')}")
            key = prompt_text(f"  {tr('API Key')}").strip()
            if key:
                fast_print(f"\n  {tr('Testing connection...')}")
                if test_api_connection(key, current_model):
                    set_api_key(key)
                    fast_print(f"\n  {Colors.GREEN}{tr('Success! API connection verified and key saved.')}{Colors.RESET}")
                else:
                    fast_print(f"\n  {Colors.RED}{tr('Warning: Connection test failed. Invalid key, wrong model, or no internet.')}{Colors.RESET}")
                    if prompt_text(f"  {tr('Save key anyway? (y/n)')}").strip().lower().startswith('y'):
                        set_api_key(key)
                        fast_print(f"\n  {Colors.GREEN}{tr('Key saved.')}{Colors.RESET}")
                press_enter_to_continue()
        elif choice == 1:
            fast_print(f"\n  {tr('Enter the model name (current:')} {current_model}):")
            fast_print("  Recommended: 'gemini-1.5-flash', 'gemini-2.5-flash', 'gemini-2.0-flash'")
            model_input = prompt_text(f"  {tr('Model Name')}").strip()
            if model_input:
                set_model_name(model_input)
                fast_print(f"\n  {Colors.GREEN}{tr('Active model updated to')} '{model_input}'.{Colors.RESET}")
                if current_key:
                    fast_print(f"  {tr('Testing connection with new model...')}")
                    if test_api_connection(current_key, model_input):
                        fast_print(f"  {Colors.GREEN}{tr('Connection successful!')}{Colors.RESET}")
                    else:
                        fast_print(f"  {Colors.RED}{tr('Connection failed. The model name may be incorrect or unavailable for your key.')}{Colors.RESET}")
                press_enter_to_continue()
        elif choice == 2:
            new_lang = 'en' if current_lang == 'id' else 'id'
            set_language(new_lang)
            msg = "Language updated to English." if new_lang == 'en' else "Language updated to Indonesian."
            fast_print(f"\n  {Colors.GREEN}{tr(msg)}{Colors.RESET}")
            press_enter_to_continue()
        elif choice == 3:
            materials = [
                "Arithmetic", "Pre-Algebra", "Algebra", "Number Theory", "Geometry",
                "Probability & Statistics", "Calculus", "Trigonometry",
                "Matrix & Linear Algebra", "Discrete Mathematics", "Mixed"
            ]
            translated_materials = [tr(m) for m in materials]
            m_choice = prompt_choice(translated_materials, title=tr("Select Math Material"))
            if isinstance(m_choice, int):
                set_math_material(materials[m_choice])
                fast_print(f"\n  {Colors.GREEN}{tr('Math material updated to')} {tr(materials[m_choice])}.{Colors.RESET}")
                press_enter_to_continue()
        elif choice == 4:
            levels = ["Elementary School", "Middle School", "High School", "University/Olympiad"]
            translated_levels = [tr(l) for l in levels]
            l_choice = prompt_choice(translated_levels, title=tr("Select Grade Level"))
            if isinstance(l_choice, int):
                set_target_level(levels[l_choice])
                fast_print(f"\n  {Colors.GREEN}{tr('Grade level updated to')} {tr(levels[l_choice])}.{Colors.RESET}")
                press_enter_to_continue()
        elif choice == 5:
            difficulties = ["beginner", "intermediate", "advanced", "expert", "master", "olympiad/insane"]
            translated_diffs = [tr(d) for d in difficulties]
            d_choice = prompt_choice(translated_diffs, title=tr("Select Math Difficulty"))
            if isinstance(d_choice, int):
                set_ai_difficulty(difficulties[d_choice])
                fast_print(f"\n  {Colors.GREEN}{tr('Math difficulty updated to')} {tr(difficulties[d_choice])}.{Colors.RESET}")
                press_enter_to_continue()
        elif choice == 6:
            if not current_key:
                fast_print(f"\n  {Colors.RED}{tr('Please set an API Key first.')}{Colors.RESET}")
            else:
                fast_print(f"\n  {tr('Testing connection...')}")
                if test_api_connection(current_key, current_model):
                    fast_print(f"\n  {Colors.GREEN}{tr('Connection OK!')} {current_model} {tr('is ready.')}{Colors.RESET}")
                else:
                    fast_print(f"\n  {Colors.RED}{tr('Connection failed. Check your internet connection, API Key, or Model Name.')}{Colors.RESET}")
            press_enter_to_continue()
        elif choice == 7:
            set_api_key("")
            fast_print(f"\n  {Colors.YELLOW}{tr('API Key cleared. Reverted to offline local mode.')}{Colors.RESET}")
            press_enter_to_continue()
        else:
            break
