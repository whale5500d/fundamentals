# 변형과 비교
# 일반 이진 트리를 사용하므로, 값이 중복될 수 있음.

# 문제: 다음 4가지 함수를 작성한다.
# `is_same_tree`: 두 트리의 구조와 모든 노드 값이 같으면 True
# `is_symmetric`: 루트를 기준으로 왼쪽 서브트리와 오른쪽 서브트리가 거울처럼 대칭이면 True
# `invert_tree`: 모든 노드의 왼쪽 자식과 오른쪽 자식을 서로 바꾼 트리의 루트를 반환(좌우 반전). 값은 복사하지 않고 자식 연결만 바꾼다.
# `is_subtree`: root의 어떤 노드를 루트로 하는 서브트리(그 노드와 모든 후손 전체)가 sub_root와 구조와 값이 모두 같으면 True. sub_root가 빈 트리면 True, root가 빈 트리고 sub_root가 비어 있지 않으면 False

# 제약
# 각 트리의 len(values) <= 10,000
# -1_000 <= 노드 값 <= 1_000 (중복될 수 있음)
# 입력은 list_to_tree(values)로 만든다.
# invert_tree의 결과는 tree_to_list(invert_tree(...))로 비교한다.

class TreeNode:
    def __init__(self, value: int=0, left_node: "TreeNode | None" = None, right_node: "TreeNode | None" = None):
        self.value = value
        self.left_node = left_node
        self.right_node = right_node

# list에서 tree로
from collections import deque
def list_to_tree(values: list[int | None]) -> TreeNode | None:
    # 조건문: values가 비어 있거나 첫 값이 None이면 빈 트리이므로 None 반환
    if not values or values[0] is None:
        return None

    # 루트 노드 생성 (values[0]은 루트이므로 이미 읽은 것으로 처리)
    root = TreeNode(values[0])

    # 아직 자식을 연결하지 않은 노드를 담을 큐 초기화 (루트를 넣고 시작)
    queue = deque([root])

    # values에서 다음에 읽을 위치를 가리키는 인덱스 초기화
    index = 1

    # 반복문: 큐에 노드가 남아 있고 읽을 값이 남아 있는 동안 반복
    while queue and index < len(values):
        # 큐 맨 앞에서 노드를 꺼냄
        node = queue.popleft()

        # 조건문: 읽을 값이 남아 있으면 (인덱스 범위 확인)
        if index < len(values):
            # 왼쪽 자식 값을 읽음
            left_node = values[index]
            # 조건문: 값이 None이 아니면
            if left_node is not None:
                # 노드를 만들어 왼쪽 자식으로 연결하고 큐에 추가
                node.left_node = TreeNode(left_node)
                queue.append(node.left_node)
            # 인덱스를 1 증가
            index += 1

        # 조건문: 읽을 값이 남아 있으면 (인덱스 범위를 다시 확인)
        if index < len(values):
            # 오른쪽 자식 값을 읽음
            right_node = values[index]
            # 조건문: 값이 None이 아니면
            if right_node is not None:
                # 노드를 만들어 오른쪽 자식으로 연결하고 큐에 추가
                node.right_node = TreeNode(right_node)
                queue.append(node.right_node)
            # 인덱스를 1 증가
            index += 1

    # 루트 반환
    return root

# tree에서 list로
def tree_to_list(root: TreeNode | None) -> list[int | None]:
    # 조건문: 루트가 None이면 빈 리스트 반환
    if root is None:
        return []

    # 결과 리스트 초기화
    result = []

    # 큐 초기화 (루트를 넣고 시작)
    queue: deque[TreeNode | None] = deque([root])

    # 반복문: 큐에 원소가 남아 있는 동안 반복
    while queue:
        # 큐 맨 앞에서 원소를 꺼냄
        node = queue.popleft()

        # 조건문: 꺼낸 원소가 None이면
        if node is None:
            # 결과 리스트에 None을 추가 (자식이 없는 자리 표시, None의 자식은 큐에 넣지 않음)
            result.append(None)
        # 그렇지 않으면
        else:
            # 결과 리스트에 노드의 값을 추가
            result.append(node.value)
            # 왼쪽 자식과 오른쪽 자식을 큐에 추가 (자식이 None이어도 자리 표시를 위해 추가)
            queue.append(node.left_node)
            queue.append(node.right_node)

    # 반복문: 결과 리스트의 끝이 None인 동안 마지막 원소를 제거 (표준 형태)
    while result and result[-1] is None:
        result.pop()

    # 결과 반환
    return result

import sys
sys.setrecursionlimit(20_000)
# 1. 같은 트리 비교
def is_same_tree(first_root: TreeNode | None, second_root: TreeNode | None) -> bool:
    # --- 방법 1: 재귀 ---
    # # 기저 조건 1: 두 노드가 모두 None이면 반환할 값
    # if first_root is None and second_root is None:
    #     return True

    # # 기저 조건 2: 한쪽만 None이면 반환할 값(False)
    # if first_root is None or second_root is None:
    #     return False

    # # 기저 조건 3: 두 노드의 값이 다르면 반환할 값(False)
    # if first_root.value != second_root.value:
    #     return False

    # # 재귀: 왼쪽끼리, 오른쪽끼리 같은지 비교한 결과를 조합해 반환 (둘 다 같아야 같은 트리)
    # left_result = is_same_tree(first_root.left_node, second_root.left_node)
    # right_result = is_same_tree(first_root.right_node, second_root.right_node)
    # return left_result and right_result

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: 두 노드를 한 쌍으로 묶어 스택에 넣고, 쌍 단위로 꺼내서 비교

    # 초기화: (첫 번째 트리의 노드, 두 번째 트리의 노드) 쌍을 담은 스택, 루트 쌍으로 시작
    stack: list[tuple[TreeNode | None, TreeNode | None]] = [(first_root, second_root)]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 쌍을 꺼냄
        first_node, second_node = stack.pop()

        # 두 노드가 모두 None이면 이 쌍은 통과 (다음 쌍으로 이동)
        if first_node is None and second_node is None:
            continue
        # 한쪽만 None이면 즉시 반환
        if first_node is None or second_node is None:
            return False
        
        # 두 노드의 값이 다르면 즉시 반환
        if first_node.value != second_node.value:
            return False
        
        # (왼쪽 자식끼리) 쌍과 (오른쪽 자식끼리) 쌍을 스택에 추가 (자식이 None이어도 쌍으로 추가)
        stack.append((first_node.left_node, second_node.left_node))
        stack.append((first_node.right_node, second_node.right_node))

    # 모든 쌍을 통과하면 반환할 값
    return True

# 2. 대칭 트리 검사
def is_symmetric(root: TreeNode | None) -> bool:
    # --- 방법 1: 재귀 ---
    # 아이디어: 두 노드가 서로 거울 위치에 있는지 비교하는 보조 함수를 사용
    #           짝을 짓는 방향이 is_same_tree와 다름 (왼쪽 자식은 오른쪽 자식과, 오른쪽 자식은 왼쪽 자식과)

    # # 보조 함수: 두 노드를 매개변수로 받음
    # def is_mirror(left_node: TreeNode | None, right_node: TreeNode | None) -> bool:
    #     # 기저 조건 1: 두 노드가 모두 None이면 반환할 값(True)
    #     if left_node is None and right_node is None:
    #         return True
    #     # 기저 조건 2: 한쪽만 None이면 반환할 값
    #     if left_node is None or right_node is None:
    #         return False
    #     # 기저 조건 3: 두 노드의 값이 다르면 반환할 값
    #     if left_node.value != right_node.value:
    #         return False
    #     # 재귀: (첫 번째 노드의 왼쪽, 두 번째 노드의 오른쪽)과 (첫 번째 노드의 오른쪽, 두 번째 노드의 왼쪽)을 비교
    #     result_first_left_and_second_right = is_mirror(left_node.left_node, right_node.right_node)
    #     result_first_right_and_second_left = is_mirror(left_node.right_node, right_node.left_node)
    #     return result_first_left_and_second_right and result_first_right_and_second_left

    # # 예외 처리: 루트가 None이면 반환할 값(True)
    # if root is None:
    #     return True
    # # 최종: 루트의 왼쪽 자식과 오른쪽 자식을 보조 함수에 넣어 비교
    # return is_mirror(root.left_node, root.right_node)

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 루트가 None이면 반환할 값(True)
    if root is None:
        return True

    # 초기화: (노드, 노드) 쌍을 담은 스택, (루트의 왼쪽 자식, 루트의 오른쪽 자식) 쌍으로 시작
    stack: list[tuple[TreeNode | None, TreeNode | None]] = [(root.left_node, root.right_node)]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 (왼쪽 노드, 오른쪽 노드) 쌍을 꺼냄
        left_node, right_node = stack.pop()

        # 두 노드가 모두 None이면 이 쌍은 통과
        if left_node is None and right_node is None:
            continue
        # 한쪽만 None이면 즉시 반환(False)
        if left_node is None or right_node is None:
            return False
        # 두 노드의 값이 다르면 즉시 반환(False)
        if left_node.value != right_node.value:
            return False

        # (왼쪽 노드의 왼쪽, 오른쪽 노드의 오른쪽) 쌍을 스택에 추가
        stack.append((left_node.left_node, right_node.right_node))
        # (왼쪽 노드의 오른쪽, 오른쪽 노드의 왼쪽) 쌍을 스택에 추가
        stack.append((left_node.right_node, right_node.left_node))

    # 모든 쌍을 통과하면 반환할 값
    return True

# 3. 좌우 반전
def invert_tree(root: TreeNode | None) -> TreeNode | None:
    # --- 방법 1: 재귀 ---
    # # 기저 조건: 노드가 None이면 반환할 값
    # if root is None:
    #     return None

    # # 재귀: 왼쪽 서브트리를 반전한 결과와 오른쪽 서브트리를 반전한 결과를 구함
    # left_inverted = invert_tree(root.left_node)
    # right_inverted = invert_tree(root.right_node)

    # # 현재 노드의 왼쪽 자식과 오른쪽 자식을 서로 바꿔 연결 (값은 복사하지 않음)
    # root.left_node = right_inverted
    # root.right_node = left_inverted

    # # 현재 노드(루트)를 반환
    # return root

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return None

    # 초기화: 루트를 담은 스택
    stack: list[TreeNode] = [root]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 노드를 꺼냄
        node = stack.pop()
        # 꺼낸 노드의 왼쪽 자식과 오른쪽 자식을 서로 바꿈
        node.left_node, node.right_node = node.right_node, node.left_node

        # 바꾼 뒤의 왼쪽 자식이 None이 아니면 스택에 추가
        if node.left_node is not None:
            stack.append(node.left_node)
        # 바꾼 뒤의 오른쪽 자식이 None이 아니면 스택에 추가
        if node.right_node is not None:
            stack.append(node.right_node)

    # 루트를 반환
    return root

# 4. 서브트리 여부
def is_subtree(root: TreeNode | None, sub_root: TreeNode | None) -> bool:
    # (이 함수는 앞에서 작성한 is_same_tree를 호출함. is_same_tree의 활성화된 방법(방법 1 또는 2)이 이 함수의 재귀 한도 동작에도 영향을 줌)

    # --- 방법 1: 재귀 ---
    # # 기저 조건 1: sub_root가 None이면 반환할 값(True)
    # if sub_root is None:
    #     return True

    # # 기저 조건 2: root가 None이면 반환할 값 (sub_root는 비어 있지 않은 상태)
    # if root is None:
    #     return False

    # # 현재 노드를 루트로 하는 서브트리가 sub_root와 같은 트리이면 반환할 값 (is_same_tree 호출)
    # if is_same_tree(root, sub_root):
    #     return True

    # # 재귀: 왼쪽 서브트리 또는 오른쪽 서브트리 중 하나라도 sub_root를 포함하면 참
    # left_result = is_subtree(root.left_node, sub_root)
    # right_result = is_subtree(root.right_node, sub_root)
    # return left_result or right_result

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: sub_root가 None이면, root가 None이면 각각 반환할 값
    if sub_root is None:
        return True
    if root is None:
        return False

    # 초기화: 루트를 담은 스택 (root의 모든 노드를 후보로 확인하기 위한 탐색용)
    stack: list[TreeNode] = [root]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 노드를 꺼냄
        node = stack.pop()
        # 꺼낸 노드와 sub_root가 같은 트리이면 반환할 값(is_same_tree 호출)
        if is_same_tree(node, sub_root):
            return True
        # 왼쪽 자식이 None이 아니면 스택에 추가
        if node.left_node is not None:
            stack.append(node.left_node)
        # 오른쪽 자식이 None이 아니면 스택에 추가
        if node.right_node is not None:
            stack.append(node.right_node)

    # 모든 후보를 확인한 뒤에도 못 찾았으면 반환할 값
    return False


is_same_tree_cases = [
    ([1, 2, 3], [1, 2, 3], True),
    ([1, 2], [1, None, 2], False),
    ([1, 2, 1], [1, 1, 2], False),
    ([], [], True),
    ([1], [], False),
    ([1, 2, 3, 4], [1, 2, 3, 4], True),
    ([1, 2], [1, 2, None, None], True),
    ([1, 2, 3], [1, 3, 2], False),
]

is_symmetric_cases = [
    ([1, 2, 2, 3, 4, 4, 3], True),
    ([1, 2, 2, None, 3, None, 3], False),
    ([], True),
    ([1], True),
    ([1, 2, 2], True),
    ([1, 2, 3], False),
    ([1, 2, 2, None, 3, 3], True),
]

invert_tree_cases = [
    ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
    ([2, 1, 3], [2, 3, 1]),
    ([], []),
    ([1], [1]),
    ([1, 2], [1, None, 2]),
    ([1, None, 2], [1, 2]),
    ([1, 2, 3, 4, 5], [1, 3, 2, None, None, 5, 4]),
]

is_subtree_cases = [
    ([3, 4, 5, 1, 2], [4, 1, 2], True),
    ([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2], False),
    ([1], [1], True),
    ([1, 1], [1], True),
    ([1, 2, 3], [], True),
    ([], [1], False),
    ([1, None, 1, None, 1], [1, None, 1], True),
    ([2, 1, 3], [3], True),
    ([3, 4, 5, 1, 2], [4, 1], False),
]

print("[is_same_tree]")
for first_values, second_values, expected in is_same_tree_cases:
    actual = is_same_tree(list_to_tree(first_values), list_to_tree(second_values))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | first={first_values} | second={second_values} | expected={expected} | actual={actual}")

print("[is_symmetric]")
for values, expected in is_symmetric_cases:
    actual = is_symmetric(list_to_tree(values))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | expected={expected} | actual={actual}")

print("[invert_tree]")
for values, expected in invert_tree_cases:
    actual = tree_to_list(invert_tree(list_to_tree(values)))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | expected={expected} | actual={actual}")

print("[is_subtree]")
for root_values, sub_values, expected in is_subtree_cases:
    actual = is_subtree(list_to_tree(root_values), list_to_tree(sub_values))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | root={root_values} | sub={sub_values} | expected={expected} | actual={actual}")

# 한계 테스트: 값이 모두 1인 큰 트리 (출력은 리스트 전체가 아니라 PASS/FAIL과 길이만)
# 편향 트리: skewed_values = [1, None] * 5000 (오른쪽 자식만 있는 깊이 5,000, len(values) = 10,000)
skewed_values: list[int | None] = [1, None] * 5_000

# is_symmetric: [1, 1, 1] 뒤에 [1, None, None, 1]을 1,999번 이어 붙인 값 (len = 7,999, 깊이 2,001) = True
symmetric_values: list[int | None] = [1, 1, 1]
for _ in range(1_999):
    symmetric_values.extend([1, None, None, 1])

# invert_tree: 편향 트리를 두 번 반전한 뒤 tree_to_list 결과가 skewed_values[:-1]과 같음
# is_subtree(skewed_values, [1, None] * 1100) = True
# is_subtree(skewed_values, [1, None] * 1099 + [2, None]) = False
# (is_subtree는 각 노드마다 is_same_tree를 호출하므로 실행에 1초 안팎이 걸림)

# 검사마다 list_to_tree로 트리를 새로 만든다 (invert_tree가 입력 트리를 직접 수정하기 때문)
skewed_checks = [
    (
        "is_same_tree(skewed, skewed)",
        # is_same_tree(skewed_values, skewed_values) = True
        lambda: is_same_tree(list_to_tree(skewed_values), list_to_tree(skewed_values)),
        True,
    ),
    (
        "is_same_tree(skewed, 가장 깊은 노드만 다름)",
        # is_same_tree(skewed_values, [1, None] * 4999 + [2, None]) = False (가장 깊은 노드만 다름)
        lambda: is_same_tree(list_to_tree(skewed_values), list_to_tree([1, None] * 4999 + [2, None])), 
        False,
    ),
    (
        "is_symmetric(깊이 2,001 대칭 트리)",
        lambda: is_symmetric(list_to_tree(symmetric_values)),
        True,
    ),
    (
        "invert_tree 두 번 반전 == skewed_values[:-1]",
        lambda: tree_to_list(invert_tree(invert_tree(list_to_tree(skewed_values)))) == skewed_values[:-1],
        True,
    ),
    (
        "is_subtree(skewed, [1, None] * 1100)",
        lambda: is_subtree(list_to_tree(skewed_values), list_to_tree([1, None] * 1100)),
        True,
    ),
    (
        "is_subtree(skewed, [1, None] * 1099 + [2, None])",
        lambda: is_subtree(list_to_tree(skewed_values), list_to_tree([1, None] * 1099 + [2, None])),
        False,
    ),
]

print(f"[limit test] skewed len={len(skewed_values)} | symmetric len={len(symmetric_values)}")
for name, check_function, expected in skewed_checks:
    try:
        actual = check_function()
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name} | expected={expected} | actual={actual}")
    except RecursionError:
        print(f"FAIL | {name} | RecursionError")
print("-------------------------------------")