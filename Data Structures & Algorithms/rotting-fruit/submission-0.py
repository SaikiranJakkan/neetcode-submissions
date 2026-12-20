class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        self.fresh = 0
        time = 0

        q = collections.deque()

        def rot(r, c):
            if (r<0 or r==rows or c<0 or c==cols 
                or grid[r][c] != 1):
                return
            
            self.fresh -= 1
            grid[r][c] = 2
        
            q.append((r, c))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    self.fresh += 1

                if grid[r][c] == 2:
                    q.append((r, c))

        while q and self.fresh > 0:
            for i in range(len(q)):
                row, col = q.popleft()

                rot(row + 1, col)
                rot(row - 1, col)
                rot(row, col + 1)
                rot(row, col - 1)

            time += 1

        return time if self.fresh == 0 else -1


                




