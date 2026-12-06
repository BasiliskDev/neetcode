class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = [[False] * len(board[0]) for _ in board]
        dirx = [-1,1,0,0]
        diry = [0,0,1,-1]
        def valid(x, y):
            return (x >= 0 and x < len(board) and y >= 0 and y < len(board[0]) and not visited[x][y])
        def traverse(x, y, remain):
            nonlocal visited
            if (remain == ""):
                return True
            if (not valid(x,y) or board[x][y] != remain[0]):
                print("bozo")
                return False
            visited[x][y] = True
            ret = False
            for dx, dy in zip(dirx, diry):
                ret = ret or traverse(x + dx, y + dy, remain[1:])
            visited[x][y] = False
            return ret
        for i in range(len(board)):
            for j in range(len(board[0])):
                if (board[i][j] == word[0]):
                    if (traverse(i, j, word)):
                        return True
        return False
        