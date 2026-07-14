# Optimized prime miner
# Mines primes indefinitely using trial division against previously found primes,
# with a 6k +- 1 wheel and pure-integer square-root checks.

import os
import time
import psutil


# function for clearing the screen
def clear_screen():
    os.system('cls')


# function to check if the number is prime
def is_prime(n, known_primes):

    # anything ending in 0 or 5 is divisible by 5
    if n % 10 in (0, 5):
        return False

    for prime in known_primes:
        # no square root needed, pure integer math
        if prime * prime > n:
            break
        if n % prime == 0:
            return False
    return True


# function to record and iterate numbers
def find_primes():
    largest_prime = 0
    prime_count = 0
    checked_count = 0
    number = 7
    gap = 4                      # step flips between 4 and 2 (the 6k +- 1 wheel)
    known_primes = [2, 3, 5]
    process = psutil.Process()
    start_time = time.time()

    while True:
        if is_prime(number, known_primes):
            largest_prime = number
            prime_count += 1
            known_primes.append(number)

        checked_count += 1

        # print statements
        if checked_count % 100000 == 0:
            elapsed = time.time() - start_time
            ram_usage_gb = process.memory_info().rss / (1024 ** 3)
            clear_screen()
            print(f"Highest Prime Found: {largest_prime}")
            print(f"Checked Numbers: {checked_count}")
            print(f"Prime Count: {prime_count}")
            print(f"Program RAM Usage: {ram_usage_gb:.2f} GB")
            print(f"Time Elapsed: {elapsed:.1f}s")
            print(f"Primes/sec: {prime_count / elapsed:.0f}")

        number += gap
        gap = 6 - gap            # 4, 2, 4, 2, ... forever


if __name__ == "__main__":
    find_primes()
