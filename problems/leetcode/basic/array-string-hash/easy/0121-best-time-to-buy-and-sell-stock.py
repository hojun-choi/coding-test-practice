"""
문제: 주식을 사고팔기 가장 좋은 시점
난이도: 쉬움
분류: 배열 / 문자열 / 해시
링크: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

학습 계획:
- 주차: 1
- 일차: 2
- 역할: 연습
- 과제:
  - 진행 중 최솟값과 최대 이익을 추적한다.

아이디어:
- 이중루프 돌기

코드:
  '''
  class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        len_prices = len(prices)
        output = 0
        for n in range(len_prices):
            buy = prices[n]
            for n2 in range(n+1, len_prices):
                if prices[n2] > output + buy:
                    output = prices[n2]-buy

        return output
  '''

시간 복잡도:
- O(n^2). n은 입력 리스트의 길이이다.

공간 복잡도:
- O(1). 추가 자료구조를 사용하지 않는다.

상태:
- 해결

실수:
- 아직 없음.

재풀이:
  아이디어:
  - 최소값 최대값을 저장하는게 아닌 최소값과 최대이익을 저장하기.

  코드:
    '''
    class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)

        return max_profit
    '''

  시간 복잡도:
  - O(n). n은 입력 리스트의 길이이다.

  공간 복잡도:
  - O(1). 상수 크기의 추가 공간만 사용한다.
"""
