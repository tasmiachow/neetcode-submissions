class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visit = set()
        islands = 0

        def dfs(r, c, visit):
            if(min(r,c)<0 or r>=rows or c>=cols or grid[r][c]=="0"):
                return 
            elif (r,c) in visit:
                return 
            
            visit.add((r,c))
            dfs(r+1, c, visit)
            dfs(r-1, c, visit)
            dfs(r, c+1, visit)
            dfs(r,c-1, visit)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]=="1" and (r,c) not in visit:
                    dfs(r,c,visit)
                    islands+=1
        return islands

