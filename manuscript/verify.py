from argparse import ArgumentParser
from math import isqrt
from pathlib import Path


LIMIT = 4096
COFACTOR_LIMIT = 64
PRIME_LIMIT = 97
INITIAL_TERMS = (6, 28, 36, 60, 84, 90, 120, 156, 210, 216, 240, 252)


def orbit_weights(number):
    for divisor in range(1, isqrt(number) + 1):
        if number % divisor == 0:
            partner = number // divisor
            yield divisor if divisor == partner else divisor + partner


def strongly_pseudoperfect(number):
    target = 2 * number
    attainable = 1
    mask = (1 << (target + 1)) - 1
    for weight in orbit_weights(number):
        attainable = (attainable | (attainable << weight)) & mask
    return bool(attainable & (1 << target))


def is_prime(number):
    return number > 1 and all(number % k for k in range(2, isqrt(number) + 1))


def prime_codes(cofactor):
    divisors = [divisor for divisor in range(1, cofactor + 1) if cofactor % divisor == 0]
    sums = {(0, 0)}
    for divisor in divisors:
        sums |= {(first + divisor, second + cofactor // divisor) for first, second in sums}
    return {first // denominator for first, second in sums
            if (denominator := 2 * cofactor - second) > 0
            and first % denominator == 0 and is_prime(first // denominator)}


def main():
    parser = ArgumentParser(description='Finite checks for strongly pseudoperfect integers.')
    parser.add_argument('--oeis', type=Path, help='Optional A334405 b-file covering the interval')
    options = parser.parse_args()
    computed = [number for number in range(1, LIMIT + 1) if strongly_pseudoperfect(number)]
    assert tuple(computed[:len(INITIAL_TERMS)]) == INITIAL_TERMS
    print(f'Complementary-orbit test: {len(computed)} integers in [1, {LIMIT}]; first 12 terms match McCormack and Zelinsky.')
    if options.oeis:
        terms = [int(line.split()[1]) for line in options.oeis.read_text().splitlines()
                 if line.strip() and not line.lstrip().startswith('#')]
        assert terms == sorted(set(terms)) and terms[-1] > LIMIT
        assert [number for number in terms if number <= LIMIT] == computed
        print(f'OEIS A334405: all terms through {LIMIT} agree.')
    pairs = positives = 0
    primes = [number for number in range(2, PRIME_LIMIT + 1) if is_prime(number)]
    for cofactor in range(1, COFACTOR_LIMIT + 1):
        codes = prime_codes(cofactor)
        for prime in primes:
            if cofactor % prime != 0:
                direct = strongly_pseudoperfect(cofactor * prime)
                assert direct == (prime in codes), (cofactor, prime)
                pairs += 1
                positives += direct
    print(f'Prime-code and complementary-orbit tests agree on {pairs} pairs (m <= {COFACTOR_LIMIT}, q <= {PRIME_LIMIT}, q prime, q not dividing m), with {positives} positive cases.')
    count = 0
    for m in range(1, 33):
        sums = {0}
        for divisor in range(1, m+1):
            if m % divisor == 0:
                sums |= {a + divisor for a in sums}
        for q in primes:
            if q > 31 or m % q == 0:
                continue
            n = m*q
            bits = 1
            for d in range(1, n+1):
                if n % d == 0:
                    bits |= bits << d
            shifts = {q*(m-b)-a for a in sums for b in sums if b < m}
            for t in range(1, n+2):
                direct = t <= n and bool((bits >> (n-t)) & 1)
                assert direct == (t in shifts), (m,q,t)
                count += 1
    print(f'Shifted sums agree for {count} triples (m <= 32, prime q <= 31 not dividing m, 1 <= t <= mq+1).')


if __name__ == '__main__':
    main()
