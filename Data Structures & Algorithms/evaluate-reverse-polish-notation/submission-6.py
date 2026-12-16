class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operator1, operand, operator2, result = 0,"",0,None

        for token in tokens:
            if (token == "+" or token == "-" or token == "*" or token == "/"):
                operand = token
                operator2 = int(stack[-1])
                operator1 = int(stack[-2])
                if (operand == "+"):
                    result = operator1 + operator2
                elif (operand == "-"):
                    result = operator1 - operator2
                elif (operand == "*"):
                    result = operator1 * operator2
                elif (operand == "/"):
                    if (operator2 == 0):
                        result = 0
                    else:
                        result = operator1 / operator2

                stack.pop()
                stack.pop()
                stack.append(int (result))
            
            else:
                stack.append(token)    
        
        if (result != None):
            return int(result)
        else:
            return int(stack.pop())
        