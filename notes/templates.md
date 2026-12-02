# 템플릿

실전에서 자주 꺼내 쓰는 최소 템플릿만 모아둔 페이지입니다.

## 빠른 빈도수 세기

```python
freq = {}
for x in nums:
    freq[x] = freq.get(x, 0) + 1
```

## 투 포인터

```python
left, right = 0, len(nums) - 1
while left < right:
    if condition:
        left += 1
    else:
        right -= 1
```

## 슬라이딩 윈도우

```python
left = 0
for right in range(len(nums)):
    # nums[right] 추가
    while need_shrink:
        # nums[left] 제거
        left += 1
```

## BFS

```python
from collections import deque

q = deque([start])
visited = {start}
while q:
    node = q.popleft()
```

## DFS (재귀)

```python
def dfs(node):
    if node is None:
        return
    for nxt in graph[node]:
        dfs(nxt)
```

## 이분 탐색

```python
left, right = 0, len(nums) - 1
while left <= right:
    mid = (left + right) // 2
```

## 힙

```python
import heapq

heap = []
heapq.heappush(heap, value)
value = heapq.heappop(heap)
```

## 1차원 DP

```python
dp = [0] * (n + 1)
for i in range(1, n + 1):
    dp[i] = ...
```

## 행렬 방향

```python
dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
```
