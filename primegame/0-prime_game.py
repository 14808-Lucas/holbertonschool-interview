#!/usr/bin/python3
"""Defines isWinner, which decides the winner of the prime game."""


def isWinner(x, nums):
    """Return the name of the player who won the most rounds, or None.

    x is the number of rounds and nums holds n for each round. Each
    move removes exactly one prime, so the number of primes up to n
    decides the round: odd means Maria wins, even means Ben wins.
    """
    if not isinstance(x, int) or x < 1 or not nums:
        return None
    rounds = nums[:x]
    max_n = max(max(rounds), 1)

    is_prime = [True] * (max_n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(max_n ** 0.5) + 1):
        if is_prime[i]:
            for multiple in range(i * i, max_n + 1, i):
                is_prime[multiple] = False

    primes_up_to = [0] * (max_n + 1)
    for i in range(1, max_n + 1):
        primes_up_to[i] = primes_up_to[i - 1] + (1 if is_prime[i] else 0)

    maria = 0
    ben = 0
    for n in rounds:
        if n > 0 and primes_up_to[n] % 2 == 1:
            maria += 1
        else:
            ben += 1

    if maria > ben:
        return "Maria"
    if ben > maria:
        return "Ben"
    return None
