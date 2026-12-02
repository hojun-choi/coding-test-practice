"""
문제: 가장 긴 공통 접두사
난이도: 쉬움
분류: 배열 / 문자열 / 해시
링크: https://leetcode.com/problems/longest-common-prefix/

학습 계획:
- 주차: 1
- 일차: 2
- 역할: 연습
- 과제:
  - 문자열 비교와 조기 종료 로직을 점검한다.

아이디어:
- 최소길이 찾고 그 길이만큼 비교하면서 다르면 바로 리턴하는 방식으로 풀이.

코드:
  '''
  class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        len_min=len(strs[0])
        for st in strs:
            if len(st) < len_min:
                len_min = len(st)
        if len_min==0:
            return ""
        for n in range(len_min):
            word = strs[0][n]
            for st in strs:
                if st[n] != word:
                    if n == 0:
                        return ""
                    return st[0:n]

        return st[0:len_min]

  '''

시간 복잡도:
- O(n*m). n은 문자열 개수, m은 가장 짧은 문자열의 길이이다.

공간 복잡도:
- 출력 문자열을 제외하면 O(1), 출력 문자열을 포함하면 O(m)이다.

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
