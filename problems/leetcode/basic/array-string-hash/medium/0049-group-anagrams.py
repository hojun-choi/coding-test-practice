"""
문제: 애너그램 묶기
난이도: 보통
분류: 배열 / 문자열 / 해시
링크: https://leetcode.com/problems/group-anagrams/

학습 계획:
- 주차: 1
- 일차: 3
- 역할: 연습
- 과제:
  - 묶을 문자열에 대해 안정적인 해시 키를 고른다.

아이디어:
- counter로 묶어서 key값으로 운

코드:
  '''
    from collections import Counter

    class Solution:
        def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
            seen = {}
            for str in strs:
                str_counter = tuple(sorted(Counter(str).items()))
                if str_counter in seen:
                    seen[str_counter].append(str)
                else:
                    seen[str_counter]=[str]
            return list(seen.values())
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
  - counter->tuple로 갈 것도 없이 정렬해서 key값으로 사용해도 됨

  코드:
    '''
      class Solution:
      def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
          seen = {}

          for s in strs:
              key = "".join(sorted(s))

              if key in seen:
                  seen[key].append(s)
              else:
                  seen[key] = [s]

          return list(seen.values())
    '''

  시간 복잡도:
  - O(n)

  공간 복잡도:
  - O(n)
"""
