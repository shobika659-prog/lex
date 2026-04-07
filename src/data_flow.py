def live_variable_analysis(cfg):
    # cfg: list of basic blocks, each block is list of statements
    # Simplified: assume variables are defined and used in statements
    live_in = {}
    live_out = {}
    for i, block in enumerate(cfg):
        live_in[i] = set()
        live_out[i] = set()

    changed = True
    while changed:
        changed = False
        for i, block in enumerate(cfg):
            # Compute live_out
            successors = []  # assume no successors for simplicity
            new_out = set()
            for succ in successors:
                new_out.update(live_in[succ])
            if new_out != live_out[i]:
                live_out[i] = new_out
                changed = True
            # Compute live_in
            use = set()  # variables used in block
            def_ = set()  # variables defined in block
            new_in = use.union(live_out[i] - def_)
            if new_in != live_in[i]:
                live_in[i] = new_in
                changed = True
    return live_in, live_out

# Example
if __name__ == "__main__":
    cfg = [['x = 1', 'y = x + 2']]
    live_in, live_out = live_variable_analysis(cfg)
    print("Live In:", live_in)
    print("Live Out:", live_out)