import sys

sys.setrecursionlimit(30000)

input = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

#with open("input.txt") as f:
#   input = f.read()

def append(display, parameter):
    return display * 10 + parameter

def multiply(display, parameter):
    return display * parameter

def divide(display, parameter):
    return display // parameter

def replace(display, parameter):
    old, new = parameter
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

def next_button(display):
    for (function, parameter) in instructions:
        new_display = function(display, parameter)
        if new_display > 9999:
            continue
        if new_display not in displays:
            displays.add(new_display)
            next_button(new_display)

for (function, parameter) in instructions:
    if function == append:
        display = function(0, parameter)
        next_button(display)    

print(sum(displays))