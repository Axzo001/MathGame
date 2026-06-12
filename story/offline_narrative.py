#!/usr/bin/env python3
"""
story/offline_narrative.py — Built-in Narrative Engine for Quantum Odyssey
===========================================================================

Provides rich, pre-written story rooms organized by theme, so the AI Quest
mode works beautifully even without a Gemini API key.

Each theme contains multiple rooms. Rooms are recycled + shuffled when
exhausted, so the adventure feels infinite. Math puzzles are generated
dynamically from the puzzle factory so difficulty always matches settings.
"""

import random
from engine.translation import get_language

# ─────────────────────────────────────────────────────────────────────
#  Theme Libraries
# ─────────────────────────────────────────────────────────────────────

# Each theme is a list of room templates.
# {narrative, speaker, dialogue, choices} — 'question', 'answer', 'hint', 'explanation'
# are filled dynamically from the puzzle factory.

_THEMES: dict[str, dict] = {

    # ── SPACE / STARSHIP ──────────────────────────────────────────────
    "space": {
        "scene_key": "ai_space",
        "rooms_en": [
            {
                "narrative": "The starship's navigation computer flickers. Alarms blare across the hull. Your co-pilot rushes to the console — the warp core is locked behind a math cipher!",
                "speaker": "S.A.M. (Ship AI)",
                "dialogue": "Hull integrity at 62%! Solve the equation to reroute power to the shields!",
                "choices": ["Reroute power to shields", "Jettison cargo to gain speed", "Hail the enemy vessel"],
            },
            {
                "narrative": "An asteroid field materializes out of nowhere. The autopilot calculates the only safe vector, but it needs your manual input to confirm the trajectory offset.",
                "speaker": "Navigator Zex",
                "dialogue": "Calculate the offset now, or we'll be scattered across this sector!",
                "choices": ["Punch in the coordinates", "Engage evasive maneuvers", "Fire forward cannons"],
            },
            {
                "narrative": "You dock at a space station orbiting a dying star. The docking bay administrator blocks your path — docking fees are calculated based on ship mass and velocity.",
                "speaker": "Station Chief Vorra",
                "dialogue": "No calculation, no entry. Pay the correct docking fee and we'll let you in.",
                "choices": ["Pay the docking fee", "Hack the bay door", "Look for a back entrance"],
            },
            {
                "narrative": "A derelict ship floats nearby. Its emergency beacon broadcasts a distress signal encrypted with a numeric code. The captain's log mentions the key is a math solution.",
                "speaker": "Emergency Beacon",
                "dialogue": "MAYDAY — decode the frequency lock to access emergency supplies.",
                "choices": ["Decode the beacon", "Board the ship manually", "Leave it and move on"],
            },
            {
                "narrative": "Deep space — a cosmic anomaly bends light around a region. Your sensors detect a wormhole that can only be opened by inputting the correct gravitational constant derived from a calculation.",
                "speaker": "S.A.M. (Ship AI)",
                "dialogue": "Wormhole coordinates locked. Solve for the escape vector before the window closes!",
                "choices": ["Enter the wormhole", "Scan the anomaly", "Set a course around it"],
            },
        ],
        "rooms_id": [
            {
                "narrative": "Komputer navigasi kapal mulai berkedip. Alarm meraung-raung di seluruh lambung. Kopilot Anda bergegas ke konsol — inti warp terkunci di balik sandi matematika!",
                "speaker": "S.A.M. (AI Kapal)",
                "dialogue": "Integritas lambung di 62%! Selesaikan persamaan untuk mengalihkan daya ke perisai!",
                "choices": ["Alihkan daya ke perisai", "Lepaskan kargo untuk tambah kecepatan", "Hubungi kapal musuh"],
            },
            {
                "narrative": "Ladang asteroid muncul tiba-tiba. Autopilot menghitung vektor aman satu-satunya, tapi butuh konfirmasi manual Anda untuk offset lintasan.",
                "speaker": "Navigator Zex",
                "dialogue": "Hitung offset sekarang, atau kita tersebar di seluruh sektor ini!",
                "choices": ["Masukkan koordinat", "Aktifkan manuver menghindar", "Tembakkan meriam depan"],
            },
            {
                "narrative": "Anda merapat di stasiun luar angkasa yang mengorbit bintang sekarat. Administrator teluk parkir memblokir jalan Anda — biaya parkir dihitung berdasarkan massa dan kecepatan kapal.",
                "speaker": "Kepala Stasiun Vorra",
                "dialogue": "Tanpa perhitungan, tanpa akses. Bayar biaya parkir yang benar dan kami akan mengizinkan masuk.",
                "choices": ["Bayar biaya parkir", "Retas pintu teluk", "Cari pintu belakang"],
            },
        ],
    },

    # ── DUNGEON / FANTASY ─────────────────────────────────────────────
    "dungeon": {
        "scene_key": "ai_dungeon",
        "rooms_en": [
            {
                "narrative": "You descend into a stone chamber lit by torches. Ancient runes glow on a massive door. The inscription reads: 'Speak the number written in the tongue of mathematics, or be sealed within forever.'",
                "speaker": "Stone Guardian",
                "dialogue": "The riddle of the rune-gate must be answered. Speak the solution or face the dark.",
                "choices": ["Answer the riddle", "Search for a hidden key", "Try to force the door"],
            },
            {
                "narrative": "A talking merchant mushroom sits in the corner of the dungeon, illuminated by bioluminescent spores. It will trade a powerful relic — but only if you solve its price puzzle first.",
                "speaker": "Myco the Merchant",
                "dialogue": "Hehehe! My goods are priceless to the mathematically challenged — but you look different, stranger!",
                "choices": ["Trade with the mushroom", "Ask for a discount", "Take the item by force"],
            },
            {
                "narrative": "A rickety bridge spans a pit of shadow-creatures. The bridge's weight limit is carved on a plaque, and your party's combined weight requires calculation before you dare cross.",
                "speaker": "Bridge Spirit",
                "dialogue": "Calculate the total weight precisely, or the bridge will collapse and feed the shadows.",
                "choices": ["Cross the bridge carefully", "Throw a rope to the other side", "Look for an alternative path"],
            },
            {
                "narrative": "A dragon blocks the exit, sleeping on a pile of gold. The gold is stacked in geometric formations that the dragon measures every hour. Disturbing it requires knowing the exact count.",
                "speaker": "Dragon Pyrethos",
                "dialogue": "Hmm... I sense a thief. Tell me: how many gold coins are in my hoard? Guess wrong and you burn.",
                "choices": ["Count carefully and answer", "Sneak past while it sleeps", "Challenge the dragon to a duel"],
            },
            {
                "narrative": "An enchanted maze shifts its walls every 30 seconds, triggered by a number sequence embedded in the floor. Solving the next number in the pattern will lock the correct path.",
                "speaker": "Maze Oracle",
                "dialogue": "The pattern holds the path! Identify the next number before the walls seal your fate!",
                "choices": ["Follow the number pattern", "Mark the walls with chalk", "Wait for the maze to cycle"],
            },
        ],
        "rooms_id": [
            {
                "narrative": "Kamu turun ke ruang batu yang diterangi obor. Rune kuno bersinar di pintu besar. Tulisan itu berbunyi: 'Ucapkan angka yang tertulis dalam bahasa matematika, atau terkubur selamanya.'",
                "speaker": "Penjaga Batu",
                "dialogue": "Teka-teki gerbang rune harus dijawab. Ucapkan solusinya atau hadapi kegelapan.",
                "choices": ["Jawab teka-teki", "Cari kunci tersembunyi", "Coba paksa pintu"],
            },
            {
                "narrative": "Pedagang jamur yang bisa bicara duduk di sudut penjara bawah tanah, diterangi spora bioluminesen. Ia akan menukar relik kuat — tapi hanya jika kamu menyelesaikan teka-teki harganya dulu.",
                "speaker": "Myco Si Pedagang",
                "dialogue": "Hihihi! Barang saya tak ternilai bagi yang gagal matematika — tapi kamu terlihat berbeda, pengembara!",
                "choices": ["Berdagang dengan jamur", "Minta diskon", "Ambil barang dengan paksa"],
            },
        ],
    },

    # ── CYBER / HACKER ────────────────────────────────────────────────
    "cyber": {
        "scene_key": "ai_cyber",
        "rooms_en": [
            {
                "narrative": "You jack into the corporate mainframe. Firewalls pulse like living organisms. The first encryption layer is a rotating cipher — its key is derived from a mathematical formula.",
                "speaker": "Ghost (Hacker AI)",
                "dialogue": "I'm reading the encryption pattern. Solve this and I'll punch a hole through the first firewall!",
                "choices": ["Breach the firewall", "Deploy a decoy process", "Scan for vulnerabilities"],
            },
            {
                "narrative": "You reach a data vault containing corporate secrets. The access code resets every minute using a predictable mathematical algorithm — you have one shot to get it right.",
                "speaker": "Ghost (Hacker AI)",
                "dialogue": "The vault clock is ticking! Compute the current access code before it cycles again!",
                "choices": ["Enter the access code", "Upload a virus", "Backtrack to find more clues"],
            },
            {
                "narrative": "A corporate security drone intercepts your signal. It broadcasts a challenge-response protocol — answer its math challenge to prove you're an authorized user.",
                "speaker": "SEC-BOT 7",
                "dialogue": "UNAUTHORIZED ACCESS DETECTED. Input correct verification code or face immediate shutdown.",
                "choices": ["Input the verification code", "Scramble the drone's signal", "Retreat deeper into the net"],
            },
            {
                "narrative": "You find a trapped AI entity that was imprisoned by the corporation. It offers to be your ally — but first, it needs you to verify your identity by solving a cryptographic puzzle.",
                "speaker": "Echo (Trapped AI)",
                "dialogue": "Are you really a free agent? Prove your intelligence quotient. Solve this or I stay locked.",
                "choices": ["Solve the puzzle to free Echo", "Leave it trapped and move on", "Negotiate terms first"],
            },
            {
                "narrative": "The final server room glows with holographic data streams. The CEO's private ledger is encrypted with a number sequence. Cracking it will expose everything.",
                "speaker": "Ghost (Hacker AI)",
                "dialogue": "This is it — the motherlode! Crack the final encryption and we're golden!",
                "choices": ["Crack the encryption", "Copy the ledger as-is", "Trigger an emergency alert as distraction"],
            },
        ],
        "rooms_id": [
            {
                "narrative": "Kamu terhubung ke mainframe perusahaan. Firewall berdenyut seperti makhluk hidup. Lapisan enkripsi pertama adalah sandi berputar — kuncinya berasal dari rumus matematika.",
                "speaker": "Ghost (AI Peretas)",
                "dialogue": "Saya membaca pola enkripsi. Selesaikan ini dan saya akan menembus firewall pertama!",
                "choices": ["Bobol firewall", "Kerahkan proses pengalih", "Pindai kerentanan"],
            },
        ],
    },

    # ── WIZARD / MAGIC ────────────────────────────────────────────────
    "wizard": {
        "scene_key": "ai_wizard",
        "rooms_en": [
            {
                "narrative": "You climb a spiraling staircase inside the Arcane Tower. Pages of glowing spell scrolls flutter past. The next floor's door is sealed with a mathematical sigil — breaking it requires solving for the hidden variable.",
                "speaker": "Apprentice Lyra",
                "dialogue": "The sigil's power is mathematical! Solve for the unknown or the spell will overload!",
                "choices": ["Solve the sigil", "Use a reveal spell", "Climb the outside of the tower"],
            },
            {
                "narrative": "A potion-brewing witch offers you a powerful elixir if you can calculate the exact ingredient ratio. Too much or too little of any component and the brew will backfire catastrophically.",
                "speaker": "Witch Cauldra",
                "dialogue": "One wrong measure and you'll spend a week as a toad! Calculate my recipe ratio precisely.",
                "choices": ["Calculate the recipe", "Offer to stir the cauldron", "Ask for a simpler potion"],
            },
            {
                "narrative": "A magical golem guards a library of forbidden tomes. It will stand aside only if you answer its arithmetical challenge correctly — it was programmed by the founder of the Tower.",
                "speaker": "Arcane Golem",
                "dialogue": "KNOWLEDGE.HAS.PRICE. SOLVE.THE.EQUATION.OR.LEAVE.",
                "choices": ["Solve the equation", "Distract the golem", "Search for another entrance"],
            },
            {
                "narrative": "You discover a magical treasure chest that was sealed using the Fibonacci sequence. The lock's final combination is the next number in the sequence. Crack it to claim the prize.",
                "speaker": "Enchanted Chest",
                "dialogue": "Only one who knows the sacred sequence may claim what lies within me.",
                "choices": ["Complete the sequence", "Force the lock", "Search for the wizard's notes"],
            },
            {
                "narrative": "The dragon-elf Sorcerer Supreme challenges you to a duel of wits. 'Only the true mathematician may ascend to the top floor,' she declares, projecting a complex equation in golden light.",
                "speaker": "Sorcerer Supreme Aethel",
                "dialogue": "Impress me with your mathematical sorcery. Solve this, and the tower's secrets are yours!",
                "choices": ["Accept the duel", "Ask for a hint scroll", "Challenge her on a different topic"],
            },
        ],
        "rooms_id": [
            {
                "narrative": "Kamu mendaki tangga spiral di dalam Menara Misterius. Halaman gulungan mantra bercahaya berputar-putar. Pintu lantai berikutnya disegel dengan lambang matematika — memecahnya membutuhkan pemecahan variabel tersembunyi.",
                "speaker": "Murid Lyra",
                "dialogue": "Kekuatan lambang itu bersifat matematika! Selesaikan untuk variabel yang tidak diketahui atau mantranya akan meledak!",
                "choices": ["Selesaikan lambang", "Gunakan mantra penampak", "Panjat bagian luar menara"],
            },
        ],
    },
}

# ─────────────────────────────────────────────────────────────────────
#  Theme Detection
# ─────────────────────────────────────────────────────────────────────

_THEME_KEYWORDS: dict[str, list[str]] = {
    "space":   ["space", "star", "ship", "rocket", "orbit", "planet", "galaxy", "alien", "astronaut", "cosmos"],
    "dungeon": ["dungeon", "castle", "dragon", "rpg", "knight", "sword", "ancient", "cave", "goblin", "elf", "orc", "fantasy", "quest"],
    "cyber":   ["cyber", "hack", "neon", "corp", "digital", "matrix", "circuit", "robot", "ai", "tech", "futurist"],
    "wizard":  ["wizard", "magic", "spell", "tower", "arcane", "potion", "mage", "witch", "enchant", "sorcerer"],
}

def detect_theme(user_theme: str) -> str:
    """Match user theme text to one of our built-in themes, or return 'space' as default."""
    low = user_theme.lower()
    for theme, keywords in _THEME_KEYWORDS.items():
        if any(k in low for k in keywords):
            return theme
    return "space"  # default fallback


# ─────────────────────────────────────────────────────────────────────
#  Room Generator
# ─────────────────────────────────────────────────────────────────────

class OfflineNarrativeEngine:
    """Stateful room generator for a single play session."""

    def __init__(self, user_theme: str):
        self.user_theme = user_theme
        self.theme_key = detect_theme(user_theme)
        self.theme_data = _THEMES.get(self.theme_key, _THEMES["space"])
        lang = get_language()
        room_list_key = "rooms_id" if lang == "id" else "rooms_en"
        rooms = self.theme_data.get(room_list_key) or self.theme_data.get("rooms_en", [])
        self._rooms = list(rooms)  # copy
        random.shuffle(self._rooms)
        self._index = 0
        self._room_count = 0

    @property
    def scene_key(self) -> str:
        return self.theme_data.get("scene_key", "ai_generic")

    def next_room(self, puzzle: dict, room_number: int) -> dict:
        """Return the next narrative room, populated with the given puzzle."""
        if self._index >= len(self._rooms):
            # Shuffle and restart
            random.shuffle(self._rooms)
            self._index = 0

        template = self._rooms[self._index]
        self._index += 1
        self._room_count += 1

        lang = get_language()
        if lang == "id":
            # Inject Indonesian labels for missing translated fields
            prefix = f"[Ruang {room_number}] "
        else:
            prefix = f"[Room {room_number}] "

        return {
            "narrative": prefix + template["narrative"],
            "speaker": template["speaker"],
            "dialogue": template["dialogue"],
            "question": puzzle["question"],
            "answer": str(puzzle["answer"]),
            "hint": puzzle.get("hint", ""),
            "explanation": puzzle.get("explanation", "Work through the problem step by step."),
            "choices": template["choices"],
        }
