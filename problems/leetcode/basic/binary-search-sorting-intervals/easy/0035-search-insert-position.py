"""
문제: 삽입 위치 탐색
난이도: 쉬움
분류: 이분 탐색 / 정렬 / 구간
링크: https://leetcode.com/problems/search-insert-position/

학습 계획:
- 주차: 5
- 일차: 2
- 역할: 연습
- 과제:
  - 정확한 일치 또는 삽입 위치를 깔끔하게 찾는다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while(left<=right):
            ptr = (left+right) // 2
            if nums[ptr] > target:
                right = ptr - 1
            elif nums[ptr] < target:
                left = ptr + 1
            else:
                return ptr
        return left
  '''

시간 복잡도:
- O(logn)

공간 복잡도:
- O(1)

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
