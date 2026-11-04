class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COL = len(grid[0])


        def helper (r, c):
            visited = set()
            q = deque()
            visited.add((r,c))

            q.append((r, c, 0))

            directions = [(1, 0), (0, 1)]
            step = 0
            while q:
                id_r, id_c, steps = q.popleft()

                if grid[0][0] != 0:
                    return -1

                if id_r == ROWS-1 and id_c == COL - 1:
                    return steps

                for d_r, d_c in directions:
                    n_r = id_r + d_r
                    n_c = id_c + d_c
                    if n_r in range(ROWS) and n_c in range(COL) and grid[n_r][n_c] == 0 and (n_r, n_c) not in visited:
                        q.append((n_r, n_c, steps + 1))
                        visited.add((n_r, n_c))
            
            return float('inf')



        path = helper(0,0)
        # for i in range(ROWS):
        #     for j in range(COL):
        #         if grid[i][j] == 0:
        #             path = min(path, helper(i, j))


        return -1 if path == float('inf') else path
