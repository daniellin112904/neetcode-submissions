"""
input: grid
output: int # of unique paths
understand:
-start is at 0,0
-end is at m-1, n-1
-anything marked 1 is an obstacle (cannot cross)
"""
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows, cols = len(obstacleGrid), len(obstacleGrid[0])
        grid = [[0 for _ in range(cols)] for _ in range(rows)]

        def dfs(r, c):
            if (r < 0 or r == rows or c < 0 or c == cols or obstacleGrid[r][c] == 1):
                return 0

            if (r == rows - 1 and c == cols - 1):
                return 1

            if grid[r][c] != 0:
                return grid[r][c]
            paths = (dfs(r + 1, c) + dfs(r, c + 1))
            grid[r][c] = paths
            return paths

        total = dfs(0, 0)
        for r in grid:
            print(r)
        return total