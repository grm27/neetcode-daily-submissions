class TreeNode:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.right = None
        self.left = None


class MyCalendar:

    def __init__(self):
        self.root = TreeNode(0, 0)

    def book(self, startTime: int, endTime: int) -> bool:
        new_node = TreeNode(startTime, endTime)
        node = self.root

        while node:
            prev = node
            if new_node.end <= node.start:
                node = node.left
            elif new_node.start >= node.end:
                node = node.right
            else:
                return False

        if prev.start >= new_node.end:
            prev.left = new_node
        else:
            prev.right = new_node

        return True


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)
