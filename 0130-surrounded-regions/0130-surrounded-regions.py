class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        row = len(board)
        col = len(board[0])

        def dfs(r, c):
            st = [(r, c)]
            board[r][c] = "S"

            while st:
                r, c = st.pop()

                dir = [
                    (1,0), (-1,0), (0,1), (0,-1)
                ]

                for dr, dc in dir:
                    nr = r + dr
                    nc = c + dc

                    if 0 <= nr < row and 0 <= nc < col and board[nr][nc] == "O":
                        board[nr][nc] = "S"
                        st.append((nr,nc))

        # traverse left and right boundary
        for i in range(row):
            if board[i][0] == "O":
                dfs(i,0)

            if board[i][col - 1] == "O":
                dfs(i, col-1)

        # traverse top and bottom boundary
        for j in range(col):
            if board[0][j] == "O":
                dfs(0,j)
            
            if board[row - 1][j] == 'O':
                dfs(row - 1, j)

        for i in range(row):
            for j in range(col):
                if board[i][j] == "O":
                    board[i][j] = "X"

                elif board[i][j] == "S":
                    board[i][j] = "O"

        
