class DAGNode:
    def __init__(self, op, left=None, right=None):
        self.op = op
        self.left = left
        self.right = right
        self.label = None

    def __repr__(self):
        return f"Node({self.op}, {self.left}, {self.right})"

def build_dag(expression):
    # Simple for binary expressions
    if isinstance(expression, str):
        return DAGNode(expression)
    op, left, right = expression
    lnode = build_dag(left)
    rnode = build_dag(right)
    return DAGNode(op, lnode, rnode)

# Example
if __name__ == "__main__":
    expr = ('+', 'a', ('*', 'b', 'c'))
    dag = build_dag(expr)
    print("DAG:", dag)