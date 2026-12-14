# 이분 탐색 / 정렬 / 구간

## 짧은 설명

이분 탐색은 정렬된 공간에서 답을 절반씩 줄여 찾는 패턴이고, 정렬은 비교 기준을 고정해 문제를 단순화한다. 구간 문제는 보통 정렬 후 겹침 여부를 순차적으로 처리한다.

## 언제 쓰는가

- 정렬된 배열에서 값이나 경계를 찾을 때
- `최소/최대 가능한 값`을 답으로 탐색할 때
- 겹치는 구간을 병합하거나 제거해야 할 때

## 기본 파이썬 템플릿

```python
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

## 자주 하는 실수

- `left <= right`와 `left < right` 케이스를 혼동함
- 중간값 갱신 후 왼쪽/오른쪽 이동을 잘못해 무한 루프가 남
- 구간 정렬 기준을 시작점/끝점 중 잘못 잡음
- 정답 이분 탐색에서 판별 함수 조건을 불명확하게 둠

## 필수 암기

- <= vs <	마지막 후보를 검사해야 하는가?
- mid ± 1 vs mid	mid를 정답 후보에서 제거해도 되는가?
- 내림 vs 올림	탐색 범위가 반드시 줄어드는가?
- return	종료 시 변수가 무엇을 의미하는가?