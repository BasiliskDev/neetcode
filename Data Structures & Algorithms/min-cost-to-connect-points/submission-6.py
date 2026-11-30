class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        points = [tuple(point) for point in points]
        dsu = [-1] * (n+1)
        size = [1] * (n+1)
        def find(point):
            curr_p = point
            while (dsu[curr_p] != -1):
                curr_p = dsu[curr_p]
            return curr_p
        def union(send, rec):
            psend = find(send)
            prec = find(rec)
            if (psend == prec):
                return False
            if (size[psend] >= size[prec]):
                dsu[prec] = psend
                size[psend] += size[prec]
            else:
                dsu[psend] = prec
                size[prec] += size[psend]
            return True
        
        edges = []
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i+1, n):
                x2, y2 = points[j]
                weight = abs(x1-x2) + abs(y1-y2)
                edges.append((weight, i, j))
        edges.sort()
        ret = 0
        for w, u, v in edges:
            if (union(u, v)):
                ret += w
        return ret

            

        

        