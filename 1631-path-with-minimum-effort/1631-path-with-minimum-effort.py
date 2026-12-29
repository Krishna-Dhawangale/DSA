class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        row = len(heights)
        col = len(heights[0])

        dist = [[float('inf')] * col for _ in range(row)]  # grid with all vlaues inf
        dist[0][0] = 0 # source cell

        pq = [(0,0,0)]  # effort, row, col

        dir = [(0,1),(1,0),(0,-1),(-1,0)]

        while pq:
            effort, r, c = heapq.heappop(pq)

            if r == row - 1 and c == col - 1:  # destination cell
                return effort

            for dr, dc in dir:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < row and 0 <= nc < col:
                    diff = abs(heights[nr][nc] - heights[r][c])  # calculate height difference

                    new_effort = max(effort, diff)   # calculate new effort

                    if new_effort < dist[nr][nc]:
                        dist[nr][nc] = new_effort       # update distance
                        heapq.heappush(pq, (new_effort, nr, nc))    # push into priority queue
        return 0