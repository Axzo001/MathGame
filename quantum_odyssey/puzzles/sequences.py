"""
puzzles/sequences.py — Quantum Odyssey: The Arithmetic Saga
=============================================================

Number sequence and pattern puzzle generators.
Every function returns a standardized dictionary with keys:
    question, answer, hint, category, difficulty, explanation

All problems are generated procedurally with random numbers so they
never repeat.
"""

import random

# ─── Difficulty Ranges ──────────────────────────────────────────────────────────

DIFFICULTY_RANGES = {
    'beginner': {'step': (1, 10), 'start': (1, 20), 'length': 5},
    'intermediate': {'step': (2, 20), 'start': (1, 50), 'length': 6},
    'advanced': {'step': (5, 50), 'start': (1, 100), 'length': 7},
    'expert': {'step': (10, 100), 'start': (1, 200), 'length': 7},
    'master': {'step': (20, 200), 'start': (1, 500), 'length': 8},
}

# ─── Helpers ────────────────────────────────────────────────────────────────────

def _cfg(difficulty):
    """Return the configuration dict for the given difficulty."""
    return DIFFICULTY_RANGES.get(difficulty, DIFFICULTY_RANGES['beginner'])


def _make(question, answer, hint, category, difficulty, explanation):
    """Build the standard return dictionary."""
    return {
        'question': str(question),
        'answer': str(answer),
        'hint': str(hint),
        'category': str(category),
        'difficulty': str(difficulty),
        'explanation': str(explanation),
    }


def _format_sequence(seq, missing_index):
    """Format a sequence list with '?' at the missing_index position."""
    parts = []
    for i, val in enumerate(seq):
        if i == missing_index:
            parts.append('?')
        else:
            parts.append(str(val))
    return ', '.join(parts)


# ─── 1. Arithmetic Sequence ────────────────────────────────────────────────────

def generate_arithmetic_sequence(difficulty='beginner'):
    """Generate an arithmetic sequence with one missing value.

    An arithmetic sequence has a constant difference between terms.
    beginner: positive step 1–10, small starting values.
    advanced+: may include negative steps and larger numbers.

    Returns:
        Standard puzzle dict.
    """
    cfg = _cfg(difficulty)
    length = cfg['length']
    start = random.randint(*cfg['start'])
    step_lo, step_hi = cfg['step']

    # Allow negative steps for advanced+
    if difficulty in ('advanced', 'expert', 'master'):
        step = random.choice([
            random.randint(step_lo, step_hi),
            -random.randint(step_lo, step_hi),
        ])
        # Ensure the sequence doesn't produce extremely negative numbers
        if step < 0:
            start = random.randint(abs(step) * length, abs(step) * length + 100)
    else:
        step = random.randint(step_lo, step_hi)

    seq = [start + step * i for i in range(length)]
    missing_idx = random.randint(1, length - 1)
    answer = seq[missing_idx]

    display = _format_sequence(seq, missing_idx)
    step_word = "adds" if step > 0 else "subtracts"
    hint = f"Each term {step_word} {abs(step)} to the previous one."
    explanation = (f"The sequence has a common difference of {step}. "
                   f"The missing term at position {missing_idx + 1} is {answer}.")

    return _make(
        question=f"Find the missing number in the sequence: {display}",
        answer=answer,
        hint=hint,
        category='arithmetic_sequence',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 2. Geometric Sequence ─────────────────────────────────────────────────────

def generate_geometric_sequence(difficulty='intermediate'):
    """Generate a geometric sequence with one missing value.

    Each term is the previous term multiplied by a constant ratio.

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        ratio = random.randint(2, 4)
        start = random.randint(1, 5)
        length = 5
    elif difficulty == 'advanced':
        ratio = random.randint(2, 5)
        start = random.randint(1, 10)
        length = 6
    else:  # expert, master
        ratio = random.randint(2, 6)
        start = random.randint(1, 10)
        length = 6

    seq = [start * (ratio ** i) for i in range(length)]
    missing_idx = random.randint(1, length - 1)
    answer = seq[missing_idx]

    display = _format_sequence(seq, missing_idx)
    hint = f"Each term is multiplied by {ratio} to get the next one."
    explanation = (f"Geometric sequence with ratio {ratio}. "
                   f"The missing term is {seq[missing_idx - 1]} × {ratio} = {answer}.")

    return _make(
        question=f"Find the missing number in the sequence: {display}",
        answer=answer,
        hint=hint,
        category='geometric_sequence',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 3. Fibonacci‑like Sequence ────────────────────────────────────────────────

def generate_fibonacci_like(difficulty='intermediate'):
    """Generate a Fibonacci‑like sequence where each term = sum of previous two.

    Random starting values make it fresh each time.

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        length = 6
    else:
        a = random.randint(2, 20)
        b = random.randint(2, 20)
        length = 7

    seq = [a, b]
    for _ in range(length - 2):
        seq.append(seq[-1] + seq[-2])

    # Pick a missing index from position 2 onward (so rule is verifiable)
    missing_idx = random.randint(2, length - 1)
    answer = seq[missing_idx]

    display = _format_sequence(seq, missing_idx)
    hint = "Each number is the sum of the two numbers before it."
    explanation = (f"Fibonacci‑like: {seq[missing_idx - 2]} + {seq[missing_idx - 1]} = {answer}. "
                   f"Full sequence: {', '.join(map(str, seq))}")

    return _make(
        question=f"Find the missing number in the sequence: {display}",
        answer=answer,
        hint=hint,
        category='fibonacci_like',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 4. Square Number Sequence ─────────────────────────────────────────────────

def generate_square_sequence(difficulty='intermediate'):
    """Generate a perfect square sequence: 1², 2², 3², …

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        start_n = random.randint(1, 5)
        length = 6
    else:
        start_n = random.randint(1, 10)
        length = 7

    seq = [(start_n + i) ** 2 for i in range(length)]
    missing_idx = random.randint(1, length - 1)
    answer = seq[missing_idx]
    n_at_missing = start_n + missing_idx

    display = _format_sequence(seq, missing_idx)
    hint = "These are perfect squares: n × n."
    explanation = (f"The sequence is {start_n}², {start_n + 1}², {start_n + 2}²,… "
                   f"The missing term is {n_at_missing}² = {answer}.")

    return _make(
        question=f"Find the missing number in the sequence: {display}",
        answer=answer,
        hint=hint,
        category='square_sequence',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 5. Cube Number Sequence ───────────────────────────────────────────────────

def generate_cube_sequence(difficulty='advanced'):
    """Generate a perfect cube sequence: 1³, 2³, 3³, …

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        start_n = 1
        length = 5
    elif difficulty == 'advanced':
        start_n = random.randint(1, 4)
        length = 6
    else:
        start_n = random.randint(1, 6)
        length = 6

    seq = [(start_n + i) ** 3 for i in range(length)]
    missing_idx = random.randint(1, length - 1)
    answer = seq[missing_idx]
    n_at_missing = start_n + missing_idx

    display = _format_sequence(seq, missing_idx)
    hint = "These are perfect cubes: n × n × n."
    explanation = (f"The sequence is {start_n}³, {start_n + 1}³, {start_n + 2}³,… "
                   f"The missing term is {n_at_missing}³ = {answer}.")

    return _make(
        question=f"Find the missing number in the sequence: {display}",
        answer=answer,
        hint=hint,
        category='cube_sequence',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 6. Triangular Number Sequence ─────────────────────────────────────────────

def _triangular(n):
    """Return the n‑th triangular number (1‑indexed)."""
    return n * (n + 1) // 2


def generate_triangular_sequence(difficulty='intermediate'):
    """Generate a triangular number sequence: 1, 3, 6, 10, 15, …

    Triangular numbers: T(n) = n(n+1)/2.

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        start_n = 1
        length = 6
    else:
        start_n = random.randint(1, 5)
        length = 7

    seq = [_triangular(start_n + i) for i in range(length)]
    missing_idx = random.randint(1, length - 1)
    answer = seq[missing_idx]

    display = _format_sequence(seq, missing_idx)

    # Show the growing-difference pattern
    diffs = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
    hint = (f"Look at the differences between terms: they increase by 1 each time "
            f"({', '.join(str(d) for d in diffs[:4])},…).")
    explanation = (f"Triangular numbers. The differences grow by 1: "
                   f"{', '.join(str(d) for d in diffs)}. "
                   f"The missing term is {answer}.")

    return _make(
        question=f"Find the missing number in the sequence: {display}",
        answer=answer,
        hint=hint,
        category='triangular_sequence',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 7. Custom Pattern ─────────────────────────────────────────────────────────

def generate_custom_pattern(difficulty='beginner'):
    """Generate a sequence with a non‑trivial but discoverable pattern.

    Patterns include:
      • Increasing step:  +2, +4, +6, +8, …
      • Decreasing step:  +10, +8, +6, +4, …
      • Alternating add/subtract: +5, -2, +5, -2, …
      • Multiply‑then‑add: ×2+1, ×2+1, …

    Returns:
        Standard puzzle dict.
    """
    length = 6

    pattern_type = random.choice(['increasing_step', 'alternating', 'mult_add'])

    if pattern_type == 'increasing_step':
        # Differences grow: +2, +4, +6, +8, …
        base_step = random.randint(1, 5) if difficulty in ('beginner', 'intermediate') else random.randint(2, 10)
        start = random.randint(1, 20)
        seq = [start]
        for i in range(1, length):
            seq.append(seq[-1] + base_step * i)
        hint = f"The differences between terms increase by {base_step} each time."
        diffs = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
        explanation = f"Differences: {', '.join(map(str, diffs))}. Each grows by {base_step}."

    elif pattern_type == 'alternating':
        # Alternating: +a, -b, +a, -b, …
        a_step = random.randint(3, 15)
        b_step = random.randint(1, a_step - 1)  # ensure net positive
        start = random.randint(1, 30)
        seq = [start]
        for i in range(1, length):
            if i % 2 == 1:
                seq.append(seq[-1] + a_step)
            else:
                seq.append(seq[-1] - b_step)
        hint = f"The pattern alternates: +{a_step}, then -{b_step}."
        explanation = f"Alternating pattern: +{a_step}, -{b_step}, +{a_step}, -{b_step},…"

    else:  # mult_add
        # Each term = previous × multiplier + addend
        multiplier = random.randint(2, 3)
        addend = random.randint(1, 5)
        start = random.randint(1, 5)
        seq = [start]
        for _ in range(1, length):
            seq.append(seq[-1] * multiplier + addend)
        hint = f"Try: previous number × {multiplier} + {addend}."
        explanation = f"Rule: next = prev × {multiplier} + {addend}."

    missing_idx = random.randint(1, length - 1)
    answer = seq[missing_idx]
    display = _format_sequence(seq, missing_idx)

    return _make(
        question=f"Find the missing number in the sequence: {display}",
        answer=answer,
        hint=hint,
        category='custom_pattern',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 8. Mixed Sequence ─────────────────────────────────────────────────────────

def generate_mixed_sequence(difficulty='beginner'):
    """Randomly pick an appropriate sequence type based on difficulty.

    beginner     → arithmetic, custom_pattern
    intermediate → arithmetic, geometric, fibonacci, square, triangular
    advanced+    → all types including cube

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        generators = [
            generate_arithmetic_sequence,
            generate_custom_pattern,
        ]
    elif difficulty == 'intermediate':
        generators = [
            generate_arithmetic_sequence,
            generate_geometric_sequence,
            generate_fibonacci_like,
            generate_square_sequence,
            generate_triangular_sequence,
            generate_custom_pattern,
        ]
    else:  # advanced, expert, master
        generators = [
            generate_arithmetic_sequence,
            generate_geometric_sequence,
            generate_fibonacci_like,
            generate_square_sequence,
            generate_cube_sequence,
            generate_triangular_sequence,
            generate_custom_pattern,
        ]

    return random.choice(generators)(difficulty)
