"""
문제: 동전 교환
난이도: 보통
분류: 동적 계획법
링크: https://leetcode.com/problems/coin-change/

학습 계획:
- 주차: 7
- 일차: 3
- 역할: 연습
- 과제:
  - 금액별 최소 단계 점화식을 사용한다.

아이디어:
- 미리 최대값으로 채워두고 하나씩 내려감

코드:
  '''
    class Solution:
      def coinChange(self, coins: list[int], amount: int) -> int:
          dp = [amount + 1] * (amount + 1)
          dp[0] = 0
          for i in range(1, amount + 1):
              for c in coins:
                  if i - c >= 0:
                      dp[i] = min(dp[i], dp[i - c] + 1)
          
          return dp[amount] if dp[amount] != amount + 1 else -1
  '''

시간 복잡도:
- O(amount*len(coins))

공간 복잡도:
- O(amount)

상태:
- 해결

실수:
- 아직 없음.

재풀이:
  아이디어:
  -

  코드:
    '''
    '''

  시간 복잡도:
  -

  공간 복잡도:
  -
"""
