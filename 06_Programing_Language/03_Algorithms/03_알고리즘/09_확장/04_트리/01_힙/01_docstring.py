# 힙(heap)
# 최소 힙(min-heap)은 모든 노드가 자식보다 작거나 같은 완전 이진 트리다.
# O-based 배열에서 인덱스 i의 부모는 (i - 1) // 2, 왼쪽 자식은 2 * i + 1, 오른쪽 자식은 2 * i + 2다.
# 힙은 정렬된 배열이 아니다. 보장되는 것은 루트가 최솟값이라는 점과 부모-자식 간 대소 관계뿐이다.
# 삽입은 끝에 추가한 뒤 위로 올리는 sift up(상향 이동)이고, 삭제는 루트에 마지막 원소를 옮긴 뒤 아래로 내리는 sift down(하향 이동)이다. 둘 다 O(log N)이다.
# 배열에서 힙을 만드는 heapfiy(힙 구성)는 마지막 내부 노드(n // 2 - 1)부터 0까지 sift down을 수행하며 O(N)이다.

# 적용 신호
# 반복해서 최솟값(최댓값)만 꺼낸다: pop
# 원소가 계속 추가되면서 최솟값을 유지한다: push + pop
# 상위 K개, K번째 값만 필요하다: 크기 K 최소 힙
# 전체 정렬은 필요 없고 극값만 필요하다: 힙 (정렬 O(N log N) 회피)

# 문제
# 아래 함수 4개를 작성한다. 최소 힙, O-based 배열, 중복 값을 허용한다.
# 1. push_min_heap: 힙이 value를 삽입한다. 제자리(in-place) 수정하며 반환값은 없다.
# 2. pop_min_heap: 최솟값을 제거하고 반환한다. 제자리 수정한다.
# 3. build_min_heap: 임의 배열을 최소 힙 배열로 만들어 반환한다. 입력 리스트는 수정하지 않는다.
# 4. find_kth_largest: numbers에서 k번째로 큰 값을 반환한다.

# 제약
# 1~3번은 heapq 사용 금지, 직접 구현
# 4번은 heapq 사용 가능, 시간 복잡도 O(N log k)로 푼다. sorted 사용 금지
# 원소 수 N은 1 이상 10^5 이하, 값은 -10^9 이상 10^9 이하다.
# pop_min_heap의 입력 힙은 비어 있지 않다.
# 교환 규칙은 고정한다. 자식이 부모보다 엄격하게 작을 때만 교환하고, 두 자식 중 작은 쪽을 고르되 같으면 왼쪽을 고른다.


def push_min_heap(heap: list[int], value: int) -> None:
    # 1. heap의 맨 끝에 value를 추가한다.
    heap.append(value)
    # 2. 방금 추가한 원소의 인덱스를 현재 인덱스로 둔다.
    current_index = len(heap)-1
    # 3. 현재 인덱스가 루트(0)가 아닌 동안 반복한다.
    while current_index > 0:
        # 4. 현재 인덱스의 부모 인덱스를 계산한다.
        parent_index = (current_index - 1) // 2
        # 5. 현재 값이 부모 값보다 엄격하게 작지 않으면 반복을 종료한다.
        if heap[current_index] >= heap[parent_index]:
            break        
        # 6. 현재 원소와 부모 원소를 교환한다.
        heap[current_index], heap[parent_index] = heap[parent_index], heap[current_index]
        # 7. 현재 인덱스를 부모 인덱스로 갱신한다.
        current_index = parent_index


def pop_min_heap(heap: list[int]) -> int:
    # 1. 루트(최솟값)를 반환용 변수에 저장한다.
    root_value = heap[0]
    # 2. 마지막 원소를 제거하면서 변수에 저장한다.
    last_value = heap.pop()
    # 3. heap이 비어 있지 않다면 마지막 원소를 루트 위치에 넣는다.
    if heap:
        heap[0] = last_value
    # 4. 현재 인덱스를 0으로 둔다.
    current_index = 0
    
    # 5. 반복문을 시작한다.
    while True:
        # 6. 왼쪽 자식 인덱스와 오른쪽 자식 인덱스를 계산한다.
        left_index = 2 * current_index + 1
        right_index = 2 * current_index + 2
        # 7. 가장 작은 값의 인덱스를 현재 인덱스로 초기화한다.
        smallest_index = current_index
        # 8. 왼쪽 자식이 범위 안이고 엄격하게 작으면 가장 작은 값의 인덱스를 왼쪽 자식으로 갱신한다.
        if left_index < len(heap) and heap[left_index] < heap[smallest_index]:
            smallest_index = left_index
        # 9. 오른쪽 자식이 범위 안이고 현재까지의 가장 작은 값보다 엄격하게 작으면 오른쪽 자식으로 갱신한다.
        if right_index < len(heap) and heap[right_index] < heap[smallest_index]:
            smallest_index = right_index
        # 10. 가장 작은 값의 인덱스가 현재 인덱스와 같으면 반복을 종료한다.
        if smallest_index == current_index:
            break
        # 11. 현재 원소와 가장 작은 값의 원소를 교환한다.
        heap[current_index], heap[smallest_index] = heap[smallest_index], heap[current_index]
        # 12. 현재 인덱스를 가장 작은 값의 인덱스로 갱신한다.
        current_index = smallest_index
    # 13. 저장해 둔 최솟값을 반환한다.
    return root_value

def build_min_heap(values: list[int]) -> list[int]:
    # 1. 입력 리스트를 수정하지 않도록 복사본을 만든다.
    heap = list(values)
    # 2. 원소 개수를 구한다.
    element_count = len(heap)
    # 3. 마지막 내부 노드(n // 2 - 1)부터 0까지 거꾸로 순회한다.
    for start_index in range(element_count // 2 - 1, -1, -1):
        # 4. 현재 인덱스를 순회 중인 인덱스로 둔다.
        current_index = start_index
        # 5. 반복문을 시작한다 (sift down, 하향 이동).
        while True:
            # 6. 왼쪽 자식 인덱스와 오른쪽 자식 인덱스를 계산한다.
            left_index = 2 * current_index + 1
            right_index = 2 * current_index + 2
            # 7. 가장 작은 값의 인덱스를 현재 인덱스로 초기화한다.
            smallest_index = current_index
            # 8. 왼쪽 자식이 범위 안이고 엄격하게 작으면 가장 작은 값의 인덱스를 왼쪽 자식으로 갱신한다.
            if left_index < element_count and heap[left_index] < heap[smallest_index]:
                smallest_index = left_index
            # 9. 오른쪽 자식이 범위 안이고 현재까지의 가장 작은 값보다 엄격하게 작으면 오른쪽 자식으로 갱신한다.
            if right_index < element_count and heap[right_index] < heap[smallest_index]:
                smallest_index = right_index
            # 10. 가장 작은 값의 인덱스가 현재 인덱스와 같으면 반복을 종료한다.
            if smallest_index == current_index:
                break
            # 11. 현재 원소와 가장 작은 값의 원소를 교환한다.
            heap[current_index], heap[smallest_index] = heap[smallest_index], heap[current_index]
            # 12. 현재 인덱스를 가장 작은 값의 인덱스로 갱신한다.
            current_index = smallest_index
    # 13. 완성된 힙 배열을 반환한다.
    return heap


import heapq
def find_kth_largest(numbers: list[int], k: int) -> int:
    # 1. 크기 k 이하로 유지할 최소 힙(빈 리스트)을 만든다.
    min_heap: list[int] = []
    # 2. numbers를 순서대로 순회한다.
    for number in numbers:
        # 3. 힙 크기가 k 미만이면 현재 값을 힙에 넣는다 (heapq.heappush).
        if len(min_heap) < k:
            heapq.heappush(min_heap, number)
        # 4. 그렇지 않고 현재 값이 힙의 루트보다 크면 루트를 현재 값으로 교체한다 (heapq.heapreplace).
        elif number > min_heap[0]:
            heapq.heapreplace(min_heap, number)
    # 5. 힙의 루트(k번째로 큰 값)를 반환한다.
    return min_heap[0]


def is_min_heap(heap: list[int]) -> bool:
    # 모든 노드가 부모보다 크거나 같은지 검사하는 보조 함수다.
    return all(heap[(index - 1) // 2] <= heap[index] for index in range(1, len(heap)))


def run_push_tests() -> None:
    test_cases: list[tuple[list[int], int, list[int]]] = [
        ([], 5, [5]),
        ([5], 7, [5, 7]),
        ([1, 3, 2], 4, [1, 3, 2, 4]),
        ([1, 3, 2], 0, [0, 1, 2, 3]),
        ([2, 4, 3], 2, [2, 2, 3, 4]),
        ([1, 3, 2, 7, 4], 0, [0, 3, 1, 7, 4, 2]),
        ([1, 2, 3, 4, 5, 6, 7], 0, [0, 1, 3, 2, 5, 6, 7, 4]),
    ]
    print("push_min_heap")
    for heap, value, expected in test_cases:
        target = list(heap)
        push_min_heap(target, value)
        status = "PASS" if target == expected else "FAIL"
        print(f"{status} | heap={heap}, value={value} | expected={expected} | actual={target}")
    print("-------------------------------------")


def run_pop_tests() -> None:
    test_cases: list[tuple[list[int], int, list[int]]] = [
        ([1], 1, []),
        ([1, 2], 1, [2]),
        ([1, 3, 2], 1, [2, 3]),
        ([2, 2, 2], 2, [2, 2]),
        ([1, 3, 2, 7, 4], 1, [2, 3, 4, 7]),
        ([1, 3, 2, 7, 4, 5, 6], 1, [2, 3, 5, 7, 4, 6]),
        ([1, 2, 3, 4, 5, 6, 7], 1, [2, 4, 3, 7, 5, 6]),
    ]
    print("pop_min_heap")
    for heap, expected_value, expected_heap in test_cases:
        target = list(heap)
        actual_value = pop_min_heap(target)
        is_pass = actual_value == expected_value and target == expected_heap
        status = "PASS" if is_pass else "FAIL"
        print(
            f"{status} | heap={heap} | expected=({expected_value}, {expected_heap}) "
            f"| actual=({actual_value}, {target})"
        )
    print("-------------------------------------")


def run_build_tests() -> None:
    test_cases: list[tuple[list[int], list[int]]] = [
        ([], []),
        ([1], [1]),
        ([3, 2, 1], [1, 2, 3]),
        ([5, 3, 8, 1, 2], [1, 2, 8, 3, 5]),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 5, 4]),
        ([2, 2, 2, 2], [2, 2, 2, 2]),
        ([4, 1, 3, 2, 16, 9, 10, 14, 8, 7], [1, 2, 3, 4, 7, 9, 10, 14, 8, 16]),
    ]
    print("build_min_heap")
    for values, expected in test_cases:
        original = list(values)
        actual = build_min_heap(values)
        is_pass = actual == expected and values == original
        status = "PASS" if is_pass else "FAIL"
        print(f"{status} | values={original} | expected={expected} | actual={actual}")
    print("-------------------------------------")


def run_kth_largest_tests() -> None:
    test_cases: list[tuple[list[int], int, int]] = [
        ([1], 1, 1),
        ([3, 2, 1, 5, 6, 4], 2, 5),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
        ([5, 5, 5], 2, 5),
        ([-1, -2, -3], 1, -1),
        ([7, 6, 5, 4, 3, 2, 1], 7, 1),
        ([1, 2, 3, 4, 5], 5, 1),
    ]
    print("find_kth_largest")
    for numbers, k, expected in test_cases:
        actual = find_kth_largest(numbers, k)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | numbers={numbers}, k={k} | expected={expected} | actual={actual}")
    print("-------------------------------------")

import random
def run_limit_tests() -> None:
    # 한계 테스트: N = 100000에서 정합성만 확인하고 PASS/FAIL만 출력한다.
    random.seed(0)
    element_count = 100000
    numbers = [random.randint(-10**9, 10**9) for _ in range(element_count)]
    expected_sorted = sorted(numbers)

    print("limit test (N=100000)")

    pushed_heap: list[int] = []
    for number in numbers:
        push_min_heap(pushed_heap, number)
    status = "PASS" if len(pushed_heap) == element_count and is_min_heap(pushed_heap) else "FAIL"
    print(f"{status} | push_min_heap x N")

    popped_values = [pop_min_heap(pushed_heap) for _ in range(len(pushed_heap))]
    status = "PASS" if popped_values == expected_sorted else "FAIL"
    print(f"{status} | pop_min_heap x N (오름차순 확인)")

    built_heap = build_min_heap(numbers)
    is_pass = built_heap is not None and is_min_heap(built_heap) and sorted(built_heap) == expected_sorted
    status = "PASS" if is_pass else "FAIL"
    print(f"{status} | build_min_heap")

    kth_value = find_kth_largest(numbers, 1000)
    status = "PASS" if kth_value == sorted(numbers, reverse=True)[999] else "FAIL"
    print(f"{status} | find_kth_largest (k=1000)")
    print("-------------------------------------")


if __name__ == "__main__":
    run_push_tests()
    run_pop_tests()
    run_build_tests()
    run_kth_largest_tests()
    run_limit_tests()