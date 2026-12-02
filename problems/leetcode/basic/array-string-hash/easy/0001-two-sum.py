"""
문제: 두 수의 합
난이도: 쉬움
분류: 배열 / 문자열 / 해시
링크: https://leetcode.com/problems/two-sum/

학습 계획:
- 주차: 1
- 일차: 1
- 역할: 개념 예제
- 과제:
  - 해시 맵으로 상대 값 조회를 연습한다.
  - 1주차 4일차에 힌트 없이 다시 푼다.

아이디어:
- 리스트 차례대로 확인

코드:
  '''
  class Solution:
      def twoSum(self, nums: List[int], target: int) -> List[int]:
          listN = len(nums)
          for n in range(0, listN):
              firstN = nums[n]
              targetSecondN = target - firstN
              for n2 in range(n + 1, listN):
                  if targetSecondN == nums[n2]:
                      return [n, n2]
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
  - 지나온거 다 기억 후 필요 할 때 바로 꺼내서 확인하기

  코드:
    '''
    class Solution:
        def twoSum(self, nums: List[int], target: int) -> List[int]:
            seen = {}

            for i, num in enumerate(nums):
                need = target - num

                if need in seen:
                    return [seen[need], i]

                seen[num] = i
    '''

  시간 복잡도:
  - O(n). n은 입력 리스트의 길이이다.

  공간 복잡도:
  - O(n). 지금까지 본 원소를 해시 맵에 저장한다.
"""
