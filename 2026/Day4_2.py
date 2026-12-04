from itertools import zip_longest
import textwrap

input = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""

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

barcode = "".join(input.splitlines())
shortest_pattern = find_shortest_pattern(barcode)
total = len(shortest_pattern)
print(total)