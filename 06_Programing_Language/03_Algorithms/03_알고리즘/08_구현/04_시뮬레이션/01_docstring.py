# 시뮬레이션
# 문제에 적힌 규칙을 시간 순서대로 한 단계씩 적용해 상태가 어떻게 바뀌는지 따라가는 유형
# 앞에서 푼 final_position은 상태가 좌표 하나뿐인 가장 단순한 시뮬레이션이다.
# 복합 규칙 시뮬레이션은 상태가 여러 개이고, 규칙이 서로 영향을 준다.

# 구성 요소 세 가지
# 1. 상태 정의: 매 단계에서 추적해야 하는 값을 모두 정한다(위치, 방향, 몸통, 사과 등).
# 2. 단위 시간 반복: 한 번의 반복이 한 단계(예: 1초)에 대응한다. 반복 안에서 규칙을 적용하는 순서가 결과를 바꾸는 순서를 문제 문장 그대로 따른다.
# 3. 종료 조건: 어떤 조건에서 반복을 멈추고 무엇을 반환하는지 정한다.

# 문제 문장의 적용 신호
# "X초가 끝난 뒤": 시간 X번째 이동을 마친 다음 처리할 이벤트
# "머리", "꼬리", "몸": 압쪽 추가와 뒤쪽 제거가 모두 필요하므로 deque(양방향 큐) 후보
# "자기 몸에 부딪히면 종료": 몸이 차지한 칸을 빠르게 조회해야 하므로 set 후보
# "게임이 몇 초에 끝나는가": 종료 조건을 만족할 때까지 단위 시간 반복

# 문제
# snake_game_duration: 뱀 게임이 끝나는 시각(초)를 반환한다.
# 규칙
# - 보드는 board_size * board_size이고 좌표는 (행, 열)이며 1부터 시작한다.
# - 뱀은 (1, 1)에서 길이 1로 시작하고, 처음에는 오른쪽(일이 증가하는 방향)을 향한다.
# - 사과는 apple_positions의 칸에 있다.
# - 매초 다음 순서로 진행한다.
#   1. 머리가 바라보는 방향으로 한 칸 이동한다.
#   2. 새 머리 위치가 보드 밖이거나, 뱀의 몸이 차지한 칸(꼬리 칸 포함)이면 게임이 끝나며, 그 초를 포함한 시간을 반환한다.
#   3. 새 머리 위치에 사과가 있으면 사과가 사라지고 꼬리는 그대로 두어 길이가 1 늘어난다.
#   4. 사과가 없으면 꼬리 칸이 비워져 길이는 그대로다.
#   5. 방금 마친 초가 direction_changes에 있으면, 그 방향 전환을 적용한다. "R"은 오른쪽으로 90도, "L"은 왼쪽으로 90도 회전한다. 이 전환은 다음 초의 이동부터 반영된다.

# 제약
# 1 <= board_size <= 100
# 사과 개수는 0 이상 100 이하이고, (1, 1)에는 사과가 없으며 위치가 서로 다르다.
# direction_changes의 개수는 0 이상 100 이하이고, 각 원소는 (초, "L" 또는 "R")이며 초는 1 이상 10_000 이하의 서로 다른 값으로 오름차순이다.

from collections import deque

def snake_game_duration(board_size: int, apple_positions: list[tuple[int, int]], direction_changes: list[tuple[int, str]]) -> int:
    # 사과 위치 리스트를 set으로 변환 (칸 포함 여부 조회가 평균 O(1), 먹은 사과는 제거해야 하므로)
    apple_set: set[tuple[int, int]] = set(apple_positions)

    # 방향 리스트: (행 변화량, 열 변화량) 쌍을 오른쪽, 아래, 왼쪽, 위 순서로 나열
    #   오른쪽 회전은 인덱스 + 1, 왼쪽 회전은 인덱스 - 1 (4로 나눈 나머지)이 되도록 이 순서를 유지
    directions: list[tuple[int, int]] = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    # 현재 방향 인덱스를 0으로 초기화 (처음에는 오른쪽)
    direction_index = 0

    # 몸을 담을 deque: (1, 1)로 시작, 꼬리는 왼쪽 끝, 머리는 오른쪽 끝
    body: deque[tuple[int, int]] = deque([(1, 1)])

    # 몸이 차지한 칸을 담을 set: {(1, 1)}로 시작 (충돌 검사용)
    occupied_set: set[tuple[int, int]] = {(1, 1)}

    # 방향 전환 딕셔너리: 초 -> "L" 또는 "R"
    turn_by_second: dict[int, str] = dict(direction_changes)

    # 경과 시간(초)을 0으로 초기화
    elapsed_seconds = 0

    # 반복: 게임이 끝날 때까지
    while True:
        # 경과 시간을 1 증가
        elapsed_seconds += 1
        # 현재 방향 인덱스로 (행 변화량, 열 변화량)을 가져옴
        row_delta, col_delta = directions[direction_index]
        # 현재 머리 위치를 몸 deque의 오른쪽 끝에서 가져옴 (꺼내지 않고 확인)
        head_row, head_col = body[-1]

        # 새 머리 행 = 현재 머리 행 + 행 변화량
        new_head_row = head_row + row_delta
        # 새 머리 열 = 현재 머리 열 + 열 변화량
        new_head_col = head_col + col_delta

        # 새 머리가 보드 밖(행 또는 열이 1 미만이거나 board_size 초과)이거나 몸이 차지한 칸이면 경과 시간을 반환 (게임 종료)
        if new_head_row < 1 or new_head_row > board_size or new_head_col < 1 or new_head_col > board_size or (new_head_row, new_head_col) in occupied_set:
            return elapsed_seconds
        
        # 새 머리를 몸 deque의 오른쪽 끝에 추가
        body.append((new_head_row, new_head_col))
        # 새 머리를 몸이 차지한 칸 set에 추가
        occupied_set.add((new_head_row, new_head_col))

        # 새 머리 위치에 사과가 있으면 사과 set에서 제거 (꼬리는 그대로 두어 길이가 1 늘어남)
        if (new_head_row, new_head_col) in apple_set:
            apple_set.remove((new_head_row, new_head_col))
        # 사과가 없으면 몸 deque의 왼쪽 끝(꼬리)을 꺼내고, 그 칸을 몸이 차지한 칸 set에서도 제거
        else:
            tail = body.popleft()
            occupied_set.remove(tail)
        # 방금 마친 초(경과 시간)에 방향 전환이 있으면 현재 방향 인덱스를 바꿈
        turn = turn_by_second.get(elapsed_seconds)
        # "R"이면 인덱스를 1 증가 (4로 나눈 나머지)
        if turn == "R":
            direction_index = (direction_index + 1) % 4
        # "L"이면 인덱스를 1 감소 (4로 나눈 나머지)
        elif turn == "L":
            direction_index = (direction_index - 1) % 4

snake_game_duration_cases = [
    (6, [(3, 4), (2, 5), (5, 3)], [(3, "R"), (15, "L"), (17, "R")], 9),
    (10, [(1, 5), (1, 3), (1, 2), (1, 6), (1, 7)], [(8, "R"), (10, "R"), (11, "R"), (13, "L")], 13),
    (10, [(1, 2), (1, 3), (1, 4), (1, 5)], [(8, "R"), (10, "R"), (11, "R"), (13, "L")], 21),
    (2, [], [], 2),
    (1, [], [], 1),
    (3, [], [(1, "R")], 4),
    (5, [(1, 2), (1, 3), (1, 4)], [(3, "R"), (4, "R"), (5, "R")], 6),
    (5, [(1, 2), (2, 2), (2, 1)], [(1, "R"), (2, "R"), (3, "R")], 4),
    (3, [(1, 2)], [(1, "L")], 2),
    (4, [], [(1, "R"), (2, "R"), (3, "R")], 5),
]

print("[snake_game_duration]")
for board_size, apple_positions, direction_changes, expected in snake_game_duration_cases:
    actual = snake_game_duration(board_size, apple_positions, direction_changes)
    status = "PASS" if actual == expected else "FAIL"
    print(
        f"{status} | board_size={board_size} | apples={apple_positions}"
        f"| changes={direction_changes} | expected={expected} | actual={actual}"
    )