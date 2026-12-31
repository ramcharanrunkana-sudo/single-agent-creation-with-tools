"""Safe arithmetic calculator: parses a restricted Python expression AST."""
import ast
import operator
import math

_OPERATORS = {
    ast.Add: operator.add, ast.Sub: operator.sub,
    ast.Mult: operator.mul, ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod,
    ast.Pow: operator.pow, ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def _evaluate(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
        left, right = _evaluate(node.left), _evaluate(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent is too large (maximum absolute value is 10).")
        result = _OPERATORS[type(node.op)](left, right)
        if not math.isfinite(result):
            raise ValueError("The result is not a finite number.")
        return result
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_evaluate(node.operand))
    raise ValueError("Only basic arithmetic (+, -, *, /, //, %, **) and numbers are allowed.")

def calculate(expression: str) -> str:
    """Safely calculate a basic arithmetic expression such as '(2500 * 0.18) + 2500'."""
    if not expression or len(expression) > 200:
        return "Error: enter an expression containing at most 200 characters."
    try:
        tree = ast.parse(expression, mode="eval")
        return str(_evaluate(tree.body))
    except ZeroDivisionError:
        return "Error: division by zero."
    except (SyntaxError, ValueError, OverflowError) as exc:
        return f"Error: {exc}"
