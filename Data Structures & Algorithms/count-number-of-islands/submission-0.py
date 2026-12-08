class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        m = len(grid) # number of elements in the row
        n = len(grid[0]) #number of elements in coloumn 

        def dfs(i,j):

            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != '1':
                return
            else:
                grid[i][j] = '0'

                dfs(i , j+1)
                dfs(i+1 , j)
                dfs(i , j-1)
                dfs(i-1 , j)

            
        num_of_island = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    num_of_island +=1
                    dfs(i,j)
        
        return num_of_island

        