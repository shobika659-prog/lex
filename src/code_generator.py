def generate_code(quadruples):
    code = []
    for quad in quadruples:
        if quad.op == '+':
            code.append(f"ADD {quad.result}, {quad.arg1}, {quad.arg2}")
        elif quad.op == '-':
            code.append(f"SUB {quad.result}, {quad.arg1}, {quad.arg2}")
        elif quad.op == '*':
            code.append(f"MUL {quad.result}, {quad.arg1}, {quad.arg2}")
        elif quad.op == '/':
            code.append(f"DIV {quad.result}, {quad.arg1}, {quad.arg2}")
        # Add more ops
    return code

# Example
if __name__ == "__main__":
    from .intermediate_code import generate_quadruples, infix_to_postfix
    expr = ['a', '+', 'b', '*', 'c']
    postfix = infix_to_postfix(expr)
    quads = generate_quadruples(postfix)
    code = generate_code(quads)
    print("Generated Code:")
    for line in code:
        print(line)