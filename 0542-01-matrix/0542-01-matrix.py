class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        row = len(mat)
        col = len(mat[0])
        queue = deque()
        
        dist = [[-1] * col for _ in range(row)] 
        for r in range(row):
            for c in range(col):
                if mat[r][c] == 0:
                    queue.append((r,c))
                    dist[r][c] = 0
                    
        dir = [
            (1,0), (-1,0), (0,1), (0,-1)
        ]

        while queue:
            r, c = queue.popleft()

            for dr, dc in dir:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < row and 0 <= nc < col and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))
        return dist