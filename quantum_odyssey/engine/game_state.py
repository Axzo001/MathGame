"""
game_state.py — Player State Management for Quantum Odyssey

Manages all persistent player data: health, XP, gold, inventory,
achievements, stats, combo tracking, skill levels, and save/load.

Usage:
    from engine.game_state import GameState, save_game, load_game
"""

import json
import os
import time
from datetime import datetime, date

from engine.display import (
    Colors, fast_print, print_separator, print_box, type_print,
)


# ─────────────────────────────────────────────────────────────────────
#  GameState Class
# ─────────────────────────────────────────────────────────────────────

class GameState:
    """Central class holding every aspect of the player's progress.

    All attributes listed are serialisable via :meth:`to_dict` and
    can be restored via :meth:`load_dict`.
    """

    def __init__(self):
        # Identity
        self.player_name: str = ''

        # Vitals
        self.health: int = 100
        self.max_health: int = 100

        # Progression
        self.xp: int = 0
        self.level: int = 1
        self.gold: int = 0
        self.title: str = 'Novice Numerist'

        # Inventory
        self.inventory: list = []

        # World progress
        self.current_chapter: int = 1
        self.current_zone: int = 0  # 0 = chapter hub

        # Puzzle statistics
        self.puzzles_solved: int = 0
        self.puzzles_attempted: int = 0
        self.total_correct: int = 0
        self.total_wrong: int = 0
        self.score: int = 0

        # Achievements (list of string IDs)
        self.achievements: list = []

        # Skills
        self.skills: dict = {
            'mental_math': 1,
            'logic_shield': 1,
            'hint_oracle': 0,
            'quick_calc': 0,
        }

        # Streak / session
        self.streak_days: int = 0
        self.last_played: str = ''  # ISO date string, e.g. '2026-06-01'
        self.difficulty: str = 'beginner'

        # Per-category stats:
        # {'arithmetic': {'correct': 0, 'total': 0}, 'algebra': {...}, ...}
        self.stats: dict = {}

        # Milestones
        self.chapters_completed: list = []
        self.bosses_defeated: list = []

        # Combo
        self.combo_count: int = 0
        self.max_combo: int = 0

        # Consumables
        self.hints_remaining: int = 3
        self.items_used: int = 0
        self.damage_taken_this_zone: int = 0
        self.hints_used_this_zone: int = 0

        # Time tracking
        self.play_time_seconds: float = 0
        self.session_start: float = 0  # populated by time.time()

    @property
    def hp(self) -> int:
        """Alias for health."""
        return self.health

    @hp.setter
    def hp(self, value: int):
        self.health = value

    @property
    def max_hp(self) -> int:
        """Alias for max_health."""
        return self.max_health

    @max_hp.setter
    def max_hp(self, value: int):
        self.max_health = value

    @property
    def combo(self) -> int:
        """Alias for combo_count."""
        return self.combo_count

    @combo.setter
    def combo(self, value: int):
        self.combo_count = value

    @property
    def achievements_unlocked(self) -> list:
        """Alias for achievements."""
        return self.achievements

    @achievements_unlocked.setter
    def achievements_unlocked(self, value: list):
        self.achievements = value

    @property
    def correct_streak(self) -> int:
        """Alias for combo_count used by achievement conditions."""
        return self.combo_count

    @correct_streak.setter
    def correct_streak(self, value: int):
        self.combo_count = value

    @property
    def xp_to_next(self) -> int:
        """Alias for get_xp_for_next_level()."""
        return self.get_xp_for_next_level()

    @property
    def problems_solved(self) -> int:
        """Alias for puzzles_solved (backward compatibility)."""
        return self.puzzles_solved

    def accuracy_percent(self) -> float:
        """Alias for get_accuracy() for backward compatibility."""
        return self.get_accuracy()


    # ─────────── XP & Leveling ───────────

    def add_xp(self, amount: int) -> tuple:
        """Award *amount* XP.  Handles multi-level-ups.

        Returns:
            (leveled_up: bool, new_level: int)
        """
        self.xp += amount
        leveled_up = False

        while self.xp >= self.get_xp_for_next_level():
            self.xp -= self.get_xp_for_next_level()
            self.level += 1
            leveled_up = True

            # Level-up bonuses
            self.max_health += 10
            self.health = min(self.health + 20, self.max_health)
            self.hints_remaining = 3 + self.skills.get('hint_oracle', 0)

            # Update title
            self.title = self.get_title_for_level(self.level)

        return (leveled_up, self.level)

    def get_xp_for_next_level(self) -> int:
        """XP required *from zero within this level* to reach the next level."""
        return self.level * 500

    def get_xp_progress(self) -> tuple:
        """Return ``(current_xp_in_level, xp_needed_for_level)``."""
        return (self.xp, self.get_xp_for_next_level())

    # ─────────── Gold ───────────

    def add_gold(self, amount: int):
        """Add *amount* gold coins to the player's purse."""
        self.gold += amount

    def spend_gold(self, amount: int) -> bool:
        """Spend *amount* gold.  Returns ``False`` if insufficient funds."""
        if self.gold < amount:
            return False
        self.gold -= amount
        return True

    # ─────────── Inventory ───────────

    def add_item(self, item_name: str):
        """Append *item_name* to the inventory."""
        self.inventory.append(item_name)

    def remove_item(self, item_name: str) -> bool:
        """Remove the first occurrence of *item_name*.  Returns ``False`` if not found."""
        if item_name in self.inventory:
            self.inventory.remove(item_name)
            return True
        return False

    def has_item(self, item_name: str) -> bool:
        """Check whether *item_name* is in the inventory."""
        return item_name in self.inventory

    # ─────────── Health / Combat ───────────

    def take_damage(self, amount: int) -> bool:
        """Apply *amount* damage (reduced by Logic Shield).

        Returns:
            ``True`` if the player is still alive (health > 0).
        """
        # Logic Shield: each level reduces damage by 5 %
        shield_level = self.skills.get('logic_shield', 0)
        reduction = shield_level * 0.05
        actual = max(1, int(amount * (1 - reduction)))
        self.health = max(0, self.health - actual)
        self.damage_taken_this_zone += actual
        return self.health > 0

    def heal(self, amount: int):
        """Heal *amount* HP, capped at :attr:`max_health`."""
        self.health = min(self.max_health, self.health + amount)

    def is_alive(self) -> bool:
        """Check if the player is still alive."""
        return self.health > 0

    def is_zone_completed(self, chapter: int, zone: int) -> bool:
        """Check if a specific chapter zone has been completed."""
        if chapter in self.chapters_completed:
            return True
        if self.current_chapter == chapter:
            return zone < self.current_zone
        return False

    @property
    def chapters_unlocked(self) -> int:
        """Return the highest chapter index that the player has unlocked."""
        return len(self.chapters_completed) + 1

    # ─────────── Achievements ───────────

    def unlock_achievement(self, achievement_id: str) -> bool:
        """Unlock an achievement.  Returns ``True`` if newly unlocked."""
        if achievement_id in self.achievements:
            return False
        self.achievements.append(achievement_id)
        return True

    def has_achievement(self, achievement_id: str) -> bool:
        """Check if achievement is already unlocked."""
        return achievement_id in self.achievements

    # ─────────── Stats ───────────

    def update_stats(self, category: str, correct: bool):
        """Record one problem attempt in *category*.

        Updates per-category stats, totals, combo, and puzzles counters.
        """
        # Ensure category bucket exists
        if category not in self.stats:
            self.stats[category] = {'correct': 0, 'total': 0}

        self.stats[category]['total'] += 1
        self.puzzles_attempted += 1

        if correct:
            self.stats[category]['correct'] += 1
            self.total_correct += 1
            self.puzzles_solved += 1
            self.combo_count += 1
            if self.combo_count > self.max_combo:
                self.max_combo = self.combo_count
        else:
            self.total_wrong += 1
            self.combo_count = 0

    def record_answer(self, correct: bool):
        """Helper to record an answer attempt under general arithmetic category."""
        self.update_stats('arithmetic', correct)

    def get_accuracy(self, category: str = None) -> float:
        """Return accuracy as a percentage (0-100).

        If *category* is ``None``, return overall accuracy.
        """
        if category:
            cat = self.stats.get(category, {'correct': 0, 'total': 0})
            total = cat['total']
            correct = cat['correct']
        else:
            total = self.puzzles_attempted
            correct = self.total_correct

        if total == 0:
            return 0.0
        return (correct / total) * 100.0

    # ─────────── Streak ───────────

    def check_streak(self):
        """Update the daily play-streak.

        If the player last played *yesterday*, increment the streak.
        Otherwise reset to 1.  Updates :attr:`last_played`.
        """
        today = date.today().isoformat()

        if self.last_played:
            try:
                last = date.fromisoformat(self.last_played)
                delta = (date.today() - last).days
                if delta == 1:
                    self.streak_days += 1
                elif delta == 0:
                    pass  # same day, no change
                else:
                    self.streak_days = 1
            except ValueError:
                self.streak_days = 1
        else:
            self.streak_days = 1

        self.last_played = today

    # ─────────── Titles ───────────

    @staticmethod
    def get_title_for_level(level: int) -> str:
        """Return the appropriate title for the given *level*.

        Level ranges:
            1-3   → Novice Numerist
            4-6   → Apprentice Calculator
            7-10  → Adept Mathematician
            11-15 → Expert Arithmetician
            16-20 → Master Numerist
            21+   → Legendary Sage
        """
        if level <= 3:
            return 'Novice Numerist'
        elif level <= 6:
            return 'Apprentice Calculator'
        elif level <= 10:
            return 'Adept Mathematician'
        elif level <= 15:
            return 'Expert Arithmetician'
        elif level <= 20:
            return 'Master Numerist'
        else:
            return 'Legendary Sage'

    # ─────────── Skill Bonuses ───────────

    def get_skill_bonus(self, skill_name: str) -> float:
        """Return the effective bonus/multiplier for *skill_name*.

        - ``mental_math`` : 5 % speed bonus per level → ``level * 0.05``
        - ``logic_shield``: 5 % damage reduction per level → ``level * 0.05``
        - ``hint_oracle`` : +1 hint per level → ``level`` (integer)
        - ``quick_calc``  : 10 % score bonus per level → ``level * 0.10``
        """
        level = self.skills.get(skill_name, 0)
        bonuses = {
            'mental_math': level * 0.05,
            'logic_shield': level * 0.05,
            'hint_oracle': float(level),
            'quick_calc': level * 0.10,
        }
        return bonuses.get(skill_name, 0.0)

    # ─────────── Serialization ───────────

    def to_dict(self) -> dict:
        """Serialize all state to a plain dictionary (JSON-safe)."""
        # Snapshot play-time before saving
        if self.session_start > 0:
            self.play_time_seconds += time.time() - self.session_start
            self.session_start = time.time()

        return {
            'player_name': self.player_name,
            'health': self.health,
            'max_health': self.max_health,
            'xp': self.xp,
            'level': self.level,
            'gold': self.gold,
            'inventory': list(self.inventory),
            'current_chapter': self.current_chapter,
            'current_zone': self.current_zone,
            'puzzles_solved': self.puzzles_solved,
            'puzzles_attempted': self.puzzles_attempted,
            'total_correct': self.total_correct,
            'total_wrong': self.total_wrong,
            'score': self.score,
            'achievements': list(self.achievements),
            'title': self.title,
            'skills': dict(self.skills),
            'streak_days': self.streak_days,
            'last_played': self.last_played,
            'difficulty': self.difficulty,
            'stats': {k: dict(v) for k, v in self.stats.items()},
            'chapters_completed': list(self.chapters_completed),
            'bosses_defeated': list(self.bosses_defeated),
            'combo_count': self.combo_count,
            'max_combo': self.max_combo,
            'hints_remaining': self.hints_remaining,
            'items_used': self.items_used,
            'play_time_seconds': self.play_time_seconds,
        }

    def load_dict(self, data: dict):
        """Restore state from a dictionary produced by :meth:`to_dict`."""
        self.player_name = data.get('player_name', '')
        self.health = data.get('health', 100)
        self.max_health = data.get('max_health', 100)
        self.xp = data.get('xp', 0)
        self.level = data.get('level', 1)
        self.gold = data.get('gold', 0)
        self.inventory = list(data.get('inventory', []))
        self.current_chapter = data.get('current_chapter', 1)
        self.current_zone = data.get('current_zone', 0)
        self.puzzles_solved = data.get('puzzles_solved', 0)
        self.puzzles_attempted = data.get('puzzles_attempted', 0)
        self.total_correct = data.get('total_correct', 0)
        self.total_wrong = data.get('total_wrong', 0)
        self.score = data.get('score', 0)
        self.achievements = list(data.get('achievements', []))
        self.title = data.get('title', 'Novice Numerist')
        self.skills = dict(data.get('skills', {
            'mental_math': 1,
            'logic_shield': 1,
            'hint_oracle': 0,
            'quick_calc': 0,
        }))
        self.streak_days = data.get('streak_days', 0)
        self.last_played = data.get('last_played', '')
        self.difficulty = data.get('difficulty', 'beginner')
        self.stats = {}
        for k, v in data.get('stats', {}).items():
            self.stats[k] = dict(v)
        self.chapters_completed = list(data.get('chapters_completed', []))
        self.bosses_defeated = list(data.get('bosses_defeated', []))
        self.combo_count = data.get('combo_count', 0)
        self.max_combo = data.get('max_combo', 0)
        self.hints_remaining = data.get('hints_remaining', 3)
        self.items_used = data.get('items_used', 0)
        self.play_time_seconds = data.get('play_time_seconds', 0)
        self.session_start = time.time()

    # ─────────── Play Time ───────────

    def get_play_time_str(self) -> str:
        """Return total play time as a human-readable string like ``'2h 15m'``."""
        total = self.play_time_seconds
        if self.session_start > 0:
            total += time.time() - self.session_start

        total_int = int(total)
        hours = total_int // 3600
        minutes = (total_int % 3600) // 60

        if hours > 0:
            return f'{hours}h {minutes}m'
        elif minutes > 0:
            return f'{minutes}m'
        else:
            return f'{total_int}s'


# ─────────────────────────────────────────────────────────────────────
#  Save / Load Helpers
# ─────────────────────────────────────────────────────────────────────

def get_save_dir() -> str:
    """Return the path to the ``saves/`` directory, creating it if needed.

    Checks for a local repository saves/ directory, otherwise falls back to
    user home directory (~/.quantum-odyssey/saves).
    """
    local_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'saves')
    if os.path.isdir(local_path):
        save_path = local_path
    else:
        save_path = os.path.join(os.path.expanduser('~'), '.quantum-odyssey', 'saves')
    os.makedirs(save_path, exist_ok=True)
    return save_path



def save_game(state: GameState, slot: int = 1):
    """Serialize *state* and write to ``saves/slot_{slot}.json``.

    Args:
        state: The GameState instance to save.
        slot:  Save-slot number (default 1).
    """
    save_dir = get_save_dir()
    filepath = os.path.join(save_dir, f'slot_{slot}.json')

    data = state.to_dict()
    data['_save_timestamp'] = datetime.now().isoformat()
    data['_slot'] = slot

    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    fast_print(
        f"  {Colors.GREEN}✅ Game saved to slot {slot}!{Colors.RESET}"
    )


def load_game(slot: int = 1):
    """Load a GameState from ``saves/slot_{slot}.json``.

    Args:
        slot: Save-slot number (default 1).

    Returns:
        A populated :class:`GameState`, or ``None`` if the save file
        does not exist or is corrupt.
    """
    save_dir = get_save_dir()
    filepath = os.path.join(save_dir, f'slot_{slot}.json')

    if not os.path.exists(filepath):
        return None

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        state = GameState()
        state.load_dict(data)
        return state
    except (json.JSONDecodeError, KeyError, TypeError):
        fast_print(
            f"  {Colors.RED}⚠️  Save file in slot {slot} is corrupt.{Colors.RESET}"
        )
        return None


def list_saves() -> list:
    """List all existing save files.

    Returns:
        A list of dicts, each with keys: ``slot``, ``player_name``,
        ``level``, ``chapter``, ``last_played``.
    """
    save_dir = get_save_dir()
    saves = []

    for filename in sorted(os.listdir(save_dir)):
        if filename.startswith('slot_') and filename.endswith('.json'):
            filepath = os.path.join(save_dir, filename)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                saves.append({
                    'slot': data.get('_slot', 0),
                    'player_name': data.get('player_name', '???'),
                    'level': data.get('level', 1),
                    'chapter': data.get('current_chapter', 1),
                    'last_played': data.get('_save_timestamp', 'Unknown'),
                })
            except (json.JSONDecodeError, KeyError):
                continue

    return saves


def delete_save(slot: int) -> bool:
    """Delete the save file for *slot*.

    Returns:
        ``True`` if the file was deleted, ``False`` if it didn't exist.
    """
    save_dir = get_save_dir()
    filepath = os.path.join(save_dir, f'slot_{slot}.json')

    if os.path.exists(filepath):
        os.remove(filepath)
        fast_print(
            f"  {Colors.YELLOW}🗑️  Save slot {slot} deleted.{Colors.RESET}"
        )
        return True

    fast_print(
        f"  {Colors.RED}No save found in slot {slot}.{Colors.RESET}"
    )
    return False


def export_save_code(state: GameState) -> str:
    """Compress and base64-encode the game state into a string code."""
    import base64
    import zlib
    data = state.to_dict()
    data_str = json.dumps(data, ensure_ascii=False)
    compressed = zlib.compress(data_str.encode('utf-8'))
    return base64.b64encode(compressed).decode('ascii')


def import_save_code(code: str) -> GameState | None:
    """Decode, decompress, and build a GameState from a save code string."""
    import base64
    import zlib
    try:
        compressed = base64.b64decode(code.strip().encode('ascii'))
        data_str = zlib.decompress(compressed).decode('utf-8')
        data = json.loads(data_str)
        state = GameState()
        state.load_dict(data)
        return state
    except Exception:
        return None
