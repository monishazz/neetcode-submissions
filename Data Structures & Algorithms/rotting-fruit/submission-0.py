class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        time , fresh = 0, 0
        ROWS, COLS = len(grid), len(grid[0])

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        directions = [(1,0),(-1,0),(0,1),(0,-1)]

        while queue and fresh > 0:
            for i in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr , c + dc
                    if nr < 0 or nr == len(grid) or nc < 0 or nc == len(grid[0]) or grid[nr][nc] != 1:
                        continue
                    grid[nr][nc] = 2
                    queue.append((nr,nc))
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1
