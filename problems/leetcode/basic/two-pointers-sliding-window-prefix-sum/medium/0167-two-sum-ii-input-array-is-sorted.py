"""
문제: 두 수의 합 II - 정렬된 배열 입력
난이도: 보통
분류: 투 포인터 / 슬라이딩 윈도우 / 누적합
링크: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

학습 계획:
- 주차: 2
- 일차: 2
- 역할: 연습
- 과제:
  - 해시 맵 대신 정렬 배열 투 포인터를 사용한다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers)-1
        while(left<right):
            sum = numbers[left] + numbers[right]
            if sum > target:
                right -= 1
                continue
            elif sum < target:
                left += 1
                continue
            else:
                return [left+1,right+1]
        return [0,0]
  '''

시간 복잡도:
- O(n)

공간 복잡도:
- O(n)

상태:
- 미해결

실수:
- 아직 없음.

재풀이:
  아이디어:
  - continue굳이 필요 없음

  코드:
    '''
      class Solution:
      def twoSum(self, numbers: list[int], target: int) -> list[int]:
          left = 0
          right = len(numbers) - 1

          while left < right:
              total = numbers[left] + numbers[right]

              if total > target:
                  right -= 1
              elif total < target:
                  left += 1
              else:
                  return [left + 1, right + 1]
    '''

  시간 복잡도:
  -

  공간 복잡도:
  -
"""
