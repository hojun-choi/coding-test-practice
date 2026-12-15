"""
문제: 섬의 개수
난이도: 보통
분류: BFS / DFS / 그래프 / 트리
링크: https://leetcode.com/problems/number-of-islands/

학습 계획:
- 주차: 4
- 일차: 2
- 역할: 연습
- 과제:
  - 격자에서 연결 요소의 개수를 센다.

아이디어:
- 섬 발견하면 n개수를 올리고 섬 전체를 순환해서 0으로 만드는 isOne로직을 돌림.

코드:
  '''
    class Solution:
      def numIslands(self, grid: List[List[str]]) -> int:
          row = len(grid)
          col = len(grid[0])

          visited = set()
          n = 0

          def isOne(r,c):
              visited.add((r,c))
              if grid[r][c] == '1':
                  grid[r][c] = '0'
                  for ir,ic in [(1,0),(-1,0),(0,1),(0,-1)]:
                      nr = r + ir
                      nc = c + ic
                      if 0<=nr<row and 0<=nc<col:
                          isOne(nr,nc)


          for r in range(row):
              for c in range(col):
                  if (r,c) not in visited:
                      if grid[r][c] == '1':
                          n += 1
                      isOne(r,c)

          return n
                    

  '''

시간 복잡도:
- O(M * N)

공간 복잡도:
- O(M * N)

상태:
- 해결

실수:
- visited가 필요가 없음

재풀이:
  아이디어: 섬전체를 0으로 만드는 함수에서 '1'임을 확인하기 때문에 이미 섬을 탐방한 경우 0으로 되어있어 이미 지나온 섬인지 검사할 필요가 없음.
  -

  코드:
    '''
      class Solution:
        def numIslands(self, grid: List[List[str]]) -> int:
            row, col = len(grid), len(grid[0])
            n = 0

            def dfs(r, c):
                # 범위를 벗어나거나 육지('1')가 아니면 즉시 종료
                if r < 0 or r >= row or c < 0 or c >= col or grid[r][c] != '1':
                    return
                
                grid[r][c] = '0'  # 방문 처리 (물로 변경)
                dfs(r + 1, c)
                dfs(r - 1, c)
                dfs(r, c + 1)
                dfs(r, c - 1)

            for r in range(row):
                for c in range(col):
                    if grid[r][c] == '1':  # 육지를 발견했을 때만 카운트 및 탐색
                        n += 1
                        dfs(r, c)

            return n
    '''

  시간 복잡도:
  - O(M * N)

  공간 복잡도:
  - O(M * N)
"""
