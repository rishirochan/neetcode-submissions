class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROW, COL = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        q = deque()
        visit = set()

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visit.add((r,c))
        
        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist

                for dr, dc in directions:
                    ur, uc = r + dr, c + dc
                    if ur < 0 or uc < 0 or ur >= ROW or uc >= COL or (ur, uc) in visit or grid[ur][uc] == -1:
                        continue
                    q.append((ur,uc))
                    visit.add((ur,uc))
            dist += 1