"""
문제: 집 도둑
난이도: 보통
분류: 동적 계획법
링크: https://leetcode.com/problems/house-robber/

학습 계획:
- 주차: 7
- 일차: 2
- 역할: 연습
- 과제:
  - 각 집을 털지 건너뛸지 선택한다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    class Solution:
      def rob(self, nums: list[int]) -> int:
          n = len(nums)
          dp = [0]*n
          dp[0] = nums[0]
          dp[1] = max(nums[0],nums[1])
          for i in range(2,n):
              dp[i] = max(dp[i-1],dp[i-2]+nums[i])

          return dp[n-1]
  '''

시간 복잡도:
- O(n)

공간 복잡도:
- O(n)

상태:
- 해결

실수:
- 아직 없음.

재풀이:
  아이디어:
  - n == 1인 경우에 dp[0]까지만 존재해야하므로 if문으로 return해줘야함.

  코드:
    '''
      class Solution:
        def rob(self, nums: list[int]) -> int:
            n = len(nums)
            dp = [0]*n
            dp[0] = nums[0]
            if n == 1:
                return dp[n-1]
            dp[1] = max(nums[0],nums[1])
            for i in range(2,n):
                dp[i] = max(dp[i-1],dp[i-2]+nums[i])

            return dp[n-1]
    '''

  시간 복잡도:
  -

  공간 복잡도:
  -
"""
