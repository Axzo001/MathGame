"""
puzzles/arithmetic.py — Quantum Odyssey: The Arithmetic Saga
=============================================================

Basic arithmetic problem generators for Chapter 1 (elementary level).
Every function returns a standardized dictionary with keys:
    question, answer, hint, category, difficulty, explanation

All problems are generated procedurally with random numbers so they
never repeat.
"""

import random

# ─── Difficulty Ranges ──────────────────────────────────────────────────────────

DIFFICULTY_RANGES = {
    'beginner': (1, 20),
    'intermediate': (10, 100),
    'advanced': (50, 500),
    'expert': (100, 1000),
    'master': (500, 9999),
}

# ─── Helpers ────────────────────────────────────────────────────────────────────

def _range(difficulty):
    """Return the (low, high) range for the given difficulty."""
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


# ─── 1. Addition ────────────────────────────────────────────────────────────────

def generate_addition(difficulty='beginner'):
    """Generate an addition problem a + b = ?

    Args:
        difficulty: One of 'beginner', 'intermediate', 'advanced',
                    'expert', 'master'.

    Returns:
        dict with question, answer, hint, category, difficulty, explanation.
    """
    lo, hi = _range(difficulty)
    a = random.randint(lo, hi)
    b = random.randint(lo, hi)
    result = a + b

    # Build a friendly hint
    if difficulty in ('beginner', 'intermediate'):
        # Round‑and‑adjust strategy
        rounded = round(a, -1)
        diff = a - rounded
        hint = (f"Try rounding {a} to {rounded}, then add {b} to get "
                f"{rounded + b}, and adjust by {diff}.")
    else:
        hint = "Break the numbers into place values and add each column."

    explanation = f"{a} + {b} = {result}"

    return _make(
        question=f"What is {a} + {b}?",
        answer=result,
        hint=hint,
        category='addition',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 2. Subtraction ────────────────────────────────────────────────────────────

def generate_subtraction(difficulty='beginner'):
    """Generate a subtraction problem a - b = ? (positive result for
    beginner/intermediate).

    Args:
        difficulty: Difficulty level string.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _range(difficulty)
    a = random.randint(lo, hi)
    b = random.randint(lo, hi)

    # Guarantee positive result for easier difficulties
    if difficulty in ('beginner', 'intermediate'):
        if a < b:
            a, b = b, a

    result = a - b

    if difficulty in ('beginner', 'intermediate'):
        hint = f"Count down from {a} by subtracting {b}."
    else:
        hint = "Subtract column by column from right to left, borrowing when needed."

    explanation = f"{a} - {b} = {result}"

    return _make(
        question=f"What is {a} - {b}?",
        answer=result,
        hint=hint,
        category='subtraction',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 3. Multiplication ─────────────────────────────────────────────────────────

def generate_multiplication(difficulty='beginner'):
    """Generate a multiplication problem a × b = ?

    Difficulty controls the size of each operand:
        beginner     – single digit × single digit
        intermediate – two-digit × single digit
        advanced     – two-digit × two-digit
        expert       – three-digit × single digit
        master       – three-digit × two-digit

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        a = random.randint(2, 9)
        b = random.randint(2, 9)
    elif difficulty == 'intermediate':
        a = random.randint(10, 99)
        b = random.randint(2, 9)
    elif difficulty == 'advanced':
        a = random.randint(10, 99)
        b = random.randint(10, 99)
    elif difficulty == 'expert':
        a = random.randint(100, 999)
        b = random.randint(2, 9)
    else:  # master
        a = random.randint(100, 999)
        b = random.randint(10, 99)

    result = a * b

    if difficulty == 'beginner':
        hint = f"Think of {a} groups of {b} objects."
    elif difficulty in ('intermediate', 'advanced'):
        hint = (f"Break {a} into {a // 10 * 10} + {a % 10}, multiply each "
                f"part by {b}, then add the results.")
    else:
        hint = "Use long multiplication: multiply by each digit and add the partial products."

    explanation = f"{a} × {b} = {result}"

    return _make(
        question=f"What is {a} × {b}?",
        answer=result,
        hint=hint,
        category='multiplication',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 4. Division ────────────────────────────────────────────────────────────────

def generate_division(difficulty='beginner'):
    """Generate a division problem a ÷ b = ? with a clean integer result.

    The dividend is constructed as b * result so the answer is always
    a whole number.

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        b = random.randint(2, 9)
        result = random.randint(1, 10)
    elif difficulty == 'intermediate':
        b = random.randint(2, 12)
        result = random.randint(2, 20)
    elif difficulty == 'advanced':
        b = random.randint(2, 20)
        result = random.randint(5, 50)
    elif difficulty == 'expert':
        b = random.randint(5, 50)
        result = random.randint(10, 100)
    else:  # master
        b = random.randint(10, 99)
        result = random.randint(10, 200)

    a = b * result

    hint = f"Think: what number times {b} equals {a}?"
    explanation = f"{a} ÷ {b} = {result}"

    return _make(
        question=f"What is {a} ÷ {b}?",
        answer=result,
        hint=hint,
        category='division',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 5. Order of Operations ────────────────────────────────────────────────────

def generate_order_of_operations(difficulty='intermediate'):
    """Generate a problem that requires PEMDAS / order‑of‑operations.

    beginner     – two operations, no parentheses
    intermediate – two operations, may include parentheses
    advanced+    – three operations with parentheses

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        # e.g. a + b × c
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        c = random.randint(2, 9)
        op = random.choice(['+', '-'])
        if op == '+':
            question_str = f"{a} + {b} × {c}"
            result = a + b * c
            explanation = (f"Multiplication first: {b} × {c} = {b * c}, "
                           f"then {a} + {b * c} = {result}")
        else:
            # Make sure result is non‑negative
            product = b * c
            a = random.randint(product, product + 20)
            question_str = f"{a} - {b} × {c}"
            result = a - product
            explanation = (f"Multiplication first: {b} × {c} = {product}, "
                           f"then {a} - {product} = {result}")

    elif difficulty == 'intermediate':
        # e.g. (a + b) × c   or   a × b + c
        use_parens = random.choice([True, False])
        a = random.randint(1, 15)
        b = random.randint(1, 15)
        c = random.randint(2, 9)
        if use_parens:
            question_str = f"({a} + {b}) × {c}"
            result = (a + b) * c
            explanation = (f"Parentheses first: {a} + {b} = {a + b}, "
                           f"then {a + b} × {c} = {result}")
        else:
            question_str = f"{a} × {b} + {c}"
            result = a * b + c
            explanation = (f"Multiplication first: {a} × {b} = {a * b}, "
                           f"then {a * b} + {c} = {result}")

    else:  # advanced, expert, master
        # e.g. (a + b) × c - d   or   a × (b + c) - d
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        c = random.randint(2, 10)
        d = random.randint(1, 15)
        template = random.choice([1, 2, 3])
        if template == 1:
            question_str = f"({a} + {b}) × {c} - {d}"
            result = (a + b) * c - d
            inner = a + b
            explanation = (f"Parentheses: {a} + {b} = {inner}, "
                           f"multiply: {inner} × {c} = {inner * c}, "
                           f"subtract: {inner * c} - {d} = {result}")
        elif template == 2:
            question_str = f"{a} × ({b} + {c}) - {d}"
            result = a * (b + c) - d
            inner = b + c
            explanation = (f"Parentheses: {b} + {c} = {inner}, "
                           f"multiply: {a} × {inner} = {a * inner}, "
                           f"subtract: {a * inner} - {d} = {result}")
        else:
            question_str = f"{a} + {b} × {c} - {d}"
            result = a + b * c - d
            product = b * c
            explanation = (f"Multiplication first: {b} × {c} = {product}, "
                           f"then {a} + {product} = {a + product}, "
                           f"then {a + product} - {d} = {result}")

    hint = "Remember PEMDAS: Parentheses, Exponents, Multiplication/Division, Addition/Subtraction."

    return _make(
        question=f"What is {question_str}?",
        answer=result,
        hint=hint,
        category='order_of_operations',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 6. Mixed ──────────────────────────────────────────────────────────────────

def generate_mixed(difficulty='beginner'):
    """Randomly pick one of the basic arithmetic generators.

    Returns:
        Standard puzzle dict.
    """
    generators = [
        generate_addition,
        generate_subtraction,
        generate_multiplication,
        generate_division,
    ]
    # Include order of operations for intermediate and up
    if difficulty not in ('beginner',):
        generators.append(generate_order_of_operations)
    return random.choice(generators)(difficulty)


# ─── 7. Word Problems ──────────────────────────────────────────────────────────

_WORD_PROBLEM_TEMPLATES = [
    # ---- Addition templates ----
    {
        'template': "{name} has {a} {item} and buys {b} more. How many {item} does {name} have now?",
        'op': 'add',
    },
    {
        'template': "{name} found {a} {item} in the morning and {b} {item} in the afternoon. How many {item} did {name} find in total?",
        'op': 'add',
    },
    {
        'template': "A store had {a} {item} on the shelf and received a shipment of {b} more. How many {item} are on the shelf now?",
        'op': 'add',
    },
    # ---- Subtraction templates ----
    {
        'template': "{name} had {a} {item} and gave away {b}. How many {item} does {name} have left?",
        'op': 'sub',
    },
    {
        'template': "There were {a} {item} in a basket. {name} took {b} of them. How many {item} are left?",
        'op': 'sub',
    },
    # ---- Multiplication templates ----
    {
        'template': "{name} has {a} bags with {b} {item} in each bag. How many {item} does {name} have in total?",
        'op': 'mul',
    },
    {
        'template': "Each row in a garden has {a} {item}. If there are {b} rows, how many {item} are there altogether?",
        'op': 'mul',
    },
    {
        'template': "{name} reads {a} pages every day for {b} days. How many pages does {name} read in total?",
        'op': 'mul',
    },
    # ---- Division templates ----
    {
        'template': "{name} has {a} {item} and wants to share them equally among {b} friends. How many {item} does each friend get?",
        'op': 'div',
    },
    {
        'template': "A box contains {a} {item}. If they are packed into groups of {b}, how many groups are there?",
        'op': 'div',
    },
]

_NAMES = [
    'Alex', 'Jordan', 'Sam', 'Taylor', 'Morgan', 'Riley', 'Casey',
    'Quinn', 'Avery', 'Dakota', 'Skyler', 'Jamie', 'Reese', 'Finley',
]

_ITEMS = [
    'apples', 'books', 'stickers', 'marbles', 'cookies', 'pencils',
    'stars', 'toy cars', 'balloons', 'coins', 'shells', 'flowers',
]


def generate_word_problem(difficulty='beginner'):
    """Generate an arithmetic word problem from randomized templates.

    At least 10 distinct templates covering add / sub / mul / div.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _range(difficulty)
    template_info = random.choice(_WORD_PROBLEM_TEMPLATES)
    op = template_info['op']
    name = random.choice(_NAMES)
    item = random.choice(_ITEMS)

    if op == 'add':
        a = random.randint(lo, hi)
        b = random.randint(lo, hi)
        result = a + b
        explanation = f"{a} + {b} = {result}"
    elif op == 'sub':
        a = random.randint(lo, hi)
        b = random.randint(lo, min(a, hi))  # keep result non‑negative
        result = a - b
        explanation = f"{a} - {b} = {result}"
    elif op == 'mul':
        # Keep factors reasonable for word problems
        a = random.randint(2, max(2, hi // 10))
        b = random.randint(2, max(2, hi // 10))
        result = a * b
        explanation = f"{a} × {b} = {result}"
    else:  # div
        b = random.randint(2, max(2, hi // 10))
        result = random.randint(1, max(1, hi // 10))
        a = b * result
        explanation = f"{a} ÷ {b} = {result}"

    question = template_info['template'].format(name=name, a=a, b=b, item=item)
    hint = f"This is a{'n' if op == 'add' else ''} {{'add': 'addition', 'sub': 'subtraction', 'mul': 'multiplication', 'div': 'division'}}['{op}'] problem."

    # Cleaner hint
    op_word = {'add': 'addition', 'sub': 'subtraction',
               'mul': 'multiplication', 'div': 'division'}[op]
    hint = f"This is a {op_word} problem."

    return _make(
        question=question,
        answer=result,
        hint=hint,
        category='word_problem',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 8. Comparison ─────────────────────────────────────────────────────────────

def generate_comparison(difficulty='beginner'):
    """Generate a comparison problem: which expression is larger?

    Returns:
        Standard puzzle dict.  Answer is the larger computed value.
    """
    lo, hi = _range(difficulty)

    a = random.randint(lo, hi)
    b = random.randint(2, 9)
    c = random.randint(lo, hi)
    d = random.randint(lo, hi)

    left = a * b
    right = c + d

    # Avoid ties
    while left == right:
        d += 1
        right = c + d

    larger = max(left, right)
    explanation = f"{a} × {b} = {left} and {c} + {d} = {right}. The larger value is {larger}."
    hint = "Compute each expression separately, then compare."

    return _make(
        question=f"Which is larger: {a} × {b} or {c} + {d}? (Enter the larger value)",
        answer=larger,
        hint=hint,
        category='comparison',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 9. Estimation ─────────────────────────────────────────────────────────────

def generate_estimation(difficulty='intermediate'):
    """Generate a rounding / estimation problem.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _range(difficulty)

    if difficulty in ('beginner', 'intermediate'):
        place = random.choice([10, 100])
    elif difficulty == 'advanced':
        place = random.choice([10, 100, 1000])
    else:
        place = random.choice([100, 1000])

    # Ensure the number is large enough for the rounding place to matter
    minimum = place + 1
    number = random.randint(max(lo, minimum), max(hi, minimum + 100))
    result = round(number / place) * place

    place_word = {10: 'ten', 100: 'hundred', 1000: 'thousand'}[place]
    hint = f"Look at the digit in the ones/{place_word}s place to decide whether to round up or down."
    explanation = f"{number} rounded to the nearest {place} is {result}."

    return _make(
        question=f"Round {number} to the nearest {place}.",
        answer=result,
        hint=hint,
        category='estimation',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 10. Mental Math ───────────────────────────────────────────────────────────

def generate_mental_math(difficulty='beginner'):
    """Generate a rapid‑fire mental math problem optimized for speed.

    Uses friendly numbers and simple patterns.

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        style = random.choice(['doubles', 'add_ten', 'simple_mult', 'complement'])
    elif difficulty == 'intermediate':
        style = random.choice(['doubles', 'near_ten_mult', 'add_hundred', 'halves'])
    else:
        style = random.choice(['near_ten_mult', 'add_hundred', 'big_doubles', 'square_small'])

    if style == 'doubles':
        n = random.randint(2, 50)
        question_str = f"{n} + {n}"
        result = n * 2
        explanation = f"Double {n} = {result}"
        hint = f"Doubling: {n} × 2."

    elif style == 'add_ten':
        n = random.randint(1, 99)
        question_str = f"{n} + 10"
        result = n + 10
        explanation = f"{n} + 10 = {result}"
        hint = "Adding 10 just increases the tens digit by 1."

    elif style == 'simple_mult':
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        question_str = f"{a} × {b}"
        result = a * b
        explanation = f"{a} × {b} = {result}"
        hint = "Use your times tables!"

    elif style == 'complement':
        # What do you add to n to get 100?
        n = random.randint(10, 90)
        result = 100 - n
        question_str = f"100 - {n}"
        explanation = f"100 - {n} = {result}"
        hint = f"What plus {n} equals 100?"

    elif style == 'near_ten_mult':
        # Multiply by 9 using the ×10 - n trick
        n = random.randint(2, 12)
        question_str = f"{n} × 9"
        result = n * 9
        explanation = f"{n} × 9 = {n} × 10 - {n} = {n * 10} - {n} = {result}"
        hint = f"Trick: {n} × 10 = {n * 10}, then subtract {n}."

    elif style == 'add_hundred':
        n = random.randint(10, 999)
        question_str = f"{n} + 100"
        result = n + 100
        explanation = f"{n} + 100 = {result}"
        hint = "Adding 100 increases the hundreds digit by 1."

    elif style == 'halves':
        n = random.choice([i * 2 for i in range(5, 100)])
        question_str = f"{n} ÷ 2"
        result = n // 2
        explanation = f"Half of {n} = {result}"
        hint = f"What number doubled gives {n}?"

    elif style == 'big_doubles':
        n = random.randint(50, 500)
        question_str = f"{n} + {n}"
        result = n * 2
        explanation = f"Double {n} = {result}"
        hint = f"Double: {n} × 2."

    elif style == 'square_small':
        n = random.randint(2, 15)
        question_str = f"{n}²"
        result = n * n
        explanation = f"{n}² = {n} × {n} = {result}"
        hint = f"Multiply {n} by itself."

    else:
        # Fallback
        return generate_addition(difficulty)

    return _make(
        question=f"Quick! What is {question_str}?",
        answer=result,
        hint=hint,
        category='mental_math',
        difficulty=difficulty,
        explanation=explanation,
    )
