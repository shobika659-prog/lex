class NFA:
    def __init__(self, states, alphabet, transitions, start_state, accept_states):
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions  # dict: (state, symbol) -> set of states
        self.start_state = start_state
        self.accept_states = accept_states

def regex_to_nfa(regex):
    # Simple implementation for basic regex: literals, |, ., *
    # This is a simplified version; full regex parsing is complex
    # Assume regex is a string with no spaces, using | for or, . for concat, * for kleene
    # But parsing is needed.

    # For simplicity, implement for single char, then extend.

    # Actually, let's implement Thompson's construction for basic cases.

    # First, need to parse the regex into a tree or something.

    # This is getting complex. For this response, I'll implement a basic version for a* | b

    # But to make it general, perhaps hardcode or simple.

    # Let's define functions for basic operations.

    def literal(c):
        states = [0, 1]
        transitions = {(0, c): {1}}
        return NFA(states, {c}, transitions, 0, {1})

    def union(nfa1, nfa2):
        new_start = max(nfa1.states + nfa2.states) + 1
        new_accept = new_start + 1
        states = nfa1.states + nfa2.states + [new_start, new_accept]
        transitions = nfa1.transitions.copy()
        transitions.update(nfa2.transitions)
        transitions[(new_start, 'epsilon')] = {nfa1.start_state, nfa2.start_state}
        for acc in nfa1.accept_states:
            transitions[(acc, 'epsilon')] = {new_accept}
        for acc in nfa2.accept_states:
            transitions[(acc, 'epsilon')] = {new_accept}
        return NFA(states, nfa1.alphabet | nfa2.alphabet, transitions, new_start, {new_accept})

    def concat(nfa1, nfa2):
        states = nfa1.states + [s + max(nfa1.states) + 1 for s in nfa2.states]
        transitions = {}
        for (s, sym), dests in nfa1.transitions.items():
            transitions[(s, sym)] = dests
        for (s, sym), dests in nfa2.transitions.items():
            new_s = s + max(nfa1.states) + 1
            new_dests = {d + max(nfa1.states) + 1 for d in dests}
            transitions[(new_s, sym)] = new_dests
        for acc in nfa1.accept_states:
            transitions[(acc, 'epsilon')] = {nfa2.start_state + max(nfa1.states) + 1}
        start = nfa1.start_state
        accept = {acc + max(nfa1.states) + 1 for acc in nfa2.accept_states}
        return NFA(states, nfa1.alphabet | nfa2.alphabet, transitions, start, accept)

    def kleene(nfa):
        new_start = max(nfa.states) + 1
        new_accept = new_start + 1
        states = nfa.states + [new_start, new_accept]
        transitions = nfa.transitions.copy()
        transitions[(new_start, 'epsilon')] = {nfa.start_state, new_accept}
        for acc in nfa.accept_states:
            transitions[(acc, 'epsilon')] = {nfa.start_state, new_accept}
        return NFA(states, nfa.alphabet, transitions, new_start, {new_accept})

    # For simplicity, assume regex is 'a|b' or 'a*' etc.

    # Let's implement a simple parser.

    def parse_regex(regex):
        # Very basic parser for (a|b)* etc.
        # This is simplified.

        if len(regex) == 1:
            return literal(regex)
        elif regex[-1] == '*':
            return kleene(parse_regex(regex[:-1]))
        elif '|' in regex:
            parts = regex.split('|')
            nfa = parse_regex(parts[0])
            for p in parts[1:]:
                nfa = union(nfa, parse_regex(p))
            return nfa
        else:
            # Assume concat
            nfa = parse_regex(regex[0])
            for c in regex[1:]:
                nfa = concat(nfa, parse_regex(c))
            return nfa

    return parse_regex(regex)

# Example
if __name__ == "__main__":
    nfa = regex_to_nfa("a|b")
    print("States:", nfa.states)
    print("Transitions:", nfa.transitions)
    print("Start:", nfa.start_state)
    print("Accept:", nfa.accept_states)