"""
puzzles/algebra.py — Quantum Odyssey: The Arithmetic Saga
==========================================================

Algebra puzzle generators for Chapter 3 (and simpler forms in Chapter 1).
Every function returns a standardized dictionary with keys:
    question, answer, hint, category, difficulty, explanation

All problems are generated procedurally with random numbers so they
never repeat.
"""

import random

# ─── Helpers ────────────────────────────────────────────────────────────────────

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


# ─── 1. Solve for x  (one‑step: ax + b = c) ───────────────────────────────────

def generate_solve_for_x(difficulty='beginner'):
    """Generate a linear equation  ax + b = c  and ask for x.

    The equation is constructed so that x is always an integer.

    Difficulty controls coefficient ranges:
        beginner     – a in 1‥5,  x in 1‥10
        intermediate – a in 1‥10, x in -10‥20
        advanced     – a in 2‥15, x in -20‥50
        expert       – a in 2‥25, x in -50‥100
        master       – a in 2‥50, x in -100‥200

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        a = random.randint(1, 5)
        x = random.randint(1, 10)
        b = random.randint(0, 20)
    elif difficulty == 'intermediate':
        a = random.randint(1, 10)
        x = random.randint(-10, 20)
        b = random.randint(-15, 30)
    elif difficulty == 'advanced':
        a = random.randint(2, 15)
        x = random.randint(-20, 50)
        b = random.randint(-30, 50)
    elif difficulty == 'expert':
        a = random.randint(2, 25)
        x = random.randint(-50, 100)
        b = random.randint(-50, 100)
    else:  # master
        a = random.randint(2, 50)
        x = random.randint(-100, 200)
        b = random.randint(-100, 200)

    c = a * x + b

    # Format the equation nicely
    b_str = f" + {b}" if b >= 0 else f" - {abs(b)}"
    equation = f"{a}x{b_str} = {c}"

    hint = f"Subtract {b} from both sides, then divide by {a}."
    explanation = (f"{equation}\n"
                   f"  {a}x = {c} - {b} = {c - b}\n"
                   f"  x = {c - b} / {a} = {x}")

    return _make(
        question=f"Solve for x:  {equation}",
        answer=x,
        hint=hint,
        category='solve_for_x',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 2. Two‑step equation  (ax + b = cx + d) ──────────────────────────────────

def generate_two_step_equation(difficulty='intermediate'):
    """Generate a two‑step equation  ax + b = cx + d  and ask for x.

    Constructed so a ≠ c and x is always an integer.

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        x = random.randint(1, 15)
        a = random.randint(2, 8)
        c = random.randint(1, a - 1)  # ensure a > c so division is positive
        b = random.randint(0, 20)
    elif difficulty == 'advanced':
        x = random.randint(-10, 30)
        a = random.randint(2, 15)
        c = random.randint(1, a - 1)
        b = random.randint(-20, 40)
    else:
        x = random.randint(-20, 50)
        a = random.randint(3, 25)
        c = random.randint(1, a - 1)
        b = random.randint(-30, 60)

    # d is computed so the equation is consistent
    d = a * x + b - c * x  # from ax + b = cx + d → d = (a-c)x + b

    # Format
    b_str = f" + {b}" if b >= 0 else f" - {abs(b)}"
    d_str = f" + {d}" if d >= 0 else f" - {abs(d)}"
    equation = f"{a}x{b_str} = {c}x{d_str}"

    diff_coeff = a - c
    rhs = d - b
    hint = f"Move x‑terms to one side: ({a} - {c})x = {d} - {b}."
    explanation = (f"{equation}\n"
                   f"  ({a} - {c})x = {d} - {b}\n"
                   f"  {diff_coeff}x = {rhs}\n"
                   f"  x = {rhs} / {diff_coeff} = {x}")

    return _make(
        question=f"Solve for x:  {equation}",
        answer=x,
        hint=hint,
        category='two_step_equation',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 3. Evaluate Expression ────────────────────────────────────────────────────

def generate_evaluate_expression(difficulty='beginner'):
    """Generate an 'If x = val, what is expression?' puzzle.

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        x_val = random.randint(1, 10)
        templates = [
            (f"{random.randint(1, 5)}x + {random.randint(1, 10)}",
             lambda a, b, x: a * x + b),
            (f"x + {random.randint(1, 20)}",
             lambda a, b, x: x + b),
            (f"{random.randint(2, 5)} × x",
             lambda a, b, x: a * x),
        ]
    elif difficulty in ('intermediate', 'advanced'):
        x_val = random.randint(-10, 20)
        templates = [
            (f"{random.randint(1, 10)}x + {random.randint(1, 30)}",
             lambda a, b, x: a * x + b),
            (f"{random.randint(2, 8)}x - {random.randint(1, 15)}",
             lambda a, b, x: a * x - b),
            (f"x² + {random.randint(1, 10)}",
             lambda a, b, x: x * x + b),
        ]
    else:
        x_val = random.randint(-20, 30)
        templates = [
            (f"{random.randint(2, 15)}x + {random.randint(1, 50)}",
             lambda a, b, x: a * x + b),
            (f"{random.randint(2, 10)}x² - {random.randint(1, 20)}",
             lambda a, b, x: a * x * x - b),
        ]

    # We need a cleaner approach—generate coefficients then build the string
    # The lambda templates above are tricky to use, so let's generate directly:
    style = random.choice(['linear', 'linear_sub', 'square'])

    if difficulty == 'beginner':
        x_val = random.randint(1, 10)
    elif difficulty in ('intermediate', 'advanced'):
        x_val = random.randint(-5, 15)
    else:
        x_val = random.randint(-10, 20)

    if style == 'linear':
        a = random.randint(1, 10 if difficulty != 'beginner' else 5)
        b = random.randint(1, 20 if difficulty != 'beginner' else 10)
        expr_str = f"{a}x + {b}"
        result = a * x_val + b
        explanation = f"If x = {x_val}: {a}({x_val}) + {b} = {a * x_val} + {b} = {result}"

    elif style == 'linear_sub':
        a = random.randint(1, 10 if difficulty != 'beginner' else 5)
        b = random.randint(1, 15 if difficulty != 'beginner' else 8)
        expr_str = f"{a}x - {b}"
        result = a * x_val - b
        explanation = f"If x = {x_val}: {a}({x_val}) - {b} = {a * x_val} - {b} = {result}"

    else:  # square (only for intermediate+)
        if difficulty == 'beginner':
            # Fall back to simple linear
            a = random.randint(2, 5)
            expr_str = f"{a} × x"
            result = a * x_val
            explanation = f"If x = {x_val}: {a} × {x_val} = {result}"
        else:
            b = random.randint(1, 10)
            expr_str = f"x² + {b}"
            result = x_val * x_val + b
            explanation = f"If x = {x_val}: {x_val}² + {b} = {x_val * x_val} + {b} = {result}"

    hint = f"Substitute x = {x_val} into the expression and compute."

    return _make(
        question=f"If x = {x_val}, what is {expr_str}?",
        answer=result,
        hint=hint,
        category='evaluate_expression',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 4. Inequality ─────────────────────────────────────────────────────────────

def generate_inequality(difficulty='intermediate'):
    """Generate an inequality  ax + b > c  and ask for the smallest integer x.

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        a = random.randint(1, 8)
        b = random.randint(0, 20)
        c = random.randint(b + 1, b + 50)
    elif difficulty == 'advanced':
        a = random.randint(2, 15)
        b = random.randint(-10, 30)
        c = random.randint(b + 1, b + 80)
    else:
        a = random.randint(2, 25)
        b = random.randint(-20, 50)
        c = random.randint(b + 1, b + 120)

    # ax + b > c  →  x > (c - b) / a
    # Smallest integer x = floor((c - b) / a) + 1
    threshold = (c - b) / a
    # Use integer math carefully
    if (c - b) % a == 0:
        smallest_x = (c - b) // a + 1
    else:
        smallest_x = (c - b) // a + (1 if (c - b) > 0 else 0)
        # More precise: ceil of threshold if positive
        import math as _math
        smallest_x = _math.floor(threshold) + 1

    b_str = f" + {b}" if b >= 0 else f" - {abs(b)}"
    inequality = f"{a}x{b_str} > {c}"

    hint = f"Isolate x: subtract {b} from both sides, then divide by {a}."
    explanation = (f"{inequality}\n"
                   f"  {a}x > {c} - {b} = {c - b}\n"
                   f"  x > {c - b}/{a} = {(c - b) / a:.2f}\n"
                   f"  Smallest integer x = {smallest_x}")

    return _make(
        question=f"Solve: {inequality}. What is the smallest integer value of x?",
        answer=smallest_x,
        hint=hint,
        category='inequality',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 5. Simultaneous Equations (simple) ────────────────────────────────────────

def generate_simultaneous_simple(difficulty='advanced'):
    """Generate a simple system:  x + y = A,  x - y = B.  Ask for x.

    Constructed so x and y are integers (A+B must be even).

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        x = random.randint(1, 15)
        y = random.randint(1, 10)
    elif difficulty == 'advanced':
        x = random.randint(-10, 30)
        y = random.randint(-10, 20)
    else:
        x = random.randint(-30, 50)
        y = random.randint(-20, 40)

    a_val = x + y
    b_val = x - y

    hint = "Add the two equations together: (x+y) + (x-y) = 2x."
    explanation = (f"x + y = {a_val}\n"
                   f"x - y = {b_val}\n"
                   f"Adding: 2x = {a_val} + {b_val} = {a_val + b_val}\n"
                   f"x = {(a_val + b_val) // 2}")

    return _make(
        question=f"If x + y = {a_val} and x - y = {b_val}, find x.",
        answer=x,
        hint=hint,
        category='simultaneous_simple',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 6. Quadratic (simple) ─────────────────────────────────────────────────────

def generate_quadratic_simple(difficulty='advanced'):
    """Generate  x² = perfect_square,  ask for positive x.

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        x = random.randint(1, 12)
    elif difficulty == 'advanced':
        x = random.randint(2, 20)
    else:
        x = random.randint(5, 30)

    perfect_square = x * x

    hint = "Find a number that, when multiplied by itself, gives the value."
    explanation = f"x² = {perfect_square}  →  x = √{perfect_square} = {x}"

    return _make(
        question=f"x² = {perfect_square}. Find the positive value of x.",
        answer=x,
        hint=hint,
        category='quadratic_simple',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 7. Mixed Algebra ──────────────────────────────────────────────────────────

def generate_mixed_algebra(difficulty='beginner'):
    """Randomly pick an algebra puzzle appropriate for the difficulty.

    beginner     → solve_for_x, evaluate_expression
    intermediate → adds two_step, inequality
    advanced+    → adds simultaneous, quadratic

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        generators = [
            generate_solve_for_x,
            generate_evaluate_expression,
        ]
    elif difficulty == 'intermediate':
        generators = [
            generate_solve_for_x,
            generate_two_step_equation,
            generate_evaluate_expression,
            generate_inequality,
        ]
    else:  # advanced, expert, master
        generators = [
            generate_solve_for_x,
            generate_two_step_equation,
            generate_evaluate_expression,
            generate_inequality,
            generate_simultaneous_simple,
            generate_quadratic_simple,
        ]

    return random.choice(generators)(difficulty)
