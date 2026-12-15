"""
문제: 플러드 필
난이도: 쉬움
분류: BFS / DFS / 그래프 / 트리
링크: https://leetcode.com/problems/flood-fill/

학습 계획:
- 주차: 4
- 일차: 1
- 역할: 개념 예제
- 과제:
  - DFS 또는 BFS로 격자 탐색을 연습한다.
  - 4주차 4일차에 순회 순서 이해를 점검하며 다시 푼다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    class Solution:
      def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
          row = len(image)
          col = len(image[0])

          visited = {(sr,sc)}
          original = image[sr][sc]

          if original == color:
              return image

          def fld(r,c):

              image[r][c] = color
              for ir,ic in [(1,0),(-1,0),(0,1),(0,-1)]:
                  tr = r+ir
                  tc = c+ic
                  if tr>=0 and tr<row and tc>=0 and tc<col:
                      if image[tr][tc] == original and (tr,tc) not in visited:
                          visited.add((tr,tc))
                          fld(tr,tc)

          fld(sr,sc)
          return image
  '''

시간 복잡도:
- O(M*N)

공간 복잡도:
- O(M*N)

상태:
- 미해결

실수:
- 아직 없음.

재풀이:
  아이디어:
  - visited를 검사를 할 필요가 없음. 만약 바뀌었다면 image[tr][tc] == original에서 걸러지기 때문.

  코드:
    '''
    '''

  시간 복잡도:
  -

  공간 복잡도:
  -
"""
