"""
puzzles/geometry.py — Quantum Odyssey: The Arithmetic Saga
===========================================================

Geometry puzzle generators for Chapter 4.
Every function returns a standardized dictionary with keys:
    question, answer, hint, category, difficulty, explanation

All problems are generated procedurally with random numbers so they
never repeat.
"""

import random
import math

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


_DIFFICULTY_DIM_RANGES = {
    'beginner': (1, 15),
    'intermediate': (5, 50),
    'advanced': (10, 100),
    'expert': (20, 200),
    'master': (50, 500),
}


def _dim_range(difficulty):
    """Return the (low, high) range for shape dimensions."""
    return _DIFFICULTY_DIM_RANGES.get(difficulty, _DIFFICULTY_DIM_RANGES['beginner'])


# ─── 1. Area of Rectangle ──────────────────────────────────────────────────────

def generate_area_rectangle(difficulty='beginner'):
    """Generate an 'area of rectangle' problem.

    Area = length × width.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _dim_range(difficulty)
    length = random.randint(lo, hi)
    width = random.randint(lo, hi)
    result = length * width

    hint = "Area of a rectangle = length × width."
    explanation = f"Area = {length} × {width} = {result}"

    return _make(
        question=f"Find the area of a rectangle with length {length} and width {width}.",
        answer=result,
        hint=hint,
        category='area_rectangle',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 2. Area of Triangle ───────────────────────────────────────────────────────

def generate_area_triangle(difficulty='beginner'):
    """Generate an 'area of triangle' problem.

    Area = (base × height) / 2.
    Base and height are chosen so the area is a whole number.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _dim_range(difficulty)

    # Ensure even product → integer area
    base = random.randint(lo, hi)
    height = random.randint(lo, hi)
    # Make at least one even so area is integer
    if base % 2 != 0 and height % 2 != 0:
        base += 1

    result = (base * height) // 2

    hint = "Area of a triangle = (base × height) ÷ 2."
    explanation = f"Area = ({base} × {height}) ÷ 2 = {base * height} ÷ 2 = {result}"

    return _make(
        question=f"Find the area of a triangle with base {base} and height {height}.",
        answer=result,
        hint=hint,
        category='area_triangle',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 3. Area of Circle ─────────────────────────────────────────────────────────

def generate_area_circle(difficulty='intermediate'):
    """Generate an 'area of circle' problem.

    Area = π × r².  Uses π = 3.14.  Answer rounded to nearest integer.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _dim_range(difficulty)
    r = random.randint(max(lo, 1), min(hi, 100))  # cap radius to keep numbers reasonable

    area_exact = 3.14 * r * r
    result = round(area_exact)

    hint = "Area of a circle = π × r². Use π ≈ 3.14."
    explanation = f"Area = 3.14 × {r}² = 3.14 × {r * r} = {area_exact:.2f} ≈ {result}"

    return _make(
        question=f"Find the area of a circle with radius {r}. (Round to the nearest integer, use π = 3.14)",
        answer=result,
        hint=hint,
        category='area_circle',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 4. Perimeter ──────────────────────────────────────────────────────────────

def generate_perimeter(difficulty='beginner'):
    """Generate a perimeter problem for a rectangle, square, or triangle.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _dim_range(difficulty)
    shape = random.choice(['rectangle', 'square', 'triangle'])

    if shape == 'rectangle':
        length = random.randint(lo, hi)
        width = random.randint(lo, hi)
        result = 2 * (length + width)
        question = f"Find the perimeter of a rectangle with length {length} and width {width}."
        hint = "Perimeter of a rectangle = 2 × (length + width)."
        explanation = f"Perimeter = 2 × ({length} + {width}) = 2 × {length + width} = {result}"

    elif shape == 'square':
        side = random.randint(lo, hi)
        result = 4 * side
        question = f"Find the perimeter of a square with side length {side}."
        hint = "Perimeter of a square = 4 × side."
        explanation = f"Perimeter = 4 × {side} = {result}"

    else:  # triangle
        a = random.randint(lo, hi)
        b = random.randint(lo, hi)
        # Ensure valid triangle (c < a + b)
        c_max = min(a + b - 1, hi)
        c_min = max(abs(a - b) + 1, lo)
        if c_min > c_max:
            c_min, c_max = lo, hi
        c = random.randint(c_min, c_max)
        result = a + b + c
        question = f"Find the perimeter of a triangle with sides {a}, {b}, and {c}."
        hint = "Perimeter of a triangle = sum of all three sides."
        explanation = f"Perimeter = {a} + {b} + {c} = {result}"

    return _make(
        question=question,
        answer=result,
        hint=hint,
        category='perimeter',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 5. Angle Sum ──────────────────────────────────────────────────────────────

def generate_angle_sum(difficulty='beginner'):
    """Generate a 'find the missing angle in a triangle' problem.

    The three angles of a triangle sum to 180°.

    Returns:
        Standard puzzle dict.
    """
    # Pick two angles such that the third is positive
    if difficulty == 'beginner':
        a = random.randint(20, 80)
        b = random.randint(20, min(80, 179 - a - 10))
    else:
        a = random.randint(10, 120)
        b = random.randint(10, min(120, 179 - a - 5))

    c = 180 - a - b

    hint = "The three angles in a triangle always add up to 180°."
    explanation = f"Third angle = 180° - {a}° - {b}° = {c}°"

    return _make(
        question=f"A triangle has angles of {a}° and {b}°. What is the third angle?",
        answer=c,
        hint=hint,
        category='angle_sum',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 6. Pythagorean Theorem ────────────────────────────────────────────────────

def generate_pythagorean(difficulty='intermediate'):
    """Generate a Pythagorean theorem problem: find the hypotenuse.

    c = √(a² + b²), rounded to the nearest integer.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _dim_range(difficulty)

    # Optionally use a Pythagorean triple for cleaner answers
    triples = [
        (3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25),
        (6, 8, 10), (9, 12, 15), (12, 16, 20), (15, 20, 25),
        (20, 21, 29), (9, 40, 41),
    ]

    use_triple = random.choice([True, False])

    if use_triple:
        a, b, exact_c = random.choice(triples)
        # Scale if difficulty warrants bigger numbers
        if difficulty in ('advanced', 'expert', 'master'):
            scale = random.randint(2, 5)
            a *= scale
            b *= scale
            exact_c *= scale
        result = exact_c
    else:
        a = random.randint(max(lo, 1), min(hi, 100))
        b = random.randint(max(lo, 1), min(hi, 100))
        exact_c = math.sqrt(a * a + b * b)
        result = round(exact_c)

    hint = "Pythagorean theorem: c² = a² + b².  So c = √(a² + b²)."
    explanation = (f"c = √({a}² + {b}²) = √({a * a} + {b * b}) = √{a * a + b * b} "
                   f"= {exact_c if isinstance(exact_c, int) else f'{exact_c:.2f}'} ≈ {result}")

    return _make(
        question=f"A right triangle has legs of length {a} and {b}. Find the hypotenuse. (Round to the nearest integer)",
        answer=result,
        hint=hint,
        category='pythagorean',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 7. Volume of a Box ────────────────────────────────────────────────────────

def generate_volume_box(difficulty='intermediate'):
    """Generate a 'volume of a box (rectangular prism)' problem.

    Volume = length × width × height.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _dim_range(difficulty)
    length = random.randint(lo, hi)
    width = random.randint(lo, hi)
    height = random.randint(lo, hi)
    result = length * width * height

    hint = "Volume of a box = length × width × height."
    explanation = f"Volume = {length} × {width} × {height} = {result}"

    return _make(
        question=f"Find the volume of a box with dimensions {length} × {width} × {height}.",
        answer=result,
        hint=hint,
        category='volume_box',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 8. Mixed Geometry ─────────────────────────────────────────────────────────

def generate_mixed_geometry(difficulty='beginner'):
    """Randomly pick a geometry puzzle appropriate for the difficulty.

    beginner     → area_rectangle, area_triangle, perimeter, angle_sum
    intermediate → adds area_circle, pythagorean, volume_box
    advanced+    → all types

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        generators = [
            generate_area_rectangle,
            generate_area_triangle,
            generate_perimeter,
            generate_angle_sum,
        ]
    elif difficulty == 'intermediate':
        generators = [
            generate_area_rectangle,
            generate_area_triangle,
            generate_area_circle,
            generate_perimeter,
            generate_angle_sum,
            generate_pythagorean,
            generate_volume_box,
        ]
    else:
        generators = [
            generate_area_rectangle,
            generate_area_triangle,
            generate_area_circle,
            generate_perimeter,
            generate_angle_sum,
            generate_pythagorean,
            generate_volume_box,
        ]

    return random.choice(generators)(difficulty)
