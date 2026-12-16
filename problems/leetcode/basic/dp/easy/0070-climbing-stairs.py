"""
문제: 계단 오르기
난이도: 쉬움
분류: 동적 계획법
링크: https://leetcode.com/problems/climbing-stairs/

학습 계획:
- 주차: 7
- 일차: 1
- 역할: 개념 예제
- 과제:
  - 상태, 초기값, 점화식을 명확히 정의한다.
  - 7주차 4일차에 기억만으로 다시 푼다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    class Solution:
      def climbStairs(self, n: int) -> int:
          def df(rest):
              if rest > 2:
                  return df(rest-1)+df(rest-2)
              elif rest == 2:
                  return 2
              elif rest == 1:
                  return 1

          return df(n)
  '''

시간 복잡도:
- O(2^n)

공간 복잡도:
- O(n)

상태:
- 해결

실수:
- 아직 없음.

재풀이:
  아이디어: 중복해서 생기는 하위조합을 관리해서 캐시처럼 꺼내씀.
  -

  코드:
    '''
      class Solution:
        def climbStairs(self, n: int) -> int:
            memo = {}  # 계산한 값을 저장할 공간

            def df(rest):
                if rest in memo:      # 이미 계산한 적이 있으면 바로 반환
                    return memo[rest]
                if rest <= 2:
                    return rest
                
                # 처음 계산하는 값이면 memo에 저장한 뒤 반환
                memo[rest] = df(rest - 1) + df(rest - 2)
                return memo[rest]

            return df(n)
    '''

  시간 복잡도:
  - O(n)

  공간 복잡도:
  - O(n)
"""
