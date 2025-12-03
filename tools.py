import requests
import operator as op
import re
import regular_expressions as regexp

PAIRING_ERROR = "Parentheses Pairing Error"
__ops: dict = {
    "+": op.add,
    "-": op.sub,
    "*": op.mul,
    "/": op.itruediv,
    "**": op.pow,
    "%": op.mod,
    "%%": lambda whole, part: part * 100 / whole
}
__exprPattern = re.compile(regexp.arithmeticExpression(__ops))
__operatorDelimPattern = re.compile(rf"(?<=\d){regexp.arithmeticOperatorRe(__ops)}")
__operandPattern = re.compile(rf"(?<!\d)-?{regexp.numberRe()}")

def __binCompute(op1: float, op2: int, operation: float) -> float:
    operator = __ops.get(operation)
    if not operator:
        raise ValueError(f"{operation} not found")
    return operator(op1, op2)

def __checkPairing(expr: str):
    count: int = 0
    for ch in expr:
        if ch == "(":
            count += 1
        elif ch == ")":
            count -= 1
        if count < 0: raise ValueError(PAIRING_ERROR) 
    if count != 0: raise ValueError(PAIRING_ERROR)       

def __ltrEvaluationNoParentheses(expr: str) -> float:
    operands: list[str] = re.split(__operatorDelimPattern, expr)
    operators: list[str] = re.split(__operandPattern, expr)
    res = float(operands[0])
    for i in range(1, len(operands)):
        res = __binCompute(res, float(operands[i]), operators[i])
    return res

def ltrEvaluation(expr: str) -> int:
    __checkPairing(expr)
    if not re.fullmatch(__exprPattern, expr):
        raise ValueError(f"'syntax error in {expr}' ")
    expr = re.sub(r"\s+", "", expr)
    while mo := re.search(r"\([^()]+\)", expr):
        inner = mo.group()[1:-1]  
        value = __ltrEvaluationNoParentheses(inner)
        expr = expr[:mo.start()] + str(value) + expr[mo.end():]
    return __ltrEvaluationNoParentheses(expr)

def ltrEvalTool(expr: str = "") -> str:
    if not expr:
        return "Error: 'expr' argument is missing or empty."
    try:
        res = ltrEvaluation(expr)
        return str(res)
    except Exception as e:
        return f"Error evaluating expression: {str(e)}"

URL = "http://api.weatherapi.com/v1/current.json"
API_KEY = "312f5712e6b047058f2200626252611"
def getWeather(city:str)->str:
    resp = requests.get(URL, {"key":API_KEY, "q":city})
    res = f"{city} is wrong city"
    if not resp.status_code == 400:
        resp.raise_for_status()
        data = resp.json()
        res = f"Weather in {data["location"]["name"]}({data["location"]["country"]}): temperature is {data["current"]["temp_c"]}\u00B0C , {data["current"]["condition"]["text"]},\n\
        speed of wind: {data["current"]["wind_kph"]} kph, Humidity is {data["current"]["humidity"]}%"

    return res
TOOLS:dict = {
    "getWeather": getWeather,
    "ltrEval": ltrEvalTool
}