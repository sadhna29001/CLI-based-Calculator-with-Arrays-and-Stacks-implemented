"""Calculator implementation using Stack for expression evaluation"""

from stack import Stack


class Calculator:
    """Calculator using Reverse Polish Notation (RPN) with Stack"""
    
    def __init__(self):
        """Initialize the calculator"""
        self.stack = Stack()
        self.history = []
    
    def evaluate_rpn(self, tokens):
        """
        Evaluate an expression in Reverse Polish Notation (RPN)
        
        Args:
            tokens: List of tokens (numbers and operators) in RPN format
        
        Returns:
            float: Result of the evaluation
        
        Example:
            evaluate_rpn(['3', '4', '+']) returns 7
        """
        self.stack = Stack()
        operators = {'+', '-', '*', '/', '//', '%', '**'}
        
        try:
            for token in tokens:
                if token in operators:
                    if self.stack.size() < 2:
                        raise ValueError(f"Insufficient operands for operator '{token}'")
                    
                    b = self.stack.pop()
                    a = self.stack.pop()
                    
                    result = self._apply_operator(a, token, b)
                    self.stack.push(result)
                else:
                    try:
                        num = float(token)
                        self.stack.push(num)
                    except ValueError:
                        raise ValueError(f"Invalid token: '{token}'")
            
            if self.stack.size() != 1:
                raise ValueError("Invalid expression: too many operands")
            
            result = self.stack.pop()
            self.history.append((tokens, result))
            return result
        
        except Exception as e:
            raise ValueError(f"Evaluation error: {str(e)}")
    
    def _apply_operator(self, a, operator, b):
        """Apply arithmetic operation"""
        if operator == '+':
            return a + b
        elif operator == '-':
            return a - b
        elif operator == '*':
            return a * b
        elif operator == '/':
            if b == 0:
                raise ValueError("Division by zero")
            return a / b
        elif operator == '//':
            if b == 0:
                raise ValueError("Division by zero")
            return a // b
        elif operator == '%':
            if b == 0:
                raise ValueError("Modulo by zero")
            return a % b
        elif operator == '**':
            return a ** b
        else:
            raise ValueError(f"Unknown operator: {operator}")
    
    def infix_to_rpn(self, expression):
        """
        Convert infix notation to Reverse Polish Notation (RPN)
        using the Shunting Yard algorithm
        
        Args:
            expression: String in infix notation (e.g., "3 + 4 * 2")
        
        Returns:
            list: Tokens in RPN format
        """
        tokens = expression.split()
        output_queue = []
        operator_stack = Stack()
        
        precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '//': 2, '%': 2, '**': 3}
        right_associative = {'**'}
        
        for token in tokens:
            if token not in {'+', '-', '*', '/', '//', '%', '**', '(', ')'}:
                try:
                    float(token)
                    output_queue.append(token)
                except ValueError:
                    raise ValueError(f"Invalid token: '{token}'")
            
            elif token in precedence:
                while (not operator_stack.is_empty() and 
                       operator_stack.peek() != '(' and
                       operator_stack.peek() in precedence and
                       (precedence[operator_stack.peek()] > precedence[token] or
                        (precedence[operator_stack.peek()] == precedence[token] and 
                         token not in right_associative))):
                    output_queue.append(operator_stack.pop())
                operator_stack.push(token)
            
            elif token == '(':
                operator_stack.push(token)
            
            elif token == ')':
                while not operator_stack.is_empty() and operator_stack.peek() != '(':
                    output_queue.append(operator_stack.pop())
                if operator_stack.is_empty():
                    raise ValueError("Mismatched parentheses")
                operator_stack.pop()
        
        while not operator_stack.is_empty():
            token = operator_stack.pop()
            if token == '(':
                raise ValueError("Mismatched parentheses")
            output_queue.append(token)
        
        return output_queue
    
    def evaluate_infix(self, expression):
        """
        Evaluate an expression in infix notation
        
        Args:
            expression: String in infix notation (e.g., "3 + 4 * 2")
        
        Returns:
            float: Result of the evaluation
        """
        rpn_tokens = self.infix_to_rpn(expression)
        return self.evaluate_rpn(rpn_tokens)
    
    def get_history(self):
        """Return the calculation history"""
        return self.history
    
    def clear_history(self):
        """Clear the calculation history"""
        self.history = []
