"""
문제: 유효한 팰린드롬
난이도: 쉬움
분류: 투 포인터 / 슬라이딩 윈도우 / 누적합
링크: https://leetcode.com/problems/valid-palindrome/

학습 계획:
- 주차: 2
- 일차: 1
- 역할: 개념 예제
- 과제:
  - 문자 필터링과 함께 투 포인터 이동을 연습한다.
  - 2주차 4일차에 속도를 높여 다시 푼다.

아이디어:
- 아직 작성하지 않음.

코드:
  '''
    class Solution:
    def isPalindrome(self, s: str) -> bool:
        alnum_s = ''.join(c.lower() for c in s if c.isalnum() and c.isascii())
        left = 0
        right = len(alnum_s)-1
        while(left<right):
            if alnum_s[left] == alnum_s[right]:
                left+=1
                right-=1
                continue
            else:
                return False
        return True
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
  - 처음부터 문자열로 바로 비교도 가능

  코드:
    '''
      class Solution:
      def isPalindrome(self, s: str) -> bool:
          s = ''.join(c.lower() for c in s if c.isalnum())
          return s == s[::-1]
    '''

  시간 복잡도:
  -

  공간 복잡도:
  -
"""
