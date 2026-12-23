# Read-only probe: load only the `def total` block of the failing file (the assert on line 5 is not executed) and print what it returns.
import ast
import sys

path = sys.argv[1]
tree = ast.parse(open(path).read())
func = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "total")
ns = {}
exec(compile(ast.Module(body=[func], type_ignores=[]), path, "exec"), ns)
print("total([1, 2, 3]) =", ns["total"]([1, 2, 3]), "; sum([1, 2, 3]) =", sum([1, 2, 3]))
