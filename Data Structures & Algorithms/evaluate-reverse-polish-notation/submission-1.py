class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        operations = {
            "+" : lambda a, b: a + b,
            "-" : lambda a, b: a - b,
            "*" : lambda a, b: a * b,
            "/" : lambda a, b: int(a / b)
        }

        s = []

        for t in tokens:

            if t in operations:
                b = s.pop()
                a = s.pop()
                calc = operations[t](a, b)
                s.append(calc)
            else:
                s.append(int(t))

        return s[-1]