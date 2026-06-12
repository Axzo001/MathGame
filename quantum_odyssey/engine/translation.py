# Quantum Odyssey Translation Engine
import os
import json

_USER_HOME_CONFIG = os.path.join(os.path.expanduser("~"), ".quantum-odyssey", "config.json")
_LOCAL_REPO_CONFIG = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "saves", "config.json")

if os.path.exists(_LOCAL_REPO_CONFIG):
    CONFIG_PATH = _LOCAL_REPO_CONFIG
else:
    CONFIG_PATH = _USER_HOME_CONFIG



# ─────────────────────────────────────────────────────────────────────
# Config Cache — reads config.json once per session, then caches it.
# Call _invalidate_config_cache() after any write to force a reload.
# ─────────────────────────────────────────────────────────────────────

_config_cache: dict | None = None


def _load_config() -> dict:
    """Return the config dict, using an in-process cache to avoid redundant I/O."""
    global _config_cache
    if _config_cache is not None:
        return _config_cache
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
                _config_cache = json.load(f)
                return _config_cache
        except Exception:
            pass
    _config_cache = {}
    return _config_cache


def _save_config(config: dict) -> None:
    """Write config dict to disk and refresh the in-process cache."""
    global _config_cache
    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    with open(CONFIG_PATH, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4)
    _config_cache = config  # update cache in-place


def _update_config_key(key: str, value) -> None:
    """Helper: load config, set one key, save, and refresh cache."""
    config = dict(_load_config())  # shallow copy so we can mutate safely
    config[key] = value
    _save_config(config)


def _invalidate_config_cache() -> None:
    """Force the next _load_config() call to re-read from disk."""
    global _config_cache
    _config_cache = None


# ─────────────────────────────────────────────────────────────────────
# Public Getters / Setters
# ─────────────────────────────────────────────────────────────────────

def get_language() -> str:
    """Return the configured UI language ('en' or 'id')."""
    return _load_config().get("language", "en").strip()


def set_language(lang: str) -> None:
    """Persist the chosen language and update the cache."""
    _update_config_key("language", lang.strip())


def get_math_material() -> str:
    """Return the configured math topic/material."""
    return _load_config().get("math_material", "Mixed").strip()


def set_math_material(material: str) -> None:
    """Persist the chosen math material and update the cache."""
    _update_config_key("math_material", material.strip())


def get_target_level() -> str:
    """Return the configured target education level."""
    return _load_config().get("target_level", "Elementary School").strip()


def set_target_level(level: str) -> None:
    """Persist the chosen target level and update the cache."""
    _update_config_key("target_level", level.strip())


def get_ai_difficulty() -> str:
    """Return the configured AI math difficulty."""
    return _load_config().get("ai_difficulty", "intermediate").strip()


def set_ai_difficulty(diff: str) -> None:
    """Persist the chosen AI difficulty and update the cache."""
    _update_config_key("ai_difficulty", diff.strip())


# ─────────────────────────────────────────────────────────────────────
# Translation Dictionary  (English → Indonesian)
# ─────────────────────────────────────────────────────────────────────

TRANSLATIONS = {
    "id": {
        # Main Menu & Basic Navigation
        "Main Menu": "Menu Utama",
        "Choose an option": "Pilih salah satu opsi",
        "Select Save Slot / Action": "Pilih Slot Penyimpanan / Aksi",
        "Character Setup": "Pengaturan Karakter",
        "STATUS": "STATUS",
        "CHARACTER CREATED!": "KARAKTER TERCIPTA!",
        "Name:  ": "Nama:  ",
        "Title: ": "Gelar: ",
        "Level: ": "Level: ",
        "HP:    ": "HP:    ",
        "Enter your name: ": "Masukkan nama Anda: ",
        "Name must be at least 2 characters long.": "Nama harus terdiri dari minimal 2 karakter.",
        "Let the odyssey begin!": "Biarkan petualangan dimulai!",
        "Back to Main Menu": "Kembali ke Menu Utama",
        "Import Save Code": "Impor Kode Penyimpanan",
        "Export Save Code": "Ekspor Kode Penyimpanan",
        "Save Game": "Simpan Game",
        "Exit to Main Menu": "Keluar ke Menu Utama",
        "Exit": "Keluar",
        "⚔️  New Game (Slot 1)": "⚔️  Game Baru (Slot 1)",
        "📂  Continue / Load Game": "📂  Lanjutkan / Muat Game",
        "🌌  AI Infinite Quest": "🌌  Petualangan Tak Terbatas AI",
        "⚙️  Settings & Gemini AI": "⚙️  Pengaturan & Gemini AI",
        "🎮  Minigame Arcade (Quick Play)": "🎮  Arkade Game Mini (Main Cepat)",
        "🏆  Achievements & Stats": "🏆  Pencapaian & Statistik",
        "❌  Exit": "❌  Keluar",
        "Thank you for playing Quantum Odyssey! Goodbye.": "Terima kasih telah bermain Quantum Odyssey! Sampai jumpa.",
        "Game loaded successfully!": "Game berhasil dimuat!",
        "Failed to load save in slot ": "Gagal memuat penyimpanan di slot ",
        "Game saved!": "Game disimpan!",
        "Save code successfully decoded! Loading...": "Kode penyimpanan berhasil diterjemahkan! Memuat...",
        "Invalid or corrupt Save Code. Please try again.": "Kode Penyimpanan tidak valid atau rusak. Silakan coba lagi.",
        "Press ENTER to continue": "Tekan ENTER untuk melanjutkan",

        # System & AI Configuration
        "GEMINI AI CONFIGURATION": "KONFIGURASI GEMINI AI & PENGATURAN",
        "Configure AI Mode": "Konfigurasikan Mode AI",
        "Active Model:   ": "Model Aktif:   ",
        "Saved API Key:  ": "Kunci API Tersimpan:  ",
        "Saved API Key:": "Kunci API Tersimpan:",
        "Current Status: ": "Status Saat Ini: ",
        "Active Model:": "Model Aktif:",
        "AI ENABLED": "AI AKTIF",
        "OFFLINE / LOCAL MODE": "OFFLINE / MODE LOKAL",
        "🔑 Update / Set API Key": "🔑 Perbarui / Atur Kunci API",
        "⚙️  Change active Model": "⚙️  Ubah Model Aktif",
        "🌐 Toggle Language": "🌐 Ubah Bahasa",
        "📚 Set Math Material": "📚 Atur Materi Matematika",
        "🎓 Set Grade Level": "🎓 Atur Tingkat Kelas",
        "🔥 Set Math Difficulty": "🔥 Atur Kesulitan Matematika",
        "⚡ Test Connection": "⚡ Uji Koneksi",
        "🔴 Clear API Key (Disable AI)": "🔴 Hapus Kunci API (Nonaktifkan AI)",
        "🔙 Back to Main Menu": "🔙 Kembali ke Menu Utama",
        "Language updated to Indonesian.": "Bahasa diperbarui ke Bahasa Indonesia.",
        "Language updated to English.": "Bahasa diperbarui ke Bahasa Inggris.",
        "Select Language": "Pilih Bahasa",
        "Active Language: ": "Bahasa Aktif: ",
        "Set Math Difficulty": "Atur Kesulitan Matematika AI",
        "Active Difficulty: ": "Tingkat Kesulitan Aktif: ",
        "(not set)": "(belum diatur)",

        # Math Materials / Topics
        "Arithmetic": "Aritmatika",
        "Pre-Algebra": "Pra-Aljabar",
        "Algebra": "Aljabar",
        "Number Theory": "Teori Bilangan",
        "Geometry": "Geometri",
        "Probability & Statistics": "Probabilitas & Statistika",
        "Calculus": "Kalkulus",
        "Trigonometry": "Trigonometri",
        "Matrix & Linear Algebra": "Matriks & Aljabar Linear",
        "Discrete Mathematics": "Matematika Diskrit",
        "Mixed": "Campuran (Semua Topik)",

        # Grade / Education Levels
        "Elementary School": "SD (Sekolah Dasar)",
        "Middle School": "SMP (Sekolah Menengah Pertama)",
        "High School": "SMA (Sekolah Menengah Atas)",
        "University/Olympiad": "Universitas / Olimpiade",

        # Difficulties
        "beginner": "Pemula (Beginner)",
        "intermediate": "Menengah (Intermediate)",
        "advanced": "Lanjutan (Advanced)",
        "expert": "Ahli (Expert)",
        "master": "Guru (Master)",
        "olympiad/insane": "Olimpiade / Ekstrim (Olympiad/Insane)",

        # In-game stats / labels / HUDs
        "INVENTORY": "INVENTARIS",
        "STATS": "STATISTIK",
        "empty": "kosong",
        "Name:": "Nama:",
        "Level:": "Level:",
        "XP:": "XP:",
        "HP:": "HP:",
        "Gold:": "Emas:",
        "Problems Solved:": "Masalah Terpecahkan:",
        "Current Combo:": "Kombo Saat Ini:",
        "Max Combo:": "Kombo Maksimal:",
        "Accuracy:": "Akurasi:",
        "Your HP": "HP Anda",
        "Enemy HP": "HP Musuh",
        "Gold": "Emas",
        "XP": "XP",
        "Level Up!": "Level Naik!",
        "New Title: ": "Gelar Baru: ",
        "Max HP increased!  Hints restored!": "Max HP meningkat! Petunjuk dipulihkan!",
        "ACHIEVEMENT UNLOCKED!": "PENCAPAIAN DIBUKA!",
        "Choose (1-": "Pilih (1-",
        "Your answer: ": "Jawaban Anda: ",
        "PUZZLE CHALLENGE:": "TANTANGAN MATEMATIKA:",
        "CORRECT!": "BENAR!",
        "INCORRECT!": "SALAH!",
        "The correct answer was: ": "Jawaban yang benar adalah: ",
        "Explanation: ": "Penjelasan: ",
        "What do you do next?": "Apa yang akan Anda lakukan selanjutnya?",
        "Proceed through the portal": "Lanjutkan melalui portal",
        "Double check coordinates": "Periksa kembali koordinat",
        "Engage thrusters": "Nyalakan pendorong",
        "Continue forward": "Lanjutkan ke depan",
        "Explore environment": "Jelajahi lingkungan",
        "Prepare defences": "Siapkan pertahanan",

        # AI Quest
        "AI QUEST: ROOM ": "PETUALANGAN AI: RUANG ",
        "Generating initial scene for theme: ": "Membuat adegan awal untuk tema: ",
        "Connecting to Gemini AI matrix...": "Menghubungkan ke matriks Gemini AI...",
        "AI matrix temporarily offline. Falling back to local puzzle engine...": "Matriks AI sedang offline. Beralih ke mesin teka-teki lokal...",
        "Enter your custom adventure theme: ": "Masukkan tema petualangan kustom Anda: ",
        "Theme description must be at least 4 characters long.": "Deskripsi tema harus minimal 4 karakter.",
        "DYNAMIC AI INFINITE QUEST": "PETUALANGAN TAK TERBATAS AI DINAMIS",
        "Describe the theme of your adventure! Examples:": "Jelaskan tema petualangan Anda! Contoh:",
        "- 'A starship escaping a black hole'": "- 'Kapal luar angkasa melarikan diri dari lubang hitam'",
        "- 'A wizard climbing a tower of elemental dragons'": "- 'Penyihir memanjat menara naga elemen'",
        "- 'A cyber-hacker infiltrating a neon megacorp vault'": "- 'Peretas siber menyusup ke brankas megakorporasi neon'",
        "AI Infinite Quest requires a Google Gemini API Key.": "Petualangan Tak Terbatas AI membutuhkan Kunci API Google Gemini.",
        "Please select 'Configure Gemini AI' in the main menu to set it up.": "Silakan pilih 'Pengaturan & Gemini AI' di menu utama untuk mengaturnya.",
        "You can get a free key from Google AI Studio (aistudio.google.com).": "Anda bisa mendapatkan kunci gratis dari Google AI Studio (aistudio.google.com).",
        "🤖 GEMINI AI IS NOT CONFIGURED": "🤖 GEMINI AI BELUM DIKONFIGURASI",
        "What is your name, brave Numerist?": "Siapa nama Anda, Numeris yang pemberani?",
        "Welcome, initiate! The Numeriverse is in grave danger.": "Selamat datang, inisiat! Numeriverse berada dalam bahaya besar.",
        "Lord Miscalculus has scattered the math equations of power.": "Lord Miscalculus telah menyebarkan persamaan matematika kekuatan.",
        "Let the odyssey begin! Figaro's voice calls in the wind...": "Biarkan petualangan dimulai! Suara Figaro memanggil diembus angin...",
        "A quantum disruption temporarily distorts the local timeline, creating a holographic logic block.": "Gangguan kuantum sementara mendistorsi garis waktu lokal, menciptakan blok logika holografik.",
        "Correct the calculation vector to stabilize the narrative grid!": "Koreksi vektor perhitungan untuk menstabilkan kisi narasi!",
        "Solve the calculation": "Selesaikan perhitungan",
        "Standard logic completion": "Penyelesaian logika standar",
        "✅ CORRECT! Level-appropriate logic verified.": "✅ BENAR! Logika sesuai level terverifikasi.",
        "❌ INCORRECT! The correct answer was: ": "❌ SALAH! Jawaban yang benar adalah: ",

        # Minigame Arcade
        "Visit Minigame Arcade": "Kunjungi Arkade Game Mini",
        "Visit Skill Tree": "Kunjungi Pohon Keahlian",
        "View Achievements": "Lihat Pencapaian",
        "View Stats & Inventory": "Lihat Statistik & Inventaris",
        "🕹️ Visit Minigame Arcade": "🕹️ Kunjungi Arkade Game Mini",
        "🌳 Visit Skill Tree": "🌳 Kunjungi Pohon Keahlian",
        "🏆 View Achievements": "🏆 Lihat Pencapaian",
        "🎒 View Stats & Inventory": "🎒 Lihat Statistik & Inventaris",
        "💾 Save Game": "💾 Simpan Game",
        "❌ Exit to Main Menu": "❌ Keluar ke Menu Utama",
        "🕹️ Visit Minigame Arcade (Quick Play)": "🕹️ Main Arkade Game Mini",
        "🎮 Minigame Arcade (Quick Play)": "🎮 Arkade Game Mini (Main Cepat)",
        "Select a minigame to play:": "Pilih game mini untuk dimainkan:",
        "MINIGAME ARCADE": "ARKADE GAME MINI",
    }
}


def tr(text: str) -> str:
    """Translate *text* to Indonesian if language is set to 'id'.

    Falls through unchanged if no translation is registered for the key.
    """
    lang = get_language()
    if lang == "id":
        translated = TRANSLATIONS["id"].get(text)
        if translated is not None:
            return translated
    return text
