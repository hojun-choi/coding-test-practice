"""
문제: 썩는 오렌지
난이도: 보통
분류: BFS / DFS / 그래프 / 트리
링크: https://leetcode.com/problems/rotting-oranges/

학습 계획:
- 주차: 4
- 일차: 3
- 역할: 연습
- 과제:
  - 다중 시작점 BFS로 레이어 단위 시간을 추적한다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    from collections import deque
    class Solution:
        def orangesRotting(self, grid: list[list[int]]) -> int:
            row = len(grid)
            col = len(grid[0])

            orange_num = 0
            queue = deque()

            for r in range(row):
                for c in range(col):
                    if grid[r][c] == 2:
                        queue.append((r,c,0))
                    elif grid[r][c] == 1:
                        orange_num += 1

            max_lv = 0

            while queue:
                r,c,lv = queue.popleft()
                if grid[r][c]==1:
                    orange_num -= 1
                    grid[r][c] = 2
                if lv > max_lv:
                    max_lv = lv
                for ir,ic in [(1,0),(-1,0),(0,1),(0,-1)]:
                    nr = r+ir
                    nc = c+ic
                    if 0<=nr<row and 0<=nc<col and grid[nr][nc]==1:
                        queue.append((nr,nc,lv+1))

            if orange_num != 0:
                return -1
            return max_lv
        
  '''

시간 복잡도:
- O(M * N)

공간 복잡도:
- O(M * N)

상태:
- 해결

실수:
- 아직 없음.

재풀이:
  아이디어: 큐에 넣는 즉시 방문 처리하여 개수 차감
  -

  코드:
    '''
      from collections import deque

      class Solution:
          def orangesRotting(self, grid: list[list[int]]) -> int:
              row, col = len(grid), len(grid[0])
              orange_num = 0
              queue = deque()

              for r in range(row):
                  for c in range(col):
                      if grid[r][c] == 2:
                          queue.append((r, c, 0))
                      elif grid[r][c] == 1:
                          orange_num += 1

              max_lv = 0

              while queue:
                  r, c, lv = queue.popleft()
                  max_lv = max(max_lv, lv)
                  
                  for ir, ic in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                      nr, nc = r + ir, c + ic
                      if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1:
                          # 큐에 넣는 즉시 방문(부패) 처리 및 개수 차감
                          grid[nr][nc] = 2
                          orange_num -= 1
                          queue.append((nr, nc, lv + 1))

              return -1 if orange_num != 0 else max_lv
    '''

  시간 복잡도:
  - O(M * N)

  공간 복잡도:
  - O(M * N)
  -
"""
