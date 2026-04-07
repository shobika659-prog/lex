from .grammar_utils import compute_first, compute_follow

def build_parsing_table(grammar, start_symbol):
    first = compute_first(grammar, start_symbol)
    follow = compute_follow(grammar, start_symbol, first)
    terminals = set()
    for prods in grammar.values():
        for prod in prods:
            for sym in prod:
                if sym not in grammar and sym != 'epsilon':
                    terminals.add(sym)
    terminals.add('$')

    table = {}
    for nt in grammar:
        for prod in grammar[nt]:
            f = set()
            if prod:
                for sym in prod:
                    fs = first[sym] if sym in grammar else {sym}
                    f.update(fs - {'epsilon'})
                    if 'epsilon' not in fs:
                        break
                else:
                    f.add('epsilon')
            else:
                f.add('epsilon')
            for t in f:
                if t != 'epsilon':
                    table[(nt, t)] = prod
                elif 'epsilon' in f:
                    for fl in follow[nt]:
                        table[(nt, fl)] = prod
    return table

# Example
if __name__ == "__main__":
    from grammar_utils import remove_left_recursion, left_factor
    grammar = {
        'S': [['S', '+', 'T'], ['T']],
        'T': [['T', '*', 'F'], ['F']],
        'F': [['(', 'S', ')'], ['id']]
    }
    no_lr = remove_left_recursion(grammar)
    factored = left_factor(no_lr)
    table = build_parsing_table(factored, 'S')
    print("Parsing Table:", table)