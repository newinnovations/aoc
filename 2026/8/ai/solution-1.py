import sys


lines = [line.strip() for line in sys.stdin if line.strip()]
seed = lines[0].split(":", 1)[1].strip()
password_start = int(lines[1].split(":", 1)[1])
password_length = int(lines[2].split(":", 1)[1])

password_end = password_start + password_length - 1
extended = seed
step = 1
while len(extended) < password_end:
    copied = extended[step - 1 : step - 1 + step]
    extended += copied[::-1]
    step += 1

print(extended[password_start - 1 : password_start - 1 + password_length])
