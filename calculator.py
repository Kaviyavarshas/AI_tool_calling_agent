import math


def calculator(expression: str):

    allowed = {
        "__builtins__": {},

        "sqrt": math.sqrt,
        "pow": pow,
        "abs": abs,
        "round": round,

        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,

        "pi": math.pi,
        "e": math.e
    }

    try:
        result = eval(expression, allowed)

        return str(result)

    except Exception as e:
        return f"Calculation Error : {e}"