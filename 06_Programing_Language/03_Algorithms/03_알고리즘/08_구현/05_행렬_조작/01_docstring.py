# 행렬 조작(matrix manipulation)
# 2차원 배열(행렬)의 행과 열 위치를 바꾸는 규칙(회전, 전치, 반전)과
# 두 행렬을 겹쳐 비교하는 규칙을 코드로 옮기는 유형이다.
# 핵심은 인덱스 변환식이다.
# 원본의 (r, c) 위치에 있는 값이 결과의 어느 위치로 가는지를 식으로 정하면 반복문 두 개로 구현된다.

# 문제 문장의 적용 신호
# "시계 방향으로 90도 회전": 인덱스 변환식, 행과 열의 개수가 바뀜
# "열쇠를 돌리거나 움직여서": 회전 4가지 * 이동 위치 전체를 확인하는 완전 탐색
# "자물쇠의 범위를 벗어나는 부분은 무시": 겹치는 칸만 검사하고 바깥 칸은 건너뜀
# "홈과 돌기가 정확히 맞물려야": 겹친 칸에서 두 값의 합이 1인지 검사

# 문제
# rotate_clockwise: R행 C열 행렬을 시계 방향으로 90도 회전한 C행 R열 행렬을 반환한다. 원본은 바꾸지 않는다.
# can_key_open_lock: M * M 열쇠와 N * N 자물쇠가 주어질 때, 열쇠를 시계 방향으로 90도씩 0번 이상 돌리고 상하좌우로 옮겨 자물쇠를 열 수 있으면 True를 반환한다. 값 1은 돌기, 0은 홈이다. 열 수 있는 조건은 다음과 같다.
#   - 자물쇠의 모든 칸에서, 열쇠와 겹치는 칸은 두 값의 합이 정확히 1이어야 한다. 즉 열쇠의 돌기가 자물쇠의 홈을 채우고, 돌기끼리 겹치거나 홈끼리 겹쳐서는 안 된다.
#   - 열쇠와 겹치지 않는 자물쇠의 칸은 이미 1(돌기)이어야 한다.
#   - 열쇠는 자물쇠의 경계를 벗어나도 되며, 벗어난 부분은 무시한다.

# 제약
# 1번: 1 <= R, C <= 20, 원소는 정수
# 2번: 1 <= M <= N <= 20, 자물쇠에는 홈(0)에 한 개 이상 있다.

# 1. 행렬을 시계 방향으로 90도 회전
def rotate_clockwise(matrix: list[list[int]]) -> list[list[int]]:
    # 원본 행렬의 행의 수를 구함
    row_count: int = len(matrix)

    # 원본 행렬의 열의 수를 구함
    col_count: int = len(matrix[0])

    # 결과 행렬을 0으로 채워 만듦: (원본의 열의 수)행 (원본의 행의 수)열
    rotated_matrix: list[list[int]] = [[0] * row_count for _ in range(col_count)]

    # 반복: 원본의 행 r마다
    for row_index in range(row_count):
        # 반복: 원본의 열 c마다
        for col_index in range(col_count):
            # 결과[c][원본 행의 수 - 1 - r]에 원본[r][c]를 대입(90도 회전)
            rotated_matrix[col_index][row_count-1-row_index] = matrix[row_index][col_index] 

    # 결과 행렬을 반환
    return rotated_matrix

# 2. 자물쇠와 열쇠
def can_key_open_lock(key: list[list[int]], lock: list[list[int]]) -> bool:
    # 열쇠의 크기 M과 자물쇠의 크기 N을 구함
    key_size: int = len(key)
    lock_size: int = len(lock)

    # 현재 열쇠를 원본 열쇠로 초기화 (회전할 때마다 갱신)
    current_key: list[list[int]] = key

    # 반복: 회전을 4번 시도 (0번, 1번, 2번, 3번 회전한 상태)
    for _ in range(4):
        # 반복: 행 오프셋을 -(M - 1)부터 N - 1까지 (N - 1 포함)
        for row_offset in range(-(key_size-1), lock_size):
            # 반복: 열 오프셋을 -(M - 1)부터 N - 1까지 (N - 1 포함)
            for col_offset in range(-(key_size-1), lock_size):
                # 이 위치에서 자물쇠가 열리는지 나타내는 변수를 True로 초기화
                is_open: bool = True
                # 반복: 자물쇠의 행 r마다
                for row_index in range(lock_size):
                    # 반복: 자물쇠의 열 c마다
                    for col_index in range(lock_size):
                        # 열쇠에서 대응하는 행 = r - 행 오프셋
                        key_row: int = row_index - row_offset
                        # 열쇠에서 대응하는 열 = c - 열 오프셋
                        key_col: int = col_index - col_offset
                        # 대응하는 위치가 열쇠 범위 안이면 그 열쇠 값, 범위 밖이면 0을 열쇠 값으로 정함
                        if 0 <= key_row < key_size and 0 <= key_col < key_size:
                            key_value: int = current_key[key_row][key_col]
                        else:
                            key_value = 0
                        # 열쇠 값 + 자물쇠[r][c]가 1이 아니면 열리는지 나타내는 변수를 False로 바꾸고 이 위치의 검사를 중단
                        if key_value + lock[row_index][col_index] != 1:
                            is_open = False
                            break
                    # (안쪽 반복만 끝났으므로 바깥쪽 반복도 중단)
                    if not is_open:
                        break
                #   열리는지 나타내는 변수가 True이면 True를 반환
                if is_open:
                    return True
        # 현재 열쇠를 시계 방향으로 90도 회전한 행렬로 갱신 (앞에서 작성한 rotate_clockwise 호출)
        current_key = rotate_clockwise(current_key)

    # 모든 회전과 위치에서 열리지 않았으면 반환할 값
    return False


rotate_clockwise_cases = [
    ([[1, 2, 3], [4, 5, 6]], [[4, 1], [5, 2], [6, 3]]),
    ([[1]], [[1]]),
    ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
    ([[1, 2, 3]], [[1], [2], [3]]),
    ([[1], [2], [3]], [[3, 2, 1]]),
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
]

can_key_open_lock_cases = [
    ([[0, 0, 0], [1, 0, 0], [0, 1, 1]], [[1, 1, 1], [1, 1, 0], [1, 0, 1]], True),
    ([[1]], [[0]], True),
    ([[0]], [[0]], False),
    ([[1]], [[1, 0], [1, 1]], True),
    ([[1, 1], [1, 1]], [[0, 0], [0, 0]], True),
    ([[1, 0], [0, 0]], [[0, 0], [1, 1]], False),
    ([[1, 1], [0, 0]], [[0, 0], [1, 1]], True),
    ([[1, 0], [1, 0]], [[0, 0], [1, 1]], True),
    ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]], False),
    ([[1, 0, 0], [0, 0, 0], [0, 0, 0]], [[1, 1, 1], [1, 1, 1], [1, 1, 0]], True),
    ([[1, 1], [1, 0]], [[1, 1, 1], [1, 0, 0], [1, 0, 1]], True),
    ([[0, 1], [1, 0]], [[0, 1, 1], [1, 0, 1], [1, 1, 0]], False),
]

print("[rotate_clockwise]")
for matrix, expected in rotate_clockwise_cases:
    actual = rotate_clockwise(matrix)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | matrix={matrix} | expected={expected} | actual={actual}")

print("[can_key_open_lock]")
for key, lock, expected in can_key_open_lock_cases:
    actual = can_key_open_lock(key, lock)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | key={key} | lock={lock} | expected={expected} | actual={actual}")
