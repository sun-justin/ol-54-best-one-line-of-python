"""A lambda that names itself with := and recurses without a def.

Python lambdas can't normally call themselves, but the walrus binds the
lambda to f before it runs, so f(e) inside the body is real recursion.
One line flattens lists and tuples nested to any depth, strings intact:
[1,(2,[3,4]),5] -> [1,2,3,4,5].
"""
import os
LINE = "print((f:=lambda x:[i for e in x for i in(f(e)if isinstance(e,(list,tuple))else[e])])([1,(2,[3,4]),5]))"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
