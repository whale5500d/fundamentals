# 격자 이동(grid movement)
# 2차원 격자 위의 한 점에서 규칙에 따라 이동한 결과를 구하는 유형
# 이동 규칙을 if 문으로 방향마다 나누지 않고 방향 배열(direction array)로 정리한다.
# 방향 하나를 (행 변화량, 열 변화량) 쌍으로 표현하고, 현재 좌표에 더해 새 좌표를 구한다.

# 이동 처리는 항상 같은 세 단계
# 1. 현재 좌표에 변화량을 더해 새 좌표를 별도 변수에 계산한다.
# 2. 새 좌표가 격자 범위 안인지 검사한다.
# 3. 범위 안일 때만 현재 좌표를 새 좌표로 바꾼다.

# 문제 문장의 적용 신호
# N*N 격자, 체스판: 좌표의 유효 범위가 정해져 있음
# (1, 1)에서 시작: 좌표가 1부터 시작함
# 범위를 벗어나면 무시: 이동 후 범위 검사가 필요
# L자로 이동, 8방향: 방향 배열의 원소 수가 4가 아님
# 이동할 수 있는 칸의 수: 방향마다 범위 검사를 해서 개수를 셈

# 문제
# 1. final_position: grid_size * grid_size 격자에서 (1, 1)에서 시작해 moves를 차례로 따라 이동한 최종 위치 (행, 열)을 반환한다. 이동 후 격자를 벗어나면 그 명령은 무시한다.
# 2. count_knight_moves: 8 * 8 체스판에서 나이트가 position에서 한 번에 이동할 수 있는 칸의 수를 반환한다. 나이트는 수평 2칸 + 수직 1칸 또는 수직 2칸 + 수평 1칸으로 이동하며, 체스판 밖으로는 이동할 수 없다.

# 제약
# 1번: 1 ≤ grid_size ≤ 100, 0 ≤ len(moves) ≤ 100, 원소는 "L", "R", "U", "D"다.
# 2번: position은 "a1"부터 "h8"까지다.

# 1. 격자 위 이동
def final_position(grid_size: int, moves: list[str]) -> tuple[int, int]:
    # 현재 행과 현재 열을 (1, 1)로 초기화
    current_row = 1
    current_col = 1

    # 방향 딕셔너리: 명령 문자 -> (행 변화량, 열 변화량)
    direction_by_command: dict[str, tuple[int, int]] = {
        "L": (0, -1),
        "R": (0, 1),
        "U": (-1, 0),
        "D": (1, 0)
    }
    
    # 반복: moves의 명령마다
    for command in moves:
        # 명령에 해당하는 (행 변화량, 열 변화량)을 딕셔너리에서 가져옴
        row_delta, col_delta = direction_by_command[command]
        # 새 행 = 현재 행 + 행 변화량 (현재 행은 아직 바꾸지 않음)
        new_row = current_row + row_delta
        # 새 열 = 현재 열 + 열 변화량 (현재 열은 아직 바꾸지 않음)
        new_col = current_col + col_delta
        # 새 행 또는 새 열이 1 미만이거나 grid_size 초과이면 이 명령은 무시하고 다음 명령으로 이동
        if new_row < 1 or new_row > grid_size or new_col < 1 or new_col > grid_size:
            continue
        # 범위 안이면 현재 행과 현재 열을 새 행과 새 열로 갱신
        current_row = new_row
        current_col = new_col

    # 최종 위치 (현재 행, 현재 열)을 튜플로 반환
    return (current_row, current_col)

# 2. 나이트가 이동할 수 있는 칸의 수
def count_knight_moves(position: str) -> int:
    # 열 문자(position[0])를 숫자로 변환 ("a"가 1이 되도록)
    current_col = ord(position[0]) - ord("a") + 1

    # 행 문자(position[1])를 정수로 변환
    current_row = int(position[1])

    # 나이트 8방향 리스트: (행 변화량, 열 변화량) 쌍 8개
    #   (-2, -1), (-2, 1), (2, -1), (2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2)
    knight_directions: list[tuple[int, int]] = [
        (-2, -1), (-2, 1), (2, -1), (2, 1),
        (-1, -2), (-1, 2), (1, -2), (1, 2)
    ]

    # 이동 가능한 칸의 수를 0으로 초기화
    movable_count = 0

    # 반복: 방향마다
    for row_delta, col_delta in knight_directions:
        # 새 행 = 현재 행 + 행 변화량
        new_row = current_row + row_delta
        # 새 열 = 현재 열 + 열 변화량
        new_col = current_col + col_delta
        # 새 행과 새 열이 모두 1 이상 8 이하이면 이동 가능한 칸의 수를 1 증가
        if 1 <= new_row <= 8 and 1 <= new_col <= 8:
            movable_count += 1

    # 이동 가능한 칸의 수를 반환
    return movable_count


final_position_cases = [
    (5, ["R", "R", "R", "U", "D", "D"], (3, 4)),
    (5, ["L", "L", "L"], (1, 1)),
    (1, ["R", "D", "L", "U"], (1, 1)),
    (3, ["D", "D", "D", "R", "R", "R"], (3, 3)),
    (5, [], (1, 1)),
    (5, ["U", "L"], (1, 1)),
    (4, ["R", "D", "R", "D", "L", "U"], (2, 2)),
]

count_knight_moves_cases = [
    ("a1", 2),
    ("c2", 6),
    ("d4", 8),
    ("h8", 2),
    ("a8", 2),
    ("b1", 3),
    ("e5", 8),
    ("g7", 4),
]

print("[final_position]")
for grid_size, moves, expected in final_position_cases:
    actual = final_position(grid_size, moves)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | grid_size={grid_size} | moves={moves} | expected={expected} | actual={actual}")

print("[count_knight_moves]")
for position, expected in count_knight_moves_cases:
    actual = count_knight_moves(position)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | position={position!r} | expected={expected} | actual={actual}")