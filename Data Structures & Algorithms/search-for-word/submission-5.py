class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        dirx = [-1,1,0,0]
        diry = [0,0,1,-1]
        def valid(x, y):
            return (x >= 0 and x < len(board) and y >= 0 and y < len(board[0]))
        def traverse(x, y, remain):
            if (remain == ""):
                return True
            if (not valid(x,y) or board[x][y] != remain[0]):
                print("bozo")
                return False
            board[x][y] = '.'
            ret = False
            for dx, dy in zip(dirx, diry):
                ret = ret or traverse(x + dx, y + dy, remain[1:])
            board[x][y] = remain[0]
            return ret
        for i in range(len(board)):
            for j in range(len(board[0])):
                if (board[i][j] == word[0]):
                    if (traverse(i, j, word)):
                        return True
        return False
        