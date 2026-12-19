class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        queue = deque()

        # traverse left and right boundary
        for r in range(row):
            if grid[r][0] == 1:
                queue.append((r,0))
                grid[r][0] = 0
            
            if grid[r][col - 1] == 1:
                queue.append((r, col - 1))
                grid[r][col - 1] = 0

        # traverse top and bottom boundary
        for c in range(col):
            if grid[0][c] == 1:
                queue.append((0,c))
                grid[0][c] = 0

            if grid[row - 1][c] == 1:
                queue.append((row - 1, c))
                grid[row - 1][c] = 0


        # bfs
        dir = [ (1,0), (-1,0), (0,1), (0,-1)]

        while queue:
            r,c = queue.popleft()

            for dr, dc in dir:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1:
                    grid[nr][nc] = 0
                    queue.append((nr,nc))

        # Count remaining land cell
        count = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1:
                    count += 1
        
        return count
