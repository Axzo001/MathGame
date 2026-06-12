"""
puzzles/number_theory.py — Quantum Odyssey: The Arithmetic Saga
================================================================

Number theory puzzle generators (primes, factors, GCD, LCM, etc.).
Every function returns a standardized dictionary with keys:
    question, answer, hint, category, difficulty, explanation

All problems are generated procedurally with random numbers so they
never repeat.
"""

import random
import math

# ─── Helper Functions ───────────────────────────────────────────────────────────

def is_prime(n):
    """Return True if n is a prime number.

    Args:
        n: A positive integer.

    Returns:
        bool: True if n is prime, False otherwise.
    """
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def prime_factors(n):
    """Return the sorted list of prime factors of n (with repetition).

    Args:
        n: A positive integer ≥ 2.

    Returns:
        list[int]: Sorted prime factors, e.g. prime_factors(12) → [2, 2, 3].
    """
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def get_factors(n):
    """Return the sorted list of all positive factors of n.

    Args:
        n: A positive integer.

    Returns:
        list[int]: Sorted factors, e.g. get_factors(12) → [1, 2, 3, 4, 6, 12].
    """
    factors = set()
    for i in range(1, int(math.isqrt(n)) + 1):
        if n % i == 0:
            factors.add(i)
            factors.add(n // i)
    return sorted(factors)


def gcd(a, b):
    """Return the Greatest Common Divisor of a and b.

    Uses math.gcd under the hood.

    Args:
        a: Positive integer.
        b: Positive integer.

    Returns:
        int: GCD(a, b).
    """
    return math.gcd(a, b)


def lcm(a, b):
    """Return the Least Common Multiple of a and b.

    Args:
        a: Positive integer.
        b: Positive integer.

    Returns:
        int: LCM(a, b).
    """
    return abs(a * b) // math.gcd(a, b)


# ─── Internal Helpers ───────────────────────────────────────────────────────────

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


_DIFFICULTY_RANGES = {
    'beginner': (2, 50),
    'intermediate': (10, 100),
    'advanced': (20, 200),
    'expert': (50, 500),
    'master': (100, 1000),
}


def _range(difficulty):
    """Return the (low, high) range for the given difficulty."""
    return _DIFFICULTY_RANGES.get(difficulty, _DIFFICULTY_RANGES['beginner'])


# ─── 1. Prime Check ────────────────────────────────────────────────────────────

def generate_prime_check(difficulty='beginner'):
    """Generate a 'Is n a prime number?' puzzle.

    Returns:
        Standard puzzle dict.  Answer is 'yes' or 'no'.
    """
    lo, hi = _range(difficulty)
    n = random.randint(lo, hi)

    answer = 'yes' if is_prime(n) else 'no'

    if is_prime(n):
        explanation = (f"{n} is prime because it has no divisors other than "
                       f"1 and {n}.")
    else:
        # Find a small factor
        factor = next((d for d in range(2, n) if n % d == 0), n)
        explanation = f"{n} is not prime because it is divisible by {factor} ({n} = {factor} × {n // factor})."

    hint = "A prime number has exactly two factors: 1 and itself."

    return _make(
        question=f"Is {n} a prime number? (yes/no)",
        answer=answer,
        hint=hint,
        category='prime_check',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 2. Prime Factorization ────────────────────────────────────────────────────

def generate_prime_factorization(difficulty='beginner'):
    """Generate a 'find the prime factors of n' puzzle.

    beginner: n < 50, intermediate: n < 100, advanced+: n < 200.
    Answer is space‑separated sorted primes (with repetition).

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        n = random.randint(4, 49)
    elif difficulty == 'intermediate':
        n = random.randint(10, 99)
    elif difficulty == 'advanced':
        n = random.randint(20, 199)
    elif difficulty == 'expert':
        n = random.randint(50, 499)
    else:  # master
        n = random.randint(100, 999)

    # Avoid primes themselves for more interesting factorizations
    while is_prime(n):
        n += 1

    factors = prime_factors(n)
    answer = ' '.join(map(str, factors))

    hint = "Start dividing by the smallest prime (2), then try 3, 5, 7, …"
    explanation = f"{n} = {' × '.join(map(str, factors))}"

    return _make(
        question=f"Find the prime factorization of {n}. (Enter factors separated by spaces, e.g. '2 2 3')",
        answer=answer,
        hint=hint,
        category='prime_factorization',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 3. GCD ────────────────────────────────────────────────────────────────────

def generate_gcd(difficulty='intermediate'):
    """Generate a 'find the GCD of a and b' puzzle.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _range(difficulty)

    # Generate numbers that share a non‑trivial GCD
    common = random.randint(2, max(2, hi // 10))
    a = common * random.randint(1, max(1, hi // (common * 2)))
    b = common * random.randint(1, max(1, hi // (common * 2)))

    # Avoid identical values
    while a == b:
        b = common * random.randint(1, max(1, hi // (common * 2)))

    result = gcd(a, b)

    hint = "Try listing factors of both numbers, or use the Euclidean algorithm."
    explanation = (f"Factors of {a}: {get_factors(a)}\n"
                   f"Factors of {b}: {get_factors(b)}\n"
                   f"GCD({a}, {b}) = {result}")

    return _make(
        question=f"Find the Greatest Common Divisor (GCD) of {a} and {b}.",
        answer=result,
        hint=hint,
        category='gcd',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 4. LCM ────────────────────────────────────────────────────────────────────

def generate_lcm(difficulty='intermediate'):
    """Generate a 'find the LCM of a and b' puzzle.

    Returns:
        Standard puzzle dict.
    """
    lo, hi = _range(difficulty)

    if difficulty in ('beginner', 'intermediate'):
        a = random.randint(2, 15)
        b = random.randint(2, 15)
    else:
        a = random.randint(2, 30)
        b = random.randint(2, 30)

    result = lcm(a, b)

    hint = "LCM = (a × b) ÷ GCD(a, b). Or list multiples of each number."
    explanation = (f"GCD({a}, {b}) = {gcd(a, b)}\n"
                   f"LCM = ({a} × {b}) ÷ {gcd(a, b)} = {result}")

    return _make(
        question=f"Find the Least Common Multiple (LCM) of {a} and {b}.",
        answer=result,
        hint=hint,
        category='lcm',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 5. Divisibility ───────────────────────────────────────────────────────────

def generate_divisibility(difficulty='beginner'):
    """Generate an 'Is a divisible by b?' puzzle.

    Returns:
        Standard puzzle dict.  Answer is 'yes' or 'no'.
    """
    lo, hi = _range(difficulty)

    b = random.randint(2, 12)

    # Randomly decide whether the answer should be yes or no
    if random.choice([True, False]):
        # Divisible: generate a as a multiple of b
        multiplier = random.randint(max(1, lo // b), max(2, hi // b))
        a = b * multiplier
        answer = 'yes'
        explanation = f"Yes. {a} ÷ {b} = {a // b} with no remainder."
    else:
        # Not divisible
        multiplier = random.randint(max(1, lo // b), max(2, hi // b))
        a = b * multiplier + random.randint(1, b - 1)
        answer = 'no'
        remainder = a % b
        explanation = f"No. {a} ÷ {b} = {a // b} remainder {remainder}."

    hint = f"Divide {a} by {b}. If the remainder is 0, it's divisible."

    return _make(
        question=f"Is {a} divisible by {b}? (yes/no)",
        answer=answer,
        hint=hint,
        category='divisibility',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 6. Factors ────────────────────────────────────────────────────────────────

def generate_factors(difficulty='beginner'):
    """Generate a 'How many factors does n have?' puzzle.

    Returns:
        Standard puzzle dict.  Answer is the count of factors.
    """
    lo, hi = _range(difficulty)
    n = random.randint(max(lo, 2), hi)

    factors = get_factors(n)
    result = len(factors)

    hint = "A factor of n is a number that divides n with no remainder. Don't forget 1 and n itself."
    explanation = f"Factors of {n}: {factors}. Count = {result}."

    return _make(
        question=f"How many factors does {n} have?",
        answer=result,
        hint=hint,
        category='factors',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 7. Even / Odd ─────────────────────────────────────────────────────────────

def generate_even_odd(difficulty='beginner'):
    """Generate a 'compute the expression and determine if even or odd' puzzle.

    Returns:
        Standard puzzle dict.  Answer is 'even' or 'odd'.
    """
    lo, hi = _range(difficulty)

    op = random.choice(['+', '-', '×'])
    a = random.randint(lo, hi)
    b = random.randint(lo, hi)

    if op == '+':
        result = a + b
        expr = f"{a} + {b}"
    elif op == '-':
        if difficulty in ('beginner', 'intermediate'):
            if a < b:
                a, b = b, a
        result = a - b
        expr = f"{a} - {b}"
    else:  # ×
        result = a * b
        expr = f"{a} × {b}"

    parity = 'even' if result % 2 == 0 else 'odd'
    hint = "Compute the result first, then check if it's divisible by 2."
    explanation = f"{expr} = {result}, which is {parity}."

    return _make(
        question=f"What is {expr}? Is the result even or odd? (even/odd)",
        answer=parity,
        hint=hint,
        category='even_odd',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 8. Binary Conversion ──────────────────────────────────────────────────────

def generate_binary_convert(difficulty='intermediate'):
    """Generate a binary ↔ decimal conversion puzzle.

    Randomly chooses binary→decimal or decimal→binary.

    Returns:
        Standard puzzle dict.
    """
    if difficulty in ('beginner', 'intermediate'):
        n = random.randint(1, 31)       # up to 5 bits
    elif difficulty == 'advanced':
        n = random.randint(1, 127)      # up to 7 bits
    else:
        n = random.randint(1, 255)      # up to 8 bits

    binary_str = bin(n)[2:]  # strip '0b'

    direction = random.choice(['to_decimal', 'to_binary'])

    if direction == 'to_decimal':
        question = f"Convert the binary number {binary_str} to decimal."
        answer = n
        hint = "Multiply each digit by its place value (1, 2, 4, 8, …) and add."
        explanation = (f"Binary {binary_str}: " +
                       ' + '.join(
                           f"{bit}×{2 ** i}"
                           for i, bit in enumerate(reversed(binary_str))
                           if bit == '1'
                       ) +
                       f" = {n}")
    else:
        question = f"Convert the decimal number {n} to binary."
        answer = binary_str
        hint = "Divide by 2 repeatedly and record the remainders from bottom to top."
        # Build step‑by‑step division
        steps = []
        temp = n
        while temp > 0:
            steps.append(f"{temp} ÷ 2 = {temp // 2} remainder {temp % 2}")
            temp //= 2
        explanation = f"Decimal {n} → Binary: " + '; '.join(steps) + f" → {binary_str}"

    return _make(
        question=question,
        answer=answer,
        hint=hint,
        category='binary_convert',
        difficulty=difficulty,
        explanation=explanation,
    )


# ─── 9. Mixed Number Theory ────────────────────────────────────────────────────

def generate_mixed_number_theory(difficulty='beginner'):
    """Randomly pick one number‑theory puzzle type appropriate for the difficulty.

    Returns:
        Standard puzzle dict.
    """
    if difficulty == 'beginner':
        generators = [
            generate_prime_check,
            generate_divisibility,
            generate_factors,
            generate_even_odd,
        ]
    elif difficulty == 'intermediate':
        generators = [
            generate_prime_check,
            generate_prime_factorization,
            generate_gcd,
            generate_lcm,
            generate_divisibility,
            generate_factors,
            generate_even_odd,
            generate_binary_convert,
        ]
    else:
        generators = [
            generate_prime_check,
            generate_prime_factorization,
            generate_gcd,
            generate_lcm,
            generate_divisibility,
            generate_factors,
            generate_even_odd,
            generate_binary_convert,
        ]

    return random.choice(generators)(difficulty)
