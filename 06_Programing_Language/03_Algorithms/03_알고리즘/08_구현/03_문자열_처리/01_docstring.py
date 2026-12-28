# 문자열 처리
# 문자열을 정렬, 분리, 변환, 압축하는 유형이다.
# 파이썬의 문자열 특성을 이해해야 한다.

# 파이썬의 문자열 특성
# 불변성(immutability): 문자열은 만든 뒤 일부를 바꿀 수 없다. 변환 결과는 새 문자열이나 리스트로 만든다.
# 슬라이싱(slicing): text[start:end]로 부분 문자열을 얻는다. end가 문자열 길이를 넘어도 오류 없이 남은 부분까지만 잘라낸다.
# 문자 종류 판별: str.isalpha()는 알파벳인지, str.isdigit()는 숫자인지 판별한다.
# 정렬과 결합: sorted(text)는 문자의 리스트를 반환하고, "".join(리스트)는 리스트를 하나의 문자열로 합친다.
# 반복 구간 처리: 같은 조각이 이어지는 횟수를 세려면 이전 조각과 현재 조각을 비교하는 변수를 유지하고, 반복문이 끝난 뒤 마지막 조각을 따로 처리해야 한다.

# 문제 문장의 표현
# "알파벳은 오름차순", "숫자는 합": 문자를 종류별로 나눠 각각 다르게 처리
# "같은 길이로 잘라", "단위": 단위를 바꿔 가며 슬라이싱을 반복
# "연속으로 반복되는 부분": 이전 조각과 비교하며 횟수를 셈
# "가장 짧은 길이": 모든 단위를 시도해 최솟값을 구함

# 문제
# 1. rearrange_string: 영문 대문자는 알파벳 오름차순으로 모두 앞에 출력하고, 숫자가 하나라도 있으면 뒤에 모든 숫자의 합을 이어 붙인다. 합이 0이어도 숫자가 있었다면 "0"을 붙이고, 숫자가 없으면 아무것도 붙이지 않는다.
# 2. compress_string: 문자열을 같은 길이(단위)로 잘라 앞에서부터 이어지는 같은 조각을 횟수 + 조각(1회면 횟수 생략)으로 압축한다. 단위를 1부터 len(text) // 2까지 바꿔 봤을 때 가장 짧은 압축 결과의 길이를 반환한다. 마지막 조각이 단위보다 짧으면 그대로 붙인다. 길이가 1이면 1을 반환한다.

# 제약
# 1번: 1 <= len(text) <= 10_000, 영문 대문자와 숫자 0~9로만 이루어진다.
# 2번: 1 <= len(text) <= 1_000, 영문 소문자로만 이루어진다.

# 1. 문자열 재정렬
def rearrange_string(text: str) -> str:
    # 알파벳 문자를 담을 리스트
    alphabet_list: list[str] = []

    # 숫자의 합을 0으로 초기화
    digit_sum = 0

    # 숫자가 하나라도 있었는지 기록할 변수를 False로 초기화 (합이 0인 경우와 숫자가 없는 경우를 구분하기 위함)
    has_digit = False

    # 반복: text의 문자마다
    for character in text:
        # 문자가 알파벳이면 알파벳 리스트에 추가
        if character.isalpha():
            alphabet_list.append(character)
        # 알파벳이 아니면(숫자이면) 정수로 바꿔 숫자의 합에 더함
        else:
            digit_sum += int(character)
            # 숫자가 있었음을 기록
            has_digit = True

    # 알파벳 리스트를 오름차순으로 정렬
    alphabet_list.sort()

    # 정렬한 알파벳 리스트를 하나의 문자열로 합침
    result = "".join(alphabet_list)

    # 숫자가 있었으면 합친 문자열 뒤에 숫자의 합을 문자열로 바꿔 이어 붙임
    if has_digit:
        result += str(digit_sum)

    # 결과 문자열을 반환
    return result

# 2. 문자열 압축
def compress_string(text: str) -> int:
    # 가장 짧은 압축 길이를 원본 길이로 초기화 (길이가 1이라 단위 후보가 없는 경우 포함)
    shortest_length = len(text)

    # 반복: 단위(unit_length)를 1부터 len(text) // 2까지 (len(text) // 2 포함)
    for unit_length in range(1, len(text) // 2 + 1):
        # 이 단위의 압축 길이를 0으로 초기화
        compressed_length = 0
        # 이전 조각을 text의 앞 unit_length 글자로 초기화
        previous_piece = text[:unit_length]
        # 같은 조각이 이어진 횟수를 1로 초기화
        repeat_count = 1
        # 반복: 시작 위치를 unit_length부터 len(text) 미만까지 unit_length씩 증가
        for start_index in range(unit_length, len(text), unit_length):
            # 현재 조각을 text에서 시작 위치부터 unit_length 글자만큼 잘라 가져옴 (마지막 조각은 짧을 수 있음)
            current_piece = text[start_index:start_index + unit_length]
            
            # 현재 조각이 이전 조각과 같으면 횟수를 1 증가
            if current_piece == previous_piece:
                repeat_count += 1
            # 다르면:
            else:
                # 이전 조각의 압축 길이를 압축 길이에 더함 (횟수가 2 이상이면 횟수의 자릿수 + 이전 조각의 길이, 1이면 이전 조각의 길이)
                count_length = len(str(repeat_count)) if repeat_count > 1 else 0
                compressed_length += count_length + len(previous_piece)
                # 이전 조각을 현재 조각으로 바꾸고 횟수를 1로 되돌림
                previous_piece = current_piece
                repeat_count = 1
        # 반복이 끝난 뒤 마지막으로 남은 이전 조각의 압축 길이를 압축 길이에 더함 (위와 같은 규칙)
        count_length = len(str(repeat_count)) if repeat_count > 1 else 0
        compressed_length += count_length + len(previous_piece)
        # 압축 길이가 가장 짧은 압축 길이보다 작으면 갱신
        if compressed_length < shortest_length:
            shortest_length = compressed_length

    # 가장 짧은 압축 길이를 반환
    return shortest_length


rearrange_string_cases = [
    ("K1KA5CB7", "ABCKK13"),
    ("AJKDLSI412K4JSJ9D", "ADDIJJJKKLSS20"),
    ("ABC", "ABC"),
    ("123", "6"),
    ("A0", "A0"),
    ("Z", "Z"),
    ("9A9", "A18"),
    ("B0C", "BC0"),
]

compress_string_cases = [
    ("aabbaccc", 7),
    ("ababcdcdababcdcd", 9),
    ("abcabcdede", 8),
    ("abcabcabcabcdededededede", 14),
    ("xababcdcdababcdcd", 17),
    ("a", 1),
    ("abcd", 4),
    ("aaaa", 2),
    ("aaaaaaaaaa", 3),
    ("ab", 2),
]

print("[rearrange_string]")
for text, expected in rearrange_string_cases:
    actual = rearrange_string(text)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | text={text!r} | expected={expected!r} | actual={actual!r}")

print("[compress_string]")
for text, expected in compress_string_cases:
    actual = compress_string(text)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | text={text!r} | expected={expected} | actual={actual}")