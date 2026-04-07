def compute_leading_trailing(grammar):
    leading = {nt: set() for nt in grammar}
    trailing = {nt: set() for nt in grammar}

    # Assume terminals are known
    terminals = set()
    for prods in grammar.values():
        for prod in prods:
            for sym in prod:
                if sym not in grammar:
                    terminals.add(sym)

    def leading_of(symbol):
        if symbol not in grammar:
            return {symbol}
        if leading[symbol]:
            return leading[symbol]
        for prod in grammar[symbol]:
            if prod:
                l = leading_of(prod[0])
                leading[symbol].update(l)
        return leading[symbol]

    def trailing_of(symbol):
        if symbol not in grammar:
            return {symbol}
        if trailing[symbol]:
            return trailing[symbol]
        for prod in grammar[symbol]:
            if prod:
                t = trailing_of(prod[-1])
                trailing[symbol].update(t)
        return trailing[symbol]

    # To avoid recursion, compute in order
    # But for simplicity, use a different approach
    changed = True
    while changed:
        changed = False
        for nt in grammar:
            for prod in grammar[nt]:
                if prod:
                    first_sym = prod[0]
                    if first_sym in grammar:
                        if leading[nt] != leading[nt].union(leading[first_sym]):
                            leading[nt].update(leading[first_sym])
                            changed = True
                    else:
                        if first_sym not in leading[nt]:
                            leading[nt].add(first_sym)
                            changed = True
                    last_sym = prod[-1]
                    if last_sym in grammar:
                        if trailing[nt] != trailing[nt].union(trailing[last_sym]):
                            trailing[nt].update(trailing[last_sym])
                            changed = True
                    else:
                        if last_sym not in trailing[nt]:
                            trailing[nt].add(last_sym)
                            changed = True

    return leading, trailing

# Example
if __name__ == "__main__":
    grammar = {
        'E': [['E', '+', 'T'], ['T']],
        'T': [['T', '*', 'F'], ['F']],
        'F': [['(', 'E', ')'], ['id']]
    }
    leading, trailing = compute_leading_trailing(grammar)
    print("Leading:", leading)
    print("Trailing:", trailing)