class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            if tokens[i] in ["+","-","*","/"]:
                b = stack.pop()
                a = stack.pop()
                operator = tokens[i]
                operation = 0
                match operator:
                    case "+":
                        operation = a + b 
                    case "-":
                        operation = a - b
                    case "*":
                        operation = a * b
                    case "/":
                        operation = a / b
                
                stack.append(int(operation))
            else :
                stack.append(int(tokens[i]))
        return stack[-1]
                

                        
      
        