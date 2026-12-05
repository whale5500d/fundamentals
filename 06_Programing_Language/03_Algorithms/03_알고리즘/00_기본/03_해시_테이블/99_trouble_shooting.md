# Trouble Shooting

## 261205

### 개념 학습 정리 - 존재 여부 (배열과 Set의 비교)

- 기존

  ```python
  hash = []

  for value in input_list:
    if value in hash:
      # ...

    hash.append(value)
  ```

- 개선

  ```python
  hash = set()

  for value in input_list:
    if value in hash:
      # ...

    hash.add(value)
  ```

- 원인: list의 in은 O(N), set의 in은 평균 O(1)이므로, 속도 개선이 가능하다.

### 개념 학습 정리 - 빈도수 (초기값 오류)

- 오류

  ```python
  if not count_by_value.get(value):
      count_by_value[value] = 0
  else:
      count_by_value[value] = count_by_value[value] + 1
  ```

- 정답

  ```python
  count_by_value[value] = count_by_value.get(value, 0) + 1
  ```

- 원인: 첫 등장에 0으로 저장하고, 횟수가 0이면 not 0이 참이 되어 다음 등장에서 0으로 되돌린다. [2, 2, 2]의 횟수가 계속 0이 된다.
- 해결: 기본값 default를 조회하는 get 방식을 사용한다.
