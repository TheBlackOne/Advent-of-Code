from itertools import product

input = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

#with open("input.txt") as f:
#   input = f.read()

def append(display, parameter):
    return display * 10 + parameter

def multiply(display, parameter):
    return display * parameter

def divide(display, parameter):
    return display // parameter

def replace(display, parameters):
    old, new = parameters
    return int(str(display).replace(old, new))

def octal(display, _):
    return int(oct(display)[2:])

def backspace(display, _):
    return display // 10

instructions = []

for button in input.split():
    button = button[1:-1]
    if button == "bksp":
        instructions.append((backspace, None))
    elif button == "oct":
        instructions.append((octal, None))
    elif "->" in button:
        old = button[0]
        new = button[-1]
        instructions.append((replace, (old, new)))
    elif button[0] == "/":
        parameter = int(button[1:])
        instructions.append((divide, parameter))
    elif button[0] == "*":
        parameter = int(button[1:])
        instructions.append((multiply, parameter))
    else:
        instructions.append((append, int(button)))

displays = {0}

for i in range(1, 4):
    all_button_presses = list(product(instructions, repeat=i))
    for button_presses in all_button_presses:
        display = 0
        for (function, parameter) in button_presses:
            display = function(display, parameter)

        if display > 999:
            print()
        displays.add(display)

print(sum(displays))