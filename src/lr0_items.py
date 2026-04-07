def compute_lr0_items(grammar, start_symbol):
    # Augment grammar
    augmented = {start_symbol + "'": [[start_symbol]]}
    augmented.update(grammar)

    def closure(items):
        c = set(items)
        changed = True
        while changed:
            changed = False
            new_items = set()
            for item in c:
                nt, prod, dot = item
                if dot < len(prod) and prod[dot] in grammar:
                    for p in grammar[prod[dot]]:
                        new_item = (prod[dot], tuple(p), 0)
                        if new_item not in c:
                            new_items.add(new_item)
                            changed = True
            c.update(new_items)
        return c

    def goto(items, symbol):
        g = set()
        for nt, prod, dot in items:
            if dot < len(prod) and prod[dot] == symbol:
                g.add((nt, prod, dot + 1))
        return closure(g)

    start_item = (start_symbol + "'", (start_symbol,), 0)
    states = [closure({start_item})]
    transitions = {}
    state_id = {frozenset(states[0]): 0}

    i = 0
    while i < len(states):
        current = states[i]
        symbols = set()
        for nt, prod, dot in current:
            if dot < len(prod):
                symbols.add(prod[dot])
        for sym in symbols:
            g = goto(current, sym)
            if g:
                fs = frozenset(g)
                if fs not in state_id:
                    state_id[fs] = len(states)
                    states.append(g)
                transitions[(i, sym)] = state_id[fs]
        i += 1

    return states, transitions

# Example
if __name__ == "__main__":
    grammar = {
        'S': [['E']],
        'E': [['E', '+', 'T'], ['T']],
        'T': [['T', '*', 'F'], ['F']],
        'F': [['(', 'E', ')'], ['id']]
    }
    states, trans = compute_lr0_items(grammar, 'S')
    print("LR(0) States:", len(states))
    print("Transitions:", trans)