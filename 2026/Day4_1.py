from itertools import zip_longest
import textwrap

input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

#with open("input.txt") as f:
#   input = f.read()

def find_shortest_pattern(barcode):
    for i in range(1, len(barcode)):
        pattern = ["?"] * i
        chunks = textwrap.wrap(barcode, i)
        for chunk in chunks:
            success = True
            for i, elemnents in enumerate(zip_longest(pattern, chunk, fillvalue="?")):
                e1, e2 = elemnents
                if e1 != e2:
                    if e1 == "?":
                        pattern[i] = e2
                    elif e2 == "?":
                        pattern[i] = e1
                    else:
                        success = False
                        break
                else:
                    pattern[i] = e1

            if not success:
                break
        else:
            # Loop was not broken out of
            return "".join(pattern)

total = 0
for barcode in input.splitlines():
    shortest_pattern = find_shortest_pattern(barcode)
    if shortest_pattern is not None:
        total += len(shortest_pattern)
    else:
        total += len(barcode)

print(total)