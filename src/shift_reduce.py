class ShiftReduceParser:
    def __init__(self, grammar, start_symbol):
        self.grammar = grammar  # dict nt -> list of prods
        self.start_symbol = start_symbol
        self.stack = []
        self.input = []
        self.action_table = {}  # simplified, not full LR
        self.goto_table = {}

    def parse(self, tokens):
        self.input = tokens + ['$']
        self.stack = [0]  # state 0
        while True:
            state = self.stack[-1]
            token = self.input[0]
            action = self.action_table.get((state, token), 'error')
            if action == 'shift':
                self.stack.append(token)
                self.stack.append(1)  # dummy state
                self.input.pop(0)
            elif action.startswith('reduce'):
                # reduce by production
                prod = self.grammar[action.split()[1]]
                # pop 2*len(prod) from stack
                for _ in range(2 * len(prod)):
                    self.stack.pop()
                state = self.stack[-1]
                self.stack.append(prod[0])  # lhs
                self.stack.append(self.goto_table[(state, prod[0])])
            elif action == 'accept':
                return True
            else:
                return False

# This is a very simplified version; full LR parsing requires canonical LR tables.

# Example not runnable without tables.

if __name__ == "__main__":
    print("Shift Reduce Parser skeleton")