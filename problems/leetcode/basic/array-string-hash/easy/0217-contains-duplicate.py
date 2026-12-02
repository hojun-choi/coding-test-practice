"""
문제: 중복 포함
난이도: 쉬움
분류: 배열 / 문자열 / 해시
링크: https://leetcode.com/problems/contains-duplicate/

학습 계획:
- 주차: 1
- 일차: 2
- 역할: 연습
- 과제:
  - 집합 기반 중복 검사로 푼다.

아이디어:
- 직접 하나씩 보면서 중복 발견 즉시 종료

코드:
  '''
  class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        num_set = set()
        for n in nums:
            if n in num_set:
                return True    
            num_set.add(n)
        return False

  class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        num_set = set(nums)
        if len(num_set) != len(nums):
            return True
        return False
  '''

시간 복잡도:
- O(n). set(n)의 시간복잡도가 O(n)

공간 복잡도:
- 모든 원소가 서로 다를 때 최악의 경우 O(n). 집합에 원소를 저장한다.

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
