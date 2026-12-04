class Solution:
    def checkMove(self, board: List[List[str]], rMove: int, cMove: int, color: str) -> bool:
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

        queue = deque([(rMove + dx, cMove + dy, dx, dy, 1) for dx, dy in dirs])

        while queue:
            x, y, dx, dy, dist = queue.popleft()
            if x >= 0 and y >= 0 and x < 8 and y < 8 and board[x][y] != ".":
                if board[x][y] == color:
                    if dist > 1:
                        return True
                else:
                    queue.append((x + dx, y + dy, dx, dy, dist + 1))

        return False
