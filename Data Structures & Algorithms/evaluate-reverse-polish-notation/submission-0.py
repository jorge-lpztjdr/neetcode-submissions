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
                calc = operations[t](int(a), int(b))
                s.append(str(calc))
            else: 
                s.append(t)
        
        res = int(s.pop())
        return res