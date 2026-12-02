# 5일 속성 훑기 로드맵

하루 2~3시간, 총 15문제. 문법은 안다는 전제로 **해시 → 투 포인터 → 이분 탐색 → DFS·BFS → DP** 순서로 훑는다.
매일 **개념 20~30분 → 문제 3개(20/30/40분) → 복습 20분**으로 진행한다.

- 언어는 5일 내내 하나로 고정한다. (이 저장소는 파이썬 기준)
- 막히면 `힌트 → 풀이 확인 → 닫고 재구현` 순서로 넘어간다.
- 각 문제 파일 헤더의 `아이디어`, `시간 복잡도`, `공간 복잡도`, `상태`, `실수`, `재풀이`를 직접 채운다.

## 진행 체크리스트

### 1일차 — 배열·해시

개념: [`notes/01-array-string-hash.md`](notes/01-array-string-hash.md)

- [ ] [217. 중복 포함](https://leetcode.com/problems/contains-duplicate/) — 쉬움 — `problems/leetcode/basic/array-string-hash/easy/0217-contains-duplicate.py`
- [ ] [1. 두 수의 합](https://leetcode.com/problems/two-sum/) — 쉬움 — `problems/leetcode/basic/array-string-hash/easy/0001-two-sum.py`
- [ ] [49. 애너그램 묶기](https://leetcode.com/problems/group-anagrams/) — 보통 — `problems/leetcode/basic/array-string-hash/medium/0049-group-anagrams.py`

### 2일차 — 투 포인터·슬라이딩 윈도우

개념: [`notes/02-two-pointers-sliding-window-prefix-sum.md`](notes/02-two-pointers-sliding-window-prefix-sum.md)

- [ ] [125. 유효한 팰린드롬](https://leetcode.com/problems/valid-palindrome/) — 쉬움 — `problems/leetcode/basic/two-pointers-sliding-window-prefix-sum/easy/0125-valid-palindrome.py`
- [ ] [167. 두 수의 합 II — 정렬된 배열 입력](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) — 보통 — `problems/leetcode/basic/two-pointers-sliding-window-prefix-sum/medium/0167-two-sum-ii-input-array-is-sorted.py`
- [ ] [3. 중복 없는 가장 긴 부분 문자열](https://leetcode.com/problems/longest-substring-without-repeating-characters/) — 보통 — `problems/leetcode/basic/two-pointers-sliding-window-prefix-sum/medium/0003-longest-substring-without-repeating-characters.py`

### 3일차 — 이분 탐색

개념: [`notes/05-binary-search-sorting-intervals.md`](notes/05-binary-search-sorting-intervals.md)

- [ ] [704. 이분 탐색](https://leetcode.com/problems/binary-search/) — 쉬움 — `problems/leetcode/basic/binary-search-sorting-intervals/easy/0704-binary-search.py`
- [ ] [35. 삽입 위치 탐색](https://leetcode.com/problems/search-insert-position/) — 쉬움 — `problems/leetcode/basic/binary-search-sorting-intervals/easy/0035-search-insert-position.py`
- [ ] [875. 코코의 바나나 먹기](https://leetcode.com/problems/koko-eating-bananas/) — 보통 — `problems/leetcode/basic/binary-search-sorting-intervals/medium/0875-koko-eating-bananas.py`

### 4일차 — DFS·BFS

개념: [`notes/04-bfs-dfs-graph-tree.md`](notes/04-bfs-dfs-graph-tree.md)

- [ ] [733. 플러드 필](https://leetcode.com/problems/flood-fill/) — 쉬움 — `problems/leetcode/basic/bfs-dfs-graph-tree/easy/0733-flood-fill.py`
- [ ] [200. 섬의 개수](https://leetcode.com/problems/number-of-islands/) — 보통 — `problems/leetcode/basic/bfs-dfs-graph-tree/medium/0200-number-of-islands.py`
- [ ] [994. 썩는 오렌지](https://leetcode.com/problems/rotting-oranges/) — 보통 — `problems/leetcode/basic/bfs-dfs-graph-tree/medium/0994-rotting-oranges.py`

### 5일차 — DP

개념: [`notes/07-dp.md`](notes/07-dp.md)

- [ ] [70. 계단 오르기](https://leetcode.com/problems/climbing-stairs/) — 쉬움 — `problems/leetcode/basic/dp/easy/0070-climbing-stairs.py`
- [ ] [198. 집 도둑](https://leetcode.com/problems/house-robber/) — 보통 — `problems/leetcode/basic/dp/medium/0198-house-robber.py`
- [ ] [322. 동전 교환](https://leetcode.com/problems/coin-change/) — 보통 — `problems/leetcode/basic/dp/medium/0322-coin-change.py`

---

## 1일차 개념 — 배열·해시

### 1. 배열과 해시를 언제 쓰는가

- 배열은 **순서**가 있고 인덱스로 `O(1)` 접근이 된다. 대신 "값이 있는지"를 매번 찾으면 `O(n)`이다.
- 해시(`set`, `dict`)는 **값을 메모리에 저장해 조회를 평균 `O(1)`로 줄인다.**
- 핵심 질문은 항상 하나다. **"무엇을 키로 저장할 것인가?"**
  - 값의 존재 여부만 필요 → `set`
  - 값과 인덱스/횟수를 같이 저장 → `dict`
  - 같은 그룹끼리 묶기 → "정규화된 문자열/튜플"을 키로 사용

### 2. `Set`과 `Map(dict)`의 차이

| 구분 | `set` | `dict` (맵) |
|---|---|---|
| 저장 형태 | 값만 | 키 → 값 |
| 주 용도 | 중복 제거, 존재 확인 | 값 → 인덱스, 값 → 횟수, 그룹화 |
| 조회 | `x in s` | `x in d`, `d[x]`, `d.get(x)` |
| 중복 키 | 불가 | 기존 값 덮어씀 |

```python
nums = [3, 1, 3, 2]

s = set(nums)
print(3 in s)

seen = {}
for i, num in enumerate(nums):
    if num in seen:
        print("중복:", num, "이전 인덱스:", seen[num])
        break
    seen[num] = i
```

- `set(nums)`는 리스트를 한 번 훑으므로 `O(n)`.
- `dict`와 `set`의 키는 **해시 가능해야** 한다. 리스트는 키가 될 수 없고, 튜플은 가능하다.
- `d.get(키, 기본값)`은 키가 없을 때 `KeyError` 없이 기본값을 준다. 빈도수 셀 때 자주 쓴다.

### 3. 값과 인덱스를 함께 저장하기

`두 수의 합`의 핵심은 이중 반복문을 없애는 것이다.
현재 값 `num`을 볼 때 필요한 상대 값은 `목표값 - num`이다.
**"내가 지나온 값 → 그 값의 인덱스"** 를 `dict`에 저장해 두면, 상대 값이 이미 지나왔는지 `O(1)`에 확인할 수 있다.

```python
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i
```

- 모든 쌍을 보는 완전 탐색은 `O(n^2)`, 해시는 시간 `O(n)` / 공간 `O(n)`.
- `need`를 먼저 확인하고 `seen`에 넣는 **순서**가 중요하다. 같은 원소를 두 번 쓰면 안 되기 때문이다.

### 4. 문자열을 같은 기준의 키로 묶기

`애너그램 묶기`는 "구성 문자가 같은 문자열"을 같은 그룹으로 묶는다.
비교 기준을 **정렬된 문자열**로 정규화하면, 애너그램은 모두 같은 키가 된다.

```python
from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        groups[key].append(s)
    return list(groups.values())
```

- `sorted(s)`는 문자열을 문자 리스트로 바꿔 정렬하므로 문자열 길이 `k`에 대해 `O(k log k)`.
- 전체 시간은 `O(n * k log k)`, 공간은 결과를 포함해 `O(n * k)`.
- 정렬 대신 **문자 빈도 26개를 튜플로 만든 키**를 쓰면 `O(n * k)`로 줄일 수 있다.
- `defaultdict(list)`를 쓰면 `if key not in groups` 분기를 없앨 수 있다.

### 5. 1일차에서 자주 하는 실수

- `list`로 `in` 검사를 해서 의도치 않게 `O(n^2)`가 되는 것.
- `두 수의 합`에서 `seen`에 먼저 넣고 `need`를 확인해 자기 자신을 재사용하는 것.
- 애너그램 키를 `set(s)`로 만들어 문자 개수 차이를 놓치는 것. `"aab"`와 `"abb"`는 set이 같다.
- 키를 만들 때마다 문자열을 복사해 공간을 과하게 쓰는 것.

---

## 2일차 개념 — 투 포인터·슬라이딩 윈도우

### 1. 양끝에서 움직이는 두 포인터

정렬되었거나 대칭 비교가 가능한 대상에서 `left`, `right`를 양끝에 두고 서로 다가오게 한다.
`left < right` 동안 움직이며, 각 문자가 최대 한 번씩만 처리되므로 `O(n)`이 된다.

```python
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
```

- 영문/숫자만 비교하려면 `isalnum()`으로 건너뛴다.
- 대소문자 무시는 `lower()`로 맞춘다.
- 시간 `O(n)`, 추가 공간 `O(1)`. (정규화 문자열을 새로 만들면 공간 `O(n)`)

### 2. 정렬된 배열에서 두 포인터로 합 찾기

`두 수의 합 II`는 배열이 정렬되어 있다는 조건 덕분에 해시 없이 풀 수 있다.

```python
def two_sum_sorted(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
```

- 합이 목표값보다 **작으면** 더 큰 값이 필요하므로 `left += 1`.
- 합이 목표값보다 **크면** 더 작은 값이 필요하므로 `right -= 1`.
- 시간 `O(n)`, 추가 공간 `O(1)`.
- 1일차의 `두 수의 합`(정렬 X, 해시)과 비교하면 **정렬 조건이 공간을 `O(n)`에서 `O(1)`로 줄여준다.**
- 대신 정렬되지 않은 원본 배열이면 먼저 정렬하는 비용 `O(n log n)`을 고려해야 한다.

### 3. 슬라이딩 윈도우

연속 구간 `[left, right]`를 유지하면서, 조건을 만족할 때는 `right`를 늘리고 조건이 깨지면 `left`를 줄인다.
"가장 긴/짧은 연속 구간" 문제의 기본형이다.

```python
def longest_unique_substring(s):
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best
```

- `last_seen`은 문자 → 마지막 인덱스.
- 중복 문자가 현재 윈도우 안에 있으면 `left`를 그 문자 다음으로 점프시킨다.
- `last_seen[ch] >= left` 조건이 중요하다. 윈도우 밖의 과거 위치는 무시해야 한다.
- 오른쪽 포인터는 한 번만 전진하고 왼쪽 포인터도 뒤로 가지 않으므로 시간 `O(n)`, 공간은 문자 종류 수 `O(k)`.
- 집합으로 구현할 경우 `while s[right] in window` 동안 `left`를 하나씩 옮겨도 되지만, 위 방식이 점프라 더 빠르다.

### 4. 슬라이딩 윈도우에서 자주 하는 실수

- 축소 조건을 반대로 써서 윈도우가 절대 줄지 않는 것.
- `left`를 갱신한 뒤 `last_seen`을 갱신하는 등 **갱신 순서**를 섞는 것.
- 윈도우 밖의 중복까지 고려해 `left`를 불필요하게 되돌리는 것.
- **음수가 섞인 배열**에서 "합이 k 이상" 같은 조건에 일반 슬라이딩 윈도우를 쓰는 것. (이 경우 누적합 등 다른 접근 필요)
- `right - left + 1`과 `right - left`를 혼동해 길이를 1 작게 세는 것.

### 5. 2일차 체크 포인트

- `125`는 "양끝 비교 + 문자 필터링"만 연습한다.
- `167`은 1일차 `Two Sum`과 **왜 공간 복잡도가 달라지는지** 한 줄로 적는다.
- `3`은 윈도우를 유지하는 상태가 `set`인지 `dict`인지 먼저 정하고 시작한다.

---

## 3일차 개념 — 이분 탐색

### 1. 기본 형태

정렬된 배열에서 `left`, `right`, `mid`를 두고 매번 범위를 절반으로 줄인다. 시간 `O(log n)`.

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

- `left <= right`는 "후보가 하나 남을 때까지" 확인하는 형태.
- 파이썬에서는 정수 오버플로 걱정이 없지만, 다른 언어에서는 `left + (right - left) // 2`를 쓴다.

### 2. 경계 찾기

값이 없을 때 **들어갈 위치**는 목표값보다 크거나 같은 첫 인덱스(하한)다.

```python
def search_insert(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left
```

- `right = len(nums)`로 두면 "맨 끝에 삽입" 경우도 자연스럽게 처리된다.
- 종료 후 `left == right`가 정답 위치다.

### 3. 정답의 범위를 이분 탐색

"속도 `k`가 빠를수록 제한 시간 안에 끝내기 쉽다"는 **단조성**이 핵심이다.
`k`가 가능한지 판정하는 함수를 만들고, 가능한 `k`의 최솟값을 이분 탐색한다.

```python
def min_eating_speed(piles, h):
    def can_finish(speed):
        hours = sum((pile + speed - 1) // speed for pile in piles)
        return hours <= h

    left, right = 1, max(piles)
    while left < right:
        mid = (left + right) // 2
        if can_finish(mid):
            right = mid
        else:
            left = mid + 1
    return left
```

- `(pile + speed - 1) // speed`는 올림 나눗셈.
- 탐색 범위는 `1 ~ max(piles)`.
- `can_finish`가 단조(참 → 참, 거짓 → 거짓)여야 이분 탐색이 성립한다.
- 시간 `O(n log max(piles))`, 공간 `O(1)`.
- 이분 탐색에서 자주 하는 실수: `mid` 갱신 후 `left`/`right` 이동을 빠뜨려 무한 루프, `left < right`와 `left <= right`를 섞는 것.

---

## 4일차 개념 — DFS·BFS

### 1. DFS (재귀 또는 스택)

한 경로를 끝까지 들어간 뒤 되돌아온다. 연결된 영역을 표시하거나 전체를 탐색할 때 쓴다.

```python
def flood_fill(image, sr, sc, color):
    old = image[sr][sc]
    if old == color:
        return image

    rows, cols = len(image), len(image[0])

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if image[r][c] != old:
            return
        image[r][c] = color
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    dfs(sr, sc)
    return image
```

- 시작 색과 새 색이 같으면 무한 재귀가 될 수 있으므로 먼저 종료한다.
- 방문 표시를 색 변경으로 대신하면 별도 `visited`가 필요 없다.

### 2. 연결된 영역 세기

전체 격자를 돌다가 육지를 만나면 DFS/BFS로 연결된 육지를 모두 물로 바꾸고 카운트를 1 증가시킨다.

```python
def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)

    return count
```

- 시간 `O(rows * cols)`, 공간은 재귀 깊이 최악 `O(rows * cols)`.
- 방문 처리를 **들어가자마자** 해야 중복 탐색을 막는다.

### 3. 여러 시작점 BFS

썩은 오렌지를 전부 큐에 넣고 BFS를 돌린다. BFS 레벨이 곧 경과 시간이다.

```python
from collections import deque

def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    minutes = 0
    while q and fresh > 0:
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
        minutes += 1

    return minutes if fresh == 0 else -1
```

- 큐에 넣을 때 방문 처리를 해야 같은 칸이 여러 번 들어가지 않는다.
- `for _ in range(len(q))`로 한 레벨(1분)씩 처리한다.
- `fresh > 0` 조건으로 불필요한 마지막 증가를 막는다.
- 시간 `O(rows * cols)`, 공간 `O(rows * cols)`.

### 4. DFS와 BFS 선택 기준

- 연결 영역 표시/개수: DFS가 구현이 짧다.
- **최단 거리/최소 시간**: BFS.
- 여러 시작점에서 동시에 퍼지는 과정: 다중 시작점 BFS.
- 재귀 깊이가 너무 깊을 수 있으면 DFS를 스택으로 바꾸거나 BFS를 쓴다.

---

## 5일차 개념 — DP

### 1. DP를 쓰기 전에 적어야 하는 것

1. `dp[i]`의 의미를 **한 문장**으로 정의
2. 초기값
3. 점화식
4. 계산 순서 (앞 → 뒤)
5. 불가능한 상태를 어떻게 표현할지

처음에는 공간 최적화보다 **배열로 명확하게** 구현한다.

### 2. 계단 오르기

`dp[i] = i번째 계단에 오르는 방법의 수`

```python
def climb_stairs(n):
    if n <= 2:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2
    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]
```

- 마지막 한 번에 1칸 또는 2칸을 오르므로 두 경우의 합.
- 시간 `O(n)`, 공간 `O(n)` → 변수 2개로 `O(1)` 최적화 가능.

### 3. 집 도둑

`dp[i] = i번째 집까지 고려했을 때 훔칠 수 있는 최대 금액`

```python
def rob(nums):
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    dp = [0] * len(nums)
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])
    for i in range(2, len(nums)):
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
    return dp[-1]
```

- 현재 집을 **건너뛰면** `dp[i - 1]`, **선택하면** `dp[i - 2] + nums[i]`.
- 인접한 두 집을 동시에 선택할 수 없다는 조건이 점화식에 반영된다.
- 시간 `O(n)`, 공간 `O(n)` → `O(1)` 최적화 가능.

### 4. 동전 교환

`dp[a] = 금액 a를 만드는 최소 동전 개수`

```python
def coin_change(coins, amount):
    INF = amount + 1
    dp = [INF] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return -1 if dp[amount] == INF else dp[amount]
```

- `dp[0] = 0`, 나머지는 불가능을 뜻하는 큰 값으로 초기화.
- 각 금액마다 모든 동전을 시도해 최솟값을 갱신한다.
- `dp[amount]`가 초기값 그대로면 만들 수 없다는 뜻이므로 `-1`.
- 시간 `O(amount * len(coins))`, 공간 `O(amount)`.

### 5. DP에서 자주 하는 실수

- `dp[i]`의 의미를 정하지 않고 점화식부터 쓰는 것.
- 초기값을 빠뜨려 인덱스 에러가 나거나 0으로 잘못 채우는 것.
- "불가능"을 0으로 표현해 최솟값 갱신을 망치는 것. (`Coin Change`에서 특히)
- 경우의 수 문제와 최소/최대 문제를 같은 점화식으로 접근하는 것.

---

## 매일 복습 기록 양식

각 문제 파일 헤더에 아래를 한 줄씩 남긴다.

- 사용한 개념:
- 시간 복잡도 / 공간 복잡도:
- 실수한 조건:
- 다음에 다시 볼 시점 (`재풀이`):
