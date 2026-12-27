# 경로와 최소 공통 조상(LCA, Lowest Common Ancestor)

# 문제
# 1. has_path_sum: 루트에서 리프까지의 경로 중 값의 합이 target_sum인 경로가 있으면 True, 빈 트리는 False
# 2. root_to_leaf_paths: 루트에서 모든 리프까지의 경로를 값의 리스트로 반환한다. 왼쪽 자식을 먼저 탐색한 순서로 반환하고, 빈 트리는 []이다.
# 3. tree_diameter: 트리의 지름(diameter)을 반환한다. 임의의 두 노드 사이 가장 긴 경로의 간선(edge) 수이며, 루트를 지나지 않을 수 있다. 빈 트리와 노드 1개는 0이다.
# 4. lowest_common_ancestor_bst: 이진 탐색 트리(BST)에서 두 값을 모두 자손으로 가지는 가장 깊은 노드의 값을 반환한다. 노드는 자기 자신의 자손으로 본다.
# 5. lowest_common_ancestor: 일반 이진 트리에서 같은 값을 구한다. BST 성질을 쓸 수 없다.

# 제약
# 0 <= 노드 수 <= 10_000, -1_000 <= 값 <= 1_000
# 4번과 5번은 트리의 모든 값이 서로 다르고, 두 값이 모두 트리에 존재하며, 두 값이 서로 다르다.
# 4번의 입력은 유효한 BST다.
# -1_000 <= has_path_sum, target_sum <= 1_000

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


# 경로: 간선(edge)으로 이어진 노드의 나열이다. 같은 노드를 두 번 지나지 않는다.
# 루트-리프 경로: 루트에서 시작해 리프에서 끝나는 경로다. 자식이 하나인 노드는 리프가 아니므로, 그 노드에서 끝나는 경로는 루트-리프 경로가 아니다. min_depth의 "자식의 하나인 노드" 규칙이 적용된다.
# 경로 합(path sum): 경로에 포함된 노드 값의 합이다.

import sys
sys.setrecursionlimit(10_000)
# 1. 경로 합 존재 여부
# 루트에서 내려가며 남은 합에서 현재 값을 빼 가는 방식을 쓴다.
# 리프에 도착했을 때 남은 값이 0이면 그 경로의 합이 target_sum과 같다.
# 값이 음수일 수도 있으므로 남은 값이 값이 음수라고 중간에 가지치기(pruning)하면 안 된다.
def has_path_sum(root: TreeNode | None, target_sum: int) -> bool:
    # --- 방법 1: 재귀 ---
    # # 기저 조건 1: 노드가 None이면 반환할 값 (빈 트리 포함)
    # if root is None:
    #     return False

    # # 기저 조건 2: 리프(자식이 둘 다 None)이면, 남은 target_sum과 현재 값이 같은지로 반환
    # #   (자식이 하나인 노드는 리프가 아님)
    # if root.left_node is None and root.right_node is None:
    #     return root.value == target_sum

    # # 재귀: 현재 값을 뺀 target_sum으로 왼쪽 또는 오른쪽 중 하나라도 경로가 있으면 참
    # remaining_sum = target_sum - root.value
    # left_path = has_path_sum(root.left_node, remaining_sum)
    # right_path = has_path_sum(root.right_node, remaining_sum)
    # return left_path or right_path

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 루트가 None이면 반환할 값
    if root is None:
        return False

    # 초기화: (노드, 노드 도착 전까지 남은 target_sum) 쌍을 담은 스택, 루트 쌍으로 시작
    stack: list[tuple[TreeNode, int]] = [(root, target_sum)]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 쌍을 꺼냄
        node, remaining_sum = stack.pop()
        
        # 남은 값에서 현재 노드의 값을 뺌
        remaining_sum -= node.value

        # 리프이고 남은 값이 0이면 즉시 반환
        if node.left_node is None and node.right_node is None and remaining_sum == 0:
            return True
        
        # 오른쪽 자식이 있으면 (자식, 남은 값) 쌍을 스택에 추가
        if node.right_node is not None:
            stack.append((node.right_node, remaining_sum))
        # 왼쪽 자식이 있으면 (자식, 남은 값) 쌍을 스택에 추가
        if node.left_node is not None:
            stack.append((node.left_node, remaining_sum))

    # 모든 경로를 확인한 뒤에도 못 찾았으면 반환할 값
    return False

# 2. 루트에서 모든 리프까지의 경로
# 재귀에서는 경로를 담는 리스트 하나를 모든 호출이 공유한다.
# 노드에 들어갈 때 append, 자식 탐색이 끝나 부모로 돌아갈 때 pop으로 되돌린다.
# 이 방식을 되돌리기(backtracking)라 한다.
# 리프에서 결과에 넣을 때는 공유 리스트의 복사본을 넣어야 한다.
# 복사하지 않으면 이후 pop으로 결과 안의 리스트도 함께 바뀐다.
def root_to_leaf_paths(root: TreeNode | None) -> list[list[int]]:
    # --- 방법 1: 재귀 ---
    # # 예외 처리: 루트가 None이면 반환할 값
    # if root is None:
    #     return []

    # # 결과를 담을 리스트
    # result: list[list[int]] = []

    # # 보조 함수: 현재 노드와 지금까지의 경로(공유 리스트)를 매개변수로 받음
    # def collect_paths(node: TreeNode, current_path: list[int]) -> None:
    #     # 현재 노드의 값을 경로에 추가
    #     current_path.append(node.value)
    #     # 리프이면 경로의 복사본을 결과에 추가 (복사하지 않으면 모든 경로가 같은 리스트를 가리킴)
    #     if node.left_node is None and node.right_node is None:
    #         result.append(current_path[:])
    #     else:
    #         # 리프가 아니면 왼쪽 자식, 오른쪽 자식 순으로 있는 쪽만 재귀 호출
    #         if node.left_node is not None:
    #             collect_paths(node.left_node, current_path)
    #         if node.right_node is not None:
    #             collect_paths(node.right_node, current_path)
    #     # 되돌리기: 현재 노드의 값을 경로에서 제거 (pop)
    #     current_path.pop()

    # # 보조 함수를 루트에서 호출하고 결과를 반환
    # collect_paths(root, [])
    # return result

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 루트가 None이면 반환할 값
    if root is None:
        return []

    # 초기화: 결과 리스트, (노드, 루트부터 그 노드까지의 경로) 쌍을 담은 스택, 루트 쌍으로 시작
    result: list[list[int]] = []
    stack: list[tuple[TreeNode, list[int]]] = [(root, [root.value])]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 쌍을 꺼냄
        node, current_path = stack.pop()

        # 리프이면 경로를 결과에 추가
        if node.left_node is None and node.right_node is None:
            result.append(current_path)
        # 오른쪽 자식이 있으면 (자식, 경로 + [자식의 값]) 쌍을 스택에 추가
        if node.right_node is not None:
            stack.append((node.right_node, current_path + [node.right_node.value]))
        # 왼쪽 자식이 있으면 (자식, 경로 + [자식의 값]) 쌍을 스택에 추가
        if node.left_node is not None:
            stack.append((node.left_node, current_path + [node.left_node.value]))
        # (스택은 나중에 넣은 것을 먼저 꺼내므로, 왼쪽을 나중에 넣어야 왼쪽 경로가 먼저 나옴)

    # 결과를 반환
    return result

# 3. 트리의 지름
# 지름: 트리 안의 임의의 두 노드 사이 경로 중 가장 긴 경로의 간선 수다.
# 가장 긴 경로는 어떤 노드를 꼭짓점(경로에서 가장 위에 있는 노드)으로 가지며, 루트를 지나지 않을 수도 있다.
# 높이를 노드 수로 셀 때(None은 0, 리프는 1), 노드 하나를 꼭짓점으로 하는 가장 긴 경로의 간선 수는 왼쪽 높이 + 오른쪽 높이다.
# 지름은 모든 노드에서 이 값의 최댓값이다.
def tree_diameter(root: TreeNode | None) -> int:
    # --- 방법 1: 재귀 ---
    # # 지름을 기록할 변수 (보조 함수 안에서 바깥 변수를 갱신하므로 nonlocal 필요)
    # longest_diameter = 0

    # # 보조 함수: 노드를 받아 그 노드를 루트로 하는 서브트리의 높이를 반환
    # def get_height(node: TreeNode | None) -> int:
    #     nonlocal longest_diameter

    #     # 기저 조건: 노드가 None이면 반환할 값
    #     if node is None:
    #         return 0
        
    #     # 왼쪽 높이와 오른쪽 높이를 구함
    #     left_height = get_height(node.left_node)
    #     right_height = get_height(node.right_node)

    #     # 지름 갱신: (왼쪽 높이 + 오른쪽 높이)가 기록된 지름보다 크면 갱신
    #     longest_diameter = max(longest_diameter, left_height + right_height)

    #     # 반환값: 자신의 높이 (갱신값과 반환값이 다름)
    #     return 1 + max(left_height, right_height)

    # # 보조 함수를 루트에서 호출하고 기록된 지름을 반환
    # get_height(root)
    # return longest_diameter

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 루트가 None이면 반환할 값
    if root is None:
        return 0

    # 1단계: 스택으로 노드를 방문한 순서를 리스트에 기록 (부모가 자식보다 먼저 기록됨)
    # 방문 순서를 기록할 리스트
    visit_order: list[TreeNode] = []
    # 초기화: 루트를 담은 스택
    stack: list[TreeNode] = [root]
    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 노드를 꺼냄
        node = stack.pop()
        # 꺼낸 노드를 방문 순서 리스트에 기록
        visit_order.append(node)
        # 왼쪽 자식이 None이 아니면 스택에 추가
        if node.left_node is not None:
            stack.append(node.left_node)
        # 오른쪽 자식이 None이 아니면 스택에 추가
        if node.right_node is not None:
            stack.append(node.right_node)

    # 2단계: 방문 순서를 거꾸로 순회 (자식이 부모보다 먼저 처리됨)
    # 높이를 저장할 딕셔너리 (노드 -> 높이)
    height_by_node: dict[TreeNode, int] = {}
    # 지름을 기록할 변수 (초기값 0)
    longest_diameter = 0

    # 반복: 방문 순서를 거꾸로 순회
    for node in reversed(visit_order):
        # 왼쪽 높이, 오른쪽 높이를 딕셔너리에서 가져옴 (자식이 없으면 0)
        left_height = height_by_node[node.left_node] if node.left_node is not None else 0
        right_height = height_by_node[node.right_node] if node.right_node is not None else 0
        # 지름 갱신: (왼쪽 높이 + 오른쪽 높이)가 기록된 지름보다 크면 갱신
        longest_diameter = max(longest_diameter, left_height + right_height)
        # 현재 노드의 높이를 딕셔너리에 저장
        height_by_node[node] = 1 + max(left_height, right_height)

    # 지름을 반환
    return longest_diameter

# 조상(ancestor): 루트에서 어떤 노드까지 가능 경로 위의 노드다. 이 문제에서는 노드 자기 자신도 조상으로 본다.
# 공통 조상(Common Ancestor): 두 노드의 조상이면서 동시에 다른 노드의 조상이기도 한 노드를 의미한다.
# 최소 공통 조상(LCA, Lowest Common Ancestor): 두 노드의 공통 조상 중 가장 깊은 노드를 의미한다. 한 노드가 다른 노드의 조상이면 그 노드가 LCA다. 예를 들어 [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]에서 5와 4의 LCA는 5이다.

# 4. 이진 탐색 트리의 LCA
# BST는 왼쪽 서브트리의 값이 현재 값보다 작고 오른쪽 서브트리의 값이 현재 값보다 크다. 그래서 값 비교만으로 방향을 정할 수 있다.
# (1) 두 값이 모두 현재 값보다 작으면 LCA는 왼쪽 서브트리에 있다.
# (2) 두 값이 모두 현재 값보다 크면 LCA는 오른쪽 서브트리에 있다.
# (3) 그 외(두 값이 갈라지거나, 한 값이 현재 값과 같음)이면 현재 노드가 LCA다.
# 한쪽 방향으로만 내려가므로 재귀 없이 반복문 하나로 풀리고, 시간은 O(깊이)다.
def lowest_common_ancestor_bst(root: TreeNode | None, first_value: int, second_value: int) -> int:
    # 제약상 root는 None이 아님 (타입 좁히기용)
    assert root is not None

    # --- 방법 1: 재귀 ---
    # # 두 값이 모두 현재 값보다 작으면 왼쪽 서브트리에서 재귀
    # if first_value < root.value and second_value < root.value:
    #     return lowest_common_ancestor_bst(root.left_node, first_value, second_value)

    # # 두 값이 모두 현재 값보다 크면 오른쪽 서브트리에서 재귀
    # if first_value > root.value and second_value > root.value:
    #     return lowest_common_ancestor_bst(root.right_node, first_value, second_value)

    # # 그 외(두 값이 갈라지거나, 한 값이 현재 값과 같음)이면 현재 노드의 값이 답
    # return root.value

    # --- 방법 2: 반복문 (재귀 한도 무관) ---
    # 초기화: 현재 노드를 루트로 시작
    current_node = root

    # 반복: 답을 찾을 때까지
    while True:
        # 두 값이 모두 현재 값보다 작으면 왼쪽 자식으로 이동
        if first_value < current_node.value and second_value < current_node.value:
            assert current_node.left_node is not None
            current_node = current_node.left_node
        # 두 값이 모두 현재 값보다 크면 오른쪽 자식으로 이동
        elif first_value > current_node.value and second_value > current_node.value:
            assert current_node.right_node is not None
            current_node = current_node.right_node
        # 그 외이면 현재 노드의 값을 반환
        else:
            return current_node.value

# 5. 이진 트리의 LCA
# 값의 크기로 방향을 정할 수 없으므로 트리 전체를 탐색해야 한다.
# 재귀 방식은 각 노드가 "내 서브트리 안에서 찾은 노드"를 위로 반환한다.
# (1) 현재 노드가 두 값 중 하나이면 현재 노드를 반환한다. 한 값이 다른 값의 조상인 경우도 여기서 처리된다.
# (2) 왼쪽과 오른쪽 서브트리에서 모두 노드를 찾았으면, 두 값이 양쪽에 나뉘어 있으므로 현재 노드가 LCA다.
# (3) 한쪽에서만 찾았으면 그 결과를 그대로 위로 전달한다.
def lowest_common_ancestor(root: TreeNode | None, first_value: int, second_value: int) -> int:
    # 제약상 root는 None이 아님 (타입 좁히기용)
    assert root is not None
    
    # --- 방법 1: 재귀 ---
    # # 보조 함수: 노드를 받아 "서브트리 안에서 찾은 노드"를 반환
    # def find_node(node: TreeNode | None) -> TreeNode | None:
    #     # 기저 조건 1: 노드가 None이면 반환할 값
    #     if node is None:
    #         return None
    #     # 기저 조건 2: 현재 노드의 값이 두 값 중 하나이면 반환할 값 (한 값이 다른 값의 조상인 경우 포함)
    #     if node.value == first_value or node.value == second_value:
    #         return node
    #     # 왼쪽 서브트리와 오른쪽 서브트리에서 각각 찾은 결과를 구함
    #     left_found = find_node(node.left_node)
    #     right_found = find_node(node.right_node)
    #     # 양쪽에서 모두 찾았으면 현재 노드가 답
    #     if left_found is not None and right_found is not None:
    #         return node
    #     # 한쪽에서만 찾았으면 그 결과를 그대로 위로 전달
    #     return left_found if left_found is not None else right_found

    # # 보조 함수를 루트에서 호출하고 반환된 노드의 값을 반환
    # ancestor_node = find_node(root)
    # assert ancestor_node is not None
    # return ancestor_node.value

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: 모든 노드의 부모를 기록해 두고, 한 노드에서 루트까지의 조상을 모은 뒤
    #           다른 노드에서 올라가다 처음 만나는 조상이 답

    # 1단계: 스택으로 전체 노드를 순회하며 부모 딕셔너리(노드 -> 부모)를 만들고,
    #        두 값에 해당하는 노드를 찾아 기록 (루트의 부모는 None)
    # 부모 딕셔너리 (노드 -> 부모): 루트의 부모는 None으로 시작
    parent_by_node: dict[TreeNode, TreeNode | None] = {root: None}
    # 초기화: 루트를 담은 스팩
    stack: list[TreeNode] = [root]
    # 두 값에 해당하는 노드를 기록할 변수 (아직 못 찾았으므로 None)
    first_node: TreeNode | None = None
    second_node: TreeNode | None = None
    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 노드를 꺼냄
        node = stack.pop()
        # 꺼낸 노드의 값이 first_value이면 first_node에 기록
        if node.value == first_value:
            first_node = node
        # 꺼낸 노드의 값이 second_value이면 second_node에 기록
        if node.value == second_value:
            second_node = node
        # 왼쪽 자식이 None이 아니면 부모 딕셔너리에 (왼쪽 자식 -> 꺼낸 노드)를 기록하고 스택에 추가
        if node.left_node is not None:
            parent_by_node[node.left_node] = node
            stack.append(node.left_node)
        # 오른쪽 자식이 None이 아니면 부모 딕셔너리에 (오른쪽 자식 -> 꺼낸 노드)를 기록하고 스택에 추가
        if node.right_node is not None:
            parent_by_node[node.right_node] = node
            stack.append(node.right_node)
    # 두 노드를 모두 찾았는지 확인 (제약상 항상 참, 타입 좁히기용)
    assert first_node is not None and second_node is not None

    # 2단계: 첫 번째 노드에서 루트까지 올라가며 조상 집합에 추가 (자기 자신 포함)
    # 조상을 담을 집합
    ancestor_set: set[TreeNode] = set()
    # 올라갈 현재 위치를 첫 번째 노드로 시작
    climbing_node: TreeNode | None = first_node
    # 반복: 현재 위치가 None이 아닌 동안 (루트의 부모는 None이므로 루트까지 올라간 뒤 종료)
    while climbing_node is not None:
        # 현재 위치의 노드를 조상 집합에 추가
        ancestor_set.add(climbing_node)
        # 현재 위치를 부모 딕셔너리에서 찾은 부모로 이동
        climbing_node = parent_by_node[climbing_node]

    # 3단계: 두 번째 노드에서 올라가며 조상 집합에 처음 들어 있는 노드를 찾아 그 값을 반환
    # 올라갈 현재 위치를 두 번째 노드로 시작
    climbing_node = second_node
    # 반복: 현재 위치가 조상 집합에 없는 동안
    while climbing_node not in ancestor_set:
        # 현재 위치가 None이 아님을 확인 (제약상 항상 참, 타입 좁히기용)
        assert climbing_node is not None
        # 현재 위치를 부모 딕셔너리에서 찾은 부모로 이동
        climbing_node = parent_by_node[climbing_node]
    # 반복이 끝났을 때의 현재 위치가 처음 만난 조상이므로 그 노드의 값을 반환
    return climbing_node.value


has_path_sum_cases = [
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 22, True),
    ([1, 2, 3], 5, False),
    ([1, 2], 1, False),
    ([], 0, False),
    ([1], 1, True),
    ([-2, None, -3], -5, True),
    ([1, -2, -3, 1, 3, -2, None, -1], -1, True),
    ([1, 2], 3, True),
]

root_to_leaf_paths_cases = [
    ([1, 2, 3, None, 5], [[1, 2, 5], [1, 3]]),
    ([1], [[1]]),
    ([], []),
    ([1, 2], [[1, 2]]),
    ([1, None, 2], [[1, 2]]),
    ([1, 2, 3, 4, 5, 6, 7], [[1, 2, 4], [1, 2, 5], [1, 3, 6], [1, 3, 7]]),
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], [[5, 4, 11, 7], [5, 4, 11, 2], [5, 8, 13], [5, 8, 4, 5], [5, 8, 4, 1]]),
]

tree_diameter_cases = [
    ([1, 2, 3, 4, 5], 3),
    ([1, 2], 1),
    ([1], 0),
    ([], 0),
    ([1, 2, None, 3, 4, 5, None, None, 6], 4),
    ([1, None, 2, None, 3], 2),
]

bst_values = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
lowest_common_ancestor_bst_cases = [
    (bst_values, 2, 8, 6),
    (bst_values, 2, 4, 2),
    (bst_values, 3, 5, 4),
    (bst_values, 0, 5, 2),
    (bst_values, 7, 9, 8),
    (bst_values, 0, 9, 6),
    (bst_values, 4, 5, 4),
    ([2, 1], 2, 1, 2),
    ([2, 1, 3], 1, 3, 2),
]

binary_tree_values = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
lowest_common_ancestor_cases = [
    (binary_tree_values, 5, 1, 3),
    (binary_tree_values, 5, 4, 5),
    (binary_tree_values, 6, 4, 5),
    (binary_tree_values, 7, 4, 2),
    (binary_tree_values, 0, 8, 1),
    (binary_tree_values, 6, 8, 3),
    (binary_tree_values, 7, 0, 3),
    ([1, 2], 1, 2, 1),
    ([1, 2, 3, 4], 4, 3, 1),
]

print("[has_path_sum]")
for values, target_sum, expected in has_path_sum_cases:
    actual = has_path_sum(list_to_tree(values), target_sum)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | target_sum={target_sum} | expected={expected} | actual={actual}")

print("[root_to_leaf_paths]")
for values, expected in root_to_leaf_paths_cases:
    actual = root_to_leaf_paths(list_to_tree(values))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | expected={expected} | actual={actual}")

print("[tree_diameter]")
for values, expected in tree_diameter_cases:
    actual = tree_diameter(list_to_tree(values))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | expected={expected} | actual={actual}")

print("[lowest_common_ancestor_bst]")
for values, first_value, second_value, expected in lowest_common_ancestor_bst_cases:
    actual = lowest_common_ancestor_bst(list_to_tree(values), first_value, second_value)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | first={first_value} | second={second_value} | expected={expected} | actual={actual}")

print("[lowest_common_ancestor]")
for values, first_value, second_value, expected in lowest_common_ancestor_cases:
    actual = lowest_common_ancestor(list_to_tree(values), first_value, second_value)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | first={first_value} | second={second_value} | expected={expected} | actual={actual}")

# 한계 테스트: 큰 트리 (출력은 리스트 전체가 아니라 PASS/FAIL과 길이만)
# 편향 트리: skewed_values = [1, None] * 5000 (오른쪽 자식만 있는 깊이 5,000, len(values) = 10,000, 모든 값이 1)
skewed_values: list[int | None] = [1, None] * 5_000

# has_path_sum(skewed_values, 5000) = True
# has_path_sum(skewed_values, 4999) = False
# root_to_leaf_paths(skewed_values): 경로가 1개이고 그 길이가 5000 (리스트 전체를 출력하지 말고 길이만 확인)
# tree_diameter(skewed_values) = 4999

# 값이 모두 다른 편향 트리: distinct_values = -1000부터 1000까지 x마다 [x, None]을 이어 붙인 값
#   (값 범위 제약 때문에 노드 수 2,001, 깊이 2,001이 최대. 오른쪽으로만 증가하므로 유효한 BST이기도 함)
distinct_values: list[int | None] = []
for value in range(-1_000, 1_001):
    distinct_values.extend([value, None])

# lowest_common_ancestor_bst(distinct_values, -1000, 1000) = -1000 (루트가 first_value라 첫 호출에서 바로 반환)
# lowest_common_ancestor_bst(distinct_values, 999, 1000) = 999
# lowest_common_ancestor(distinct_values, -1000, 1000) = -1000 (위와 같은 이유로 깊은 재귀는 일어나지 않음)
# lowest_common_ancestor(distinct_values, 999, 1000) = 999
# lowest_common_ancestor(distinct_values, 0, 1000) = 0

# 검사마다 list_to_tree로 트리를 새로 만든다
skewed_checks = [
    (
        "has_path_sum(skewed, 5000)",
        lambda: has_path_sum(list_to_tree(skewed_values), 5000),
        True,
    ),
    (
        "has_path_sum(skewed, 4999)",
        lambda: has_path_sum(list_to_tree(skewed_values), 4999),
        False,
    ),
    (
        "root_to_leaf_paths(skewed): (경로 개수, 첫 경로 길이)",
        lambda: (
            len(root_to_leaf_paths(list_to_tree(skewed_values))),
            len(root_to_leaf_paths(list_to_tree(skewed_values))[0]),
        ),
        (1, 5000),
    ),
    (
        "tree_diameter(skewed)",
        lambda: tree_diameter(list_to_tree(skewed_values)),
        4999,
    ),
    (
        "lowest_common_ancestor_bst(distinct, -1000, 1000)",
        lambda: lowest_common_ancestor_bst(list_to_tree(distinct_values), -1000, 1000),
        -1000,
    ),
    (
        "lowest_common_ancestor_bst(distinct, 999, 1000)",
        lambda: lowest_common_ancestor_bst(list_to_tree(distinct_values), 999, 1000),
        999,
    ),
    (
        "lowest_common_ancestor(distinct, -1000, 1000)",
        lambda: lowest_common_ancestor(list_to_tree(distinct_values), -1000, 1000),
        -1000,
    ),
    (
        "lowest_common_ancestor(distinct, 999, 1000)",
        lambda: lowest_common_ancestor(list_to_tree(distinct_values), 999, 1000),
        999,
    ),
    (
        "lowest_common_ancestor(distinct, 0, 1000)",
        lambda: lowest_common_ancestor(list_to_tree(distinct_values), 0, 1000),
        0,
    ),
]

print(f"[limit test] skewed len={len(skewed_values)} | distinct len={len(distinct_values)}")
for name, check_function, expected in skewed_checks:
    try:
        actual = check_function()
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name} | expected={expected} | actual={actual}")
    except RecursionError:
        print(f"FAIL | {name} | RecursionError")
print("-------------------------------------")