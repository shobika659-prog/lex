def remove_left_recursion(grammar):
    # grammar is dict: nonterm -> list of productions (lists of symbols)
    new_grammar = {}
    for nt in grammar:
        productions = grammar[nt]
        alpha = []
        beta = []
        for prod in productions:
            if prod and prod[0] == nt:
                alpha.append(prod[1:])
            else:
                beta.append(prod)
        if alpha:
            new_nt = nt + "'"
            new_grammar[nt] = [b + [new_nt] for b in beta]
            new_grammar[new_nt] = [a + [new_nt] for a in alpha] + [[]]  # epsilon
        else:
            new_grammar[nt] = productions
    return new_grammar

def left_factor(grammar):
    new_grammar = {}
    for nt in grammar:
        productions = grammar[nt]
        prefixes = {}
        for prod in productions:
            if prod:
                prefix = prod[0]
                if prefix not in prefixes:
                    prefixes[prefix] = []
                prefixes[prefix].append(prod[1:])
            else:
                # epsilon
                if 'epsilon' not in prefixes:
                    prefixes['epsilon'] = []
                prefixes['epsilon'].append([])
        new_prods = []
        for prefix, suffixes in prefixes.items():
            if len(suffixes) > 1:
                new_nt = nt + "_" + str(prefix)
                new_prods.append([prefix, new_nt])
                new_grammar[new_nt] = suffixes
            else:
                if prefix == 'epsilon':
                    new_prods.append([])
                else:
                    new_prods.append([prefix] + suffixes[0])
        new_grammar[nt] = new_prods
    return new_grammar

def compute_first(grammar, start_symbol):
    first = {nt: set() for nt in grammar}
    terminals = set()
    for prods in grammar.values():
        for prod in prods:
            for sym in prod:
                if sym not in grammar:
                    terminals.add(sym)

    def first_of(symbol):
        if symbol not in grammar:
            return {symbol}
        if first[symbol]:
            return first[symbol]
        for prod in grammar[symbol]:
            if not prod:
                first[symbol].add('epsilon')
            else:
                for i, sym in enumerate(prod):
                    f = first_of(sym)
                    first[symbol].update(f - {'epsilon'})
                    if 'epsilon' not in f:
                        break
                else:
                    first[symbol].add('epsilon')
        return first[symbol]

    for nt in grammar:
        first_of(nt)
    return first

def compute_follow(grammar, start_symbol, first):
    follow = {nt: set() for nt in grammar}
    follow[start_symbol].add('$')

    changed = True
    while changed:
        changed = False
        for nt in grammar:
            for prod in grammar[nt]:
                for i, sym in enumerate(prod):
                    if sym in grammar:
                        trailer = prod[i+1:]
                        if trailer:
                            f = set()
                            for s in trailer:
                                fs = first[s] if s in grammar else {s}
                                f.update(fs - {'epsilon'})
                                if 'epsilon' not in fs:
                                    break
                            else:
                                f.add('epsilon')
                            if 'epsilon' in f:
                                f.remove('epsilon')
                                f.update(follow[nt])
                            if not f.issubset(follow[sym]):
                                follow[sym].update(f)
                                changed = True
                        else:
                            if not follow[nt].issubset(follow[sym]):
                                follow[sym].update(follow[nt])
                                changed = True
    return follow

# Ambiguity elimination is more complex, not implemented here.

# Example
if __name__ == "__main__":
    grammar = {
        'S': [['S', '+', 'T'], ['T']],
        'T': [['T', '*', 'F'], ['F']],
        'F': [['(', 'S', ')'], ['id']]
    }
    print("Original:", grammar)
    no_lr = remove_left_recursion(grammar)
    print("No left recursion:", no_lr)
    factored = left_factor(no_lr)
    print("Left factored:", factored)
    first = compute_first(factored, 'S')
    print("FIRST:", first)
    follow = compute_follow(factored, 'S', first)
    print("FOLLOW:", follow)