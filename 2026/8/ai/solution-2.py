import math
import sys


lines = [line.strip() for line in sys.stdin if line.strip()]
seed = lines[0].split(":", 1)[1].strip()
password_start = int(lines[1].split(":", 1)[1]) + 100_000_000_000_000
password_length = int(lines[2].split(":", 1)[1])


def character_at(position):
    while position > len(seed):
        delta = position - len(seed)
        step = (math.isqrt(1 + 8 * delta) - 1) // 2
        if step * (step + 1) // 2 < delta:
            step += 1

        previous_length = len(seed) + (step - 1) * step // 2
        offset = position - previous_length
        position = 2 * step - offset

    return seed[position - 1]


print("".join(character_at(password_start + offset) for offset in range(password_length)))
