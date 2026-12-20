import re

input = """Seed: abcde
Password start: 60
Password length: 8"""

#with open("input.txt") as f:
#   input = f.read()

(seed, start, length) = (line.split(" ")[-1] for line in input.splitlines())
start = int(start)
length = int(length)
end = start + length

password_string = seed
step = 1
while True:
    to_add = password_string[step - 1:step - 1 + step]
    password_string += to_add[::-1]
    step += 1
    if len(password_string) >= end:
        break

password = password_string[start - 1:start - 1 + length]
print(password)


# Find all occurrences using re.finditer
positions = [match.start() for match in re.finditer("a", password_string)]

print(positions)