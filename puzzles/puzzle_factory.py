#!/usr/bin/env python3
"""
puzzles/puzzle_factory.py — Quantum Odyssey: The Arithmetic Saga
==================================================================
Procedural puzzle generator factory.

Routes puzzle generation requests to the appropriate specialized modules
based on player difficulty levels (beginner, intermediate, advanced, expert, master)
and game zones/chapters.
"""

import random

# Import specialized modules
import puzzles.arithmetic as arithmetic
import puzzles.sequences as sequences
import puzzles.number_theory as number_theory
import puzzles.algebra as algebra
import puzzles.geometry as geometry


def generate_puzzle_by_category(category: str, difficulty: str = 'beginner') -> dict:
    """Return a random math puzzle of the specified category and difficulty."""
    diff = difficulty.lower()
    # Map olympiad/insane to master for local puzzle engine (AI handles true olympiad)
    if diff == 'olympiad/insane':
        diff = 'master'
    if diff not in ['beginner', 'intermediate', 'advanced', 'expert', 'master']:
        diff = 'beginner'

    category = category.lower()
    if category == 'arithmetic':
        generators = [
            arithmetic.generate_addition,
            arithmetic.generate_subtraction,
            arithmetic.generate_multiplication,
            arithmetic.generate_division,
            arithmetic.generate_word_problem,
            arithmetic.generate_comparison
        ]
        if diff != 'beginner':
            generators.extend([
                arithmetic.generate_order_of_operations,
                arithmetic.generate_estimation
            ])
        return random.choice(generators)(diff)

    elif category == 'sequences':
        return sequences.generate_mixed_sequence(diff)

    elif category == 'number_theory':
        generators = [
            number_theory.generate_prime_check,
            number_theory.generate_divisibility,
            number_theory.generate_even_odd
        ]
        if diff != 'beginner':
            generators.extend([
                number_theory.generate_prime_factorization,
                number_theory.generate_gcd,
                number_theory.generate_lcm,
                number_theory.generate_binary_convert,
                number_theory.generate_factors
            ])
        return random.choice(generators)(diff)

    elif category == 'algebra':
        generators = [
            algebra.generate_solve_for_x,
            algebra.generate_evaluate_expression
        ]
        if diff != 'beginner':
            generators.extend([
                algebra.generate_two_step_equation,
                algebra.generate_inequality,
                algebra.generate_simultaneous_simple,
                algebra.generate_quadratic_simple
            ])
        return random.choice(generators)(diff)

    elif category == 'geometry':
        generators = [
            geometry.generate_area_rectangle,
            geometry.generate_perimeter,
            geometry.generate_angle_sum
        ]
        if diff != 'beginner':
            generators.extend([
                geometry.generate_area_triangle,
                geometry.generate_area_circle,
                geometry.generate_pythagorean,
                geometry.generate_volume_box
            ])
        return random.choice(generators)(diff)

    else:
        # Default mixed
        return arithmetic.generate_mixed(diff)


def generate_puzzle(difficulty: str = 'beginner') -> dict:
    """Return a random puzzle of appropriate type based on difficulty.

    Maps 'easy', 'medium', 'hard' (if passed by older code) to game difficulties.
    """
    diff = difficulty.lower()
    # Map old simple difficulties if they are passed
    if diff == 'easy':
        diff = 'beginner'
    elif diff == 'medium':
        diff = 'intermediate'
    elif diff == 'hard':
        diff = 'advanced'
    elif diff == 'olympiad/insane':
        diff = 'master'

    if diff not in ['beginner', 'intermediate', 'advanced', 'expert', 'master']:
        diff = 'beginner'

    # Pick a category suitable for difficulty
    if diff == 'beginner':
        category = random.choice(['arithmetic', 'sequences'])
    elif diff == 'intermediate':
        category = random.choice(['arithmetic', 'sequences', 'number_theory'])
    elif diff == 'advanced':
        category = random.choice(['arithmetic', 'sequences', 'number_theory', 'algebra'])
    else:  # expert / master
        category = random.choice(['arithmetic', 'sequences', 'number_theory', 'algebra', 'geometry'])

    return generate_puzzle_by_category(category, diff)


def generate_puzzle_for_chapter(chapter: int, zone: int, difficulty: str = 'beginner') -> dict:
    """Return a puzzle tuned for a specific chapter/zone and difficulty level."""
    diff = difficulty.lower()
    if diff not in ['beginner', 'intermediate', 'advanced', 'expert', 'master']:
        diff = 'beginner'

    if chapter == 1:
        if zone == 1:
            # Awakening Meadow: basic arithmetic (addition / subtraction)
            return random.choice([arithmetic.generate_addition, arithmetic.generate_subtraction])(diff)
        elif zone == 2:
            # Village of Sums: word problems
            return arithmetic.generate_word_problem(diff)
        elif zone == 3:
            # Valley of Factors: division and number theory
            generators = [arithmetic.generate_division, number_theory.generate_divisibility]
            if diff != 'beginner':
                generators.extend([number_theory.generate_prime_check, number_theory.generate_gcd, number_theory.generate_lcm])
            return random.choice(generators)(diff)
        elif zone == 4:
            # Spire of Patterns: sequences
            return sequences.generate_mixed_sequence(diff)
        else:  # zone 5 (Boss / Lord Miscalculus)
            # Mixed PEMDAS / order of operations and solve for x
            generators = [arithmetic.generate_order_of_operations]
            if diff != 'beginner':
                generators.append(algebra.generate_solve_for_x)
            return random.choice(generators)(diff)

    elif chapter == 2:  # Chapter 2: Fractions/Decimals (represented by arithmetic / mixed)
        return arithmetic.generate_mixed(diff)

    elif chapter == 3:  # Chapter 3: Algebra
        return generate_puzzle_by_category('algebra', diff)

    elif chapter == 4:  # Chapter 4: Geometry
        return generate_puzzle_by_category('geometry', diff)

    else:  # Chapter 5: Sequences & Algebra (advanced)
        return generate_puzzle(diff)


def get_rapid_puzzle(difficulty: str = 'beginner') -> dict:
    """Return a rapid-fire arithmetic puzzle of appropriate difficulty (no slow text/sequence problems)."""
    diff = difficulty.lower()
    if diff == 'olympiad/insane':
        diff = 'master'
    if diff not in ['beginner', 'intermediate', 'advanced', 'expert', 'master']:
        diff = 'beginner'

    if diff == 'beginner':
        return random.choice([arithmetic.generate_addition, arithmetic.generate_subtraction])(diff)
    elif diff == 'intermediate':
        return random.choice([arithmetic.generate_addition, arithmetic.generate_subtraction, arithmetic.generate_multiplication])(diff)
    elif diff == 'advanced':
        return random.choice([arithmetic.generate_multiplication, arithmetic.generate_division, arithmetic.generate_order_of_operations])(diff)
    else:  # expert / master
        return random.choice([arithmetic.generate_multiplication, arithmetic.generate_division, arithmetic.generate_order_of_operations, arithmetic.generate_mental_math])(diff)
