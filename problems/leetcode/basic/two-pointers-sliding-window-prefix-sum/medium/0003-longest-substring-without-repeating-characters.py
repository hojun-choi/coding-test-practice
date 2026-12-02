"""
문제: 중복 없는 가장 긴 부분 문자열
난이도: 보통
분류: 투 포인터 / 슬라이딩 윈도우 / 누적합
링크: https://leetcode.com/problems/longest-substring-without-repeating-characters/

학습 계획:
- 주차: 2
- 일차: 3
- 역할: 연습
- 과제:
  - 윈도우 내 포함 여부를 추적하고 올바르게 축소한다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    class Solution:
      def lengthOfLongestSubstring(self, s: str) -> int:
          left = 0
          right = 1
          max_len = 0
          while right < len(s):
              while s[right] in s[left:right]:
                  left += 1
              right +=1
              max_len = max(max_len,right-left)

          return max_len
  '''

시간 복잡도:
- O(n2)

공간 복잡도:
- O(n)

상태:
- 미해결

실수:
- 아직 없음.

재풀이:
  아이디어:
  -

  코드:
    '''
      class Solution:
        def lengthOfLongestSubstring(self, s: str) -> int:
            left = 0
            max_len = 0
            seen = set()

            for right in range(len(s)):
                while s[right] in seen:
                    seen.remove(s[left])
                    left += 1

                seen.add(s[right])
                max_len = max(max_len, right - left + 1)

            return max_len
    '''

  시간 복잡도:
  - O(n)

  공간 복잡도:
  - O(n)
"""
