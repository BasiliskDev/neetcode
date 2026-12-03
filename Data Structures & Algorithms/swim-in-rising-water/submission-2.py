class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        pq = []
        n = len(grid)
        dirx = [0,0,-1,1]
        diry = [1,-1,0,0]
        heapq.heappush(pq, (grid[0][0],(0,0)))
        visited = set()
        def checkbounds(x,y):
            return x >= 0 and x < n and y >= 0 and y < n

        while (len(pq)):
            curr = heapq.heappop(pq)
            curr_t = curr[0]
            curr_p = curr[1]
            if (curr_p[0] == n-1 and curr_p[1] == n-1):
                return curr_t
            if (curr_p in visited):
                continue
            visited.add(curr_p)
            for i in range(len(dirx)):
                x = curr_p[0] + dirx[i]
                y = curr_p[1] + diry[i] 
                if (checkbounds(x, y)):
                    heapq.heappush(pq, (max(curr_t, grid[x][y]), (x,y)))
        return 0
            

        

        