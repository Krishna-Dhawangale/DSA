class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        row = len(heights)
        col = len(heights[0])

        dist = [[float('inf')] * col for _ in range(row)]
        dist[0][0] = 0

        pq = [(0,0,0)]  # effort, row, col

        dir = [(0,1),(1,0),(0,-1),(-1,0)]

        while pq:
            effort, r, c = heapq.heappop(pq)

            if r == row - 1 and c == col - 1:
                return effort

            for dr, dc in dir:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < row and 0 <= nc < col:
                    diff = abs(heights[nr][nc] - heights[r][c])

                    new_effort = max(effort, diff)

                    if new_effort < dist[nr][nc]:
                        dist[nr][nc] = new_effort
                        heapq.heappush(pq, (new_effort, nr, nc))
        return 0