"""Print `line qualname` for the given files (writing aid)."""
import sys

from inventory import definitions

for p in sys.argv[1:]:
    print("##", p)
    for d in definitions(p):
        print(d.node.lineno, d.qualname)
