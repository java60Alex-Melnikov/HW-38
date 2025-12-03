import re

def numberRe() -> str:
    return r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"

def arithmeticOperandRe() -> str:
    return rf"\s*\(*\s*{numberRe()}\s*\)*\s*"


def arithmeticOperatorRe(ops) -> str:
    op_symbols = sorted(ops.keys(), key=len, reverse=True)
    return "(?:" + "|".join(re.escape(op) for op in op_symbols) + ")"

def arithmeticExpression(ops) -> str:
    operand = arithmeticOperandRe()
    operator = arithmeticOperatorRe(ops)
    return rf"{operand}({operator}{operand})*"