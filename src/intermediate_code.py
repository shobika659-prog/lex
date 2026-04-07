def infix_to_postfix(expression):
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    stack = []
    output = []
    for token in expression:
        if token.isalnum():
            output.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()
        else:
            while stack and stack[-1] != '(' and precedence.get(stack[-1], 0) >= precedence.get(token, 0):
                output.append(stack.pop())
            stack.append(token)
    while stack:
        output.append(stack.pop())
    return ''.join(output)

def infix_to_prefix(expression):
    # Reverse, convert to postfix, reverse again
    rev = expression[::-1]
    rev = [')' if c == '(' else '(' if c == ')' else c for c in rev]
    postfix = infix_to_postfix(rev)
    return postfix[::-1]

class Quadruple:
    def __init__(self, op, arg1, arg2, result):
        self.op = op
        self.arg1 = arg1
        self.arg2 = arg2
        self.result = result

    def __repr__(self):
        return f"({self.op}, {self.arg1}, {self.arg2}, {self.result})"

def generate_quadruples(postfix):
    stack = []
    quads = []
    temp_count = 0
    for token in postfix:
        if token.isalnum():
            stack.append(token)
        else:
            arg2 = stack.pop()
            arg1 = stack.pop()
            result = f"t{temp_count}"
            quads.append(Quadruple(token, arg1, arg2, result))
            stack.append(result)
            temp_count += 1
    return quads

class Triple:
    def __init__(self, op, arg1, arg2):
        self.op = op
        self.arg1 = arg1
        self.arg2 = arg2

    def __repr__(self):
        return f"({self.op}, {self.arg1}, {self.arg2})"

def generate_triples(postfix):
    triples = []
    for token in postfix:
        if token.isalnum():
            triples.append(token)
        else:
            arg2 = triples.pop()
            arg1 = triples.pop()
            triples.append(Triple(token, arg1, arg2))
    return triples

# Indirect triple: list of triples with indices

# Example
if __name__ == "__main__":
    expr = ['a', '+', 'b', '*', 'c']
    print("Postfix:", infix_to_postfix(expr))
    print("Prefix:", infix_to_prefix(expr))
    postfix = infix_to_postfix(expr)
    quads = generate_quadruples(postfix)
    print("Quadruples:", quads)
    triples = generate_triples(postfix)
    print("Triples:", triples)