class StackAllocator:
    def __init__(self):
        self.stack = []
        self.offset = 0

    def allocate(self, size):
        addr = self.offset
        self.offset += size
        self.stack.append((addr, size))
        return addr

    def deallocate(self, addr):
        # Simple: pop if last
        if self.stack and self.stack[-1][0] == addr:
            _, size = self.stack.pop()
            self.offset -= size

# Example
if __name__ == "__main__":
    alloc = StackAllocator()
    addr1 = alloc.allocate(4)
    addr2 = alloc.allocate(8)
    print("Allocated:", addr1, addr2)
    alloc.deallocate(addr2)
    print("After dealloc:", alloc.stack)