from collections import deque

def nfa_to_dfa(nfa):
    # Subset construction
    dfa_states = []
    dfa_transitions = {}
    dfa_accept = set()
    unmarked = deque()

    # Epsilon closure
    def epsilon_closure(states):
        closure = set(states)
        stack = list(states)
        while stack:
            state = stack.pop()
            if (state, 'epsilon') in nfa.transitions:
                for next_state in nfa.transitions[(state, 'epsilon')]:
                    if next_state not in closure:
                        closure.add(next_state)
                        stack.append(next_state)
        return frozenset(closure)

    start_closure = epsilon_closure({nfa.start_state})
    dfa_states.append(start_closure)
    unmarked.append(start_closure)
    state_map = {start_closure: 0}
    state_count = 1

    while unmarked:
        current = unmarked.popleft()
        current_id = state_map[current]

        for symbol in nfa.alphabet:
            if symbol == 'epsilon':
                continue
            next_states = set()
            for state in current:
                if (state, symbol) in nfa.transitions:
                    next_states.update(nfa.transitions[(state, symbol)])
            if next_states:
                closure = epsilon_closure(next_states)
                if closure not in state_map:
                    state_map[closure] = state_count
                    dfa_states.append(closure)
                    unmarked.append(closure)
                    state_count += 1
                dfa_transitions[(current_id, symbol)] = state_map[closure]

        # Check if accept
        if any(s in nfa.accept_states for s in current):
            dfa_accept.add(current_id)

    # DFA class similar
    class DFA:
        def __init__(self, states, alphabet, transitions, start_state, accept_states):
            self.states = list(range(len(states)))
            self.alphabet = alphabet
            self.transitions = transitions
            self.start_state = 0
            self.accept_states = accept_states

    return DFA(dfa_states, nfa.alphabet, dfa_transitions, 0, dfa_accept)

# Example usage with previous NFA
if __name__ == "__main__":
    from .regex_to_nfa import regex_to_nfa
    nfa = regex_to_nfa("a|b")
    dfa = nfa_to_dfa(nfa)
    print("DFA States:", dfa.states)
    print("DFA Transitions:", dfa.transitions)
    print("DFA Accept:", dfa.accept_states)