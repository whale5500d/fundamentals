# 완전 탐색(exhaustive search)
# 가능한 모든 경우를 하나씩 확인해 조건을 만족하는 경우를 세거나 찾는 유형
# 경우의 수가 연산 한도 안에 들어올 때만 사용할 수 있다.
# 적용 가능 여부는 다음 식으로 판단한다.
#   경우의 수 * 경우 하나를 검사하는 비용 <= 연산 한도(약 2,000만 원)

# 문제 문장의 적용 신호
# "00시 00분 00초부터 N시 59분 59초까지": 시, 분, 초의 범위가 고정되어 전체 경우를 열거할 수 있다.
# "모든 경우", "하나라도 포함": 조건을 만족하는 경우를 하나씩 검사해야 함
# N의 상한이 매우 작음(예: 23): 경우의 수가 작아 완전 탐색이 가능함

# 문제
# 00시 00분 00초부터 N시 59분 59초까지의 모든 시각 중, 시, 분, 초 어느 자리에든 숫자 3이 하나라도 포함된 시각의 개수를 반환한다.

# 시각에서 3이 포함된 경우의 수
def count_times_with_three(hour_limit: int) -> int:
    # 3이 포함된 시각의 수를 0으로 초기화
    count_with_three = 0

    # 반복: 시(hour)를 0부터 hour_limit까지 (hour_limit 포함)
    for hour in range(hour_limit+1):
        # 반복: 분(minute)을 0부터 59까지
        for minute in range(60):
            # 반복: 초(second)를 0부터 59까지
            for second in range(60):
                # 시, 분, 초를 두 자리 문자열로 만들어 하나로 이어 붙임 (예: 03시 05분 13초 -> "030513")
                time_text = f"{hour:02d}{minute:02d}{second:02d}"
                # 이어 붙인 문자열에 "3"이 포함되어 있으면 3이 포함된 시각의 수를 1 증가
                if "3" in time_text:
                    count_with_three += 1

    # 3이 포함된 시각의 수를 반환
    return count_with_three


count_times_with_three_cases = [
    (0, 1575),
    (1, 3150),
    (2, 4725),
    (3, 8325),
    (5, 11475),
    (23, 43875),
]

print("[count_times_with_three]")
for hour_limit, expected in count_times_with_three_cases:
    actual = count_times_with_three(hour_limit)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | hour_limit={hour_limit} | expected={expected} | actual={actual}")