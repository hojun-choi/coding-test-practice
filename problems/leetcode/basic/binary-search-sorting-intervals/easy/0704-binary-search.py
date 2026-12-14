"""
문제: 이분 탐색
난이도: 쉬움
분류: 이분 탐색 / 정렬 / 구간
링크: https://leetcode.com/problems/binary-search/

학습 계획:
- 주차: 5
- 일차: 1
- 역할: 개념 예제
- 과제:
  - 정렬된 배열에서 경계 갱신을 연습한다.
  - 5주차 4일차에 속도와 정확도를 위해 다시 푼다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    class Solution:
      def search(self, nums: list[int], target: int) -> int:
          left = 0
          right = len(nums) - 1

          while left <= right:
              mid = (left + right) // 2

              if nums[mid] > target:
                  right = mid - 1
              elif nums[mid] < target:
                  left = mid + 1
              else:
                  return mid

          return -1   
  '''

시간 복잡도:
- O(log n)

공간 복잡도:
- O(1)

상태:
- 해결

실수:
- 아직 없음.

재풀이:
  아이디어:
  	기억할 것
      <= vs <	마지막 후보를 검사해야 하는가?
      mid ± 1 vs mid	mid를 정답 후보에서 제거해도 되는가?
      내림 vs 올림	탐색 범위가 반드시 줄어드는가?
      return	종료 시 변수가 무엇을 의미하는가?

  코드:
    '''
    '''

  시간 복잡도:
  -

  공간 복잡도:
  -
"""
