# 복원(reconstruction)
# 순회 결과(값의 나열)만 보고 원래 트리의 구조를 다시 만드는 작업

# 문제
# 1. build_tree_from_preorder_inorder: 전위 순회와 중위 순회 결과로 트리를 복원한다.
# 2. build_tree_from_inorder_postorder: 중위 순회와 후위 순회 결과로 트리를 복원한다.
# 3. sorted_array_to_bst: 오름차순 배열로 높이 균형(height-balanced) 이진 탐색 트리를 만든다. 결과가 유일하지 않으므로 다음 규칙을 고정한다. 구간 [low, high]의 루트는 (low + high) // 2 위치(짝수 개면 앞쪽 가운데)의 값이다.
# 4. serialize_tree: 트리를 전위 순회로 문자열로 만든다. 노드는 값, None은 #으로 쓰고 쉼표로 이어 붙인다. 빈 트리는 "#"이다.
# 5. deserialize_tree: 4번 형식의 문자열을 트리로 되돌린다.

# 제약
# 1~3번: 값은 서로 다르고 -1000 이상 1000 이하이며, 노드 수는 0 이상 2,001 이하다. 입력 순회 결과는 같은 트리에서 나온 것이 보장된다. 3번의 입력은 중복 없는 오름차순이다.
# 4~5번: 값이 중복될 수 있고 -1000 이상 1000 이하이며, 노드 수는 0 이상 10_000 이하다.

# 순회 결과 하나로는 부족한 이유
# 전위 순회 [1, 2] 하나로는 [1, 2] (2가 왼쪽 자식)와 [1, None, 2] (2가 오른쪽 자식)를 구분할 수 없다.
# 구조를 정하려면 "어디까지가 왼쪽 서브트리인가"를 알려주는 정보가 하나 더 필요하다.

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

# 1. 전위 순회 + 중위 순회로 트리 복원
def build_tree_from_preorder_inorder(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    # --- 방법 1: 재귀 ---
    # # 중위 순회의 (값 -> 위치) 딕셔너리 생성 (list.index를 노드마다 호출하면 전체 O(N^2))
    # inorder_index_by_value: dict[int, int] = {value: index for index, value in enumerate(inorder)}

    # # 보조 함수: 전위 구간(시작, 끝)과 중위 구간(시작, 끝)을 매개변수로 받아 그 구간의 서브트리를 반환
    # def build_range(preorder_start: int, preorder_end: int, inorder_start: int, inorder_end: int) -> TreeNode | None:
    #     # 기저 조건: 전위 구간이 비어 있으면(시작 > 끝) 반환할 값
    #     if preorder_start > preorder_end:
    #         return None
    #     # 루트 값: 전위 구간의 첫 값
    #     root_value = preorder[preorder_start]

    #     # 중위 순회에서 루트의 위치를 딕셔너리에서 가져옴
    #     root_inorder_index = inorder_index_by_value[root_value]

    #     # 왼쪽 서브트리의 노드 수: (루트 위치 - 중위 구간 시작)
    #     left_size = root_inorder_index - inorder_start

    #     # 루트 값으로 노드 생성
    #     node = TreeNode(root_value)

    #     # 왼쪽 자식: 전위 (시작 + 1 ~ 시작 + 왼쪽 노드 수), 중위 (중위 시작 ~ 루트 위치 - 1)로 재귀
    #     node.left_node = build_range(preorder_start + 1, preorder_start + left_size, inorder_start, root_inorder_index - 1)
    #     # 오른쪽 자식: 전위 (시작 + 왼쪽 노드 수 + 1 ~ 전위 끝), 중위 (루트 위치 + 1 ~ 중위 끝)으로 재귀
    #     node.right_node = build_range(preorder_start + left_size + 1, preorder_end, root_inorder_index + 1, inorder_end)

    #     # 노드를 반환
    #     return node

    # # 보조 함수를 전체 구간으로 호출하고 결과를 반환
    # return build_range(0, len(preorder)-1, 0, len(inorder)-1)

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: 보조 함수의 호출 하나를 작업(task) 하나로 보고 스택에 넣음
    #           작업 = (전위 시작, 전위 끝, 중위 시작, 중위 끝, 부모 노드, 왼쪽 자식 여부)

    # 중위 순회의 (값 -> 위치) 딕셔너리 생성
    inorder_index_by_value: dict[int, int] = {value: index for index, value in enumerate(inorder)}

    # 반환할 루트 노드를 담을 변수 (아직 없으므로 None)
    root_node: TreeNode | None = None

    # 초기화: 전체 구간과 부모 None으로 만든 첫 작업을 담은 스택
    stack: list[tuple[int, int, int, int, TreeNode | None, bool]] = [
        (0, len(preorder)-1, 0, len(inorder)-1, None, True)
    ]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 작업을 꺼냄
        preorder_start, preorder_end, inorder_start, inorder_end, parent_node, is_left_child = stack.pop()

        # 전위 구간이 비어 있으면 이 작업은 건너뜀
        if preorder_start > preorder_end:
            continue

        # 루트 값: 전위 구간의 첫 값
        root_value = preorder[preorder_start]

        # 중위 순회에서 루트의 위치를 딕셔너리에서 가져옴
        root_inorder_index = inorder_index_by_value[root_value]

        # 왼쪽 서브트리의 노드 수: (루트 위치 - 중위 구간 시작)
        left_size = root_inorder_index - inorder_start

        # 루트 값으로 노드 생성
        node = TreeNode(root_value)

        # 부모가 None이면 이 노드를 반환할 루트로 기록
        if parent_node is None:
            root_node = node

        # 부모가 있고 왼쪽 자식 여부가 참이면 부모의 왼쪽 자식으로 연결
        elif is_left_child:
            parent_node.left_node = node

        # 부모가 있고 왼쪽 자식 여부가 거짓이면 부모의 오른쪽 자식으로 연결
        else:
            parent_node.right_node = node

        # 오른쪽 서브트리 작업을 스택에 추가 (부모는 방금 만든 노드, 왼쪽 자식 여부는 거짓)
        stack.append((preorder_start + left_size + 1, preorder_end, root_inorder_index+1, inorder_end, node, False))
        # 왼쪽 서브트리 작업을 스택에 추가 (부모는 방금 만든 노드, 왼쪽 자식 여부는 참)
        stack.append((preorder_start + 1, preorder_start + left_size, inorder_start, root_inorder_index - 1, node, True))

    # 루트를 반환
    return root_node

# 2. 중위 순회 + 후위 순회로 트리 복원
def build_tree_from_inorder_postorder(inorder: list[int], postorder: list[int]) -> TreeNode | None:
    # --- 방법 1: 재귀 ---
    # # 중위 순회의 (값 -> 위치) 딕셔너리 생성
    # inorder_index_by_value: dict[int, int] = {value: index for index, value in enumerate(inorder)}

    # # 보조 함수: 중위 구간(시작, 끝)과 후위 구간(시작, 끝)을 매개변수로 받아 그 구간의 서브트리를 반환
    # def build_range(inorder_start: int, inorder_end: int, postorder_start: int, postorder_end: int) -> TreeNode | None:
    #     # 기저 조건: 중위 구간이 비어 있으면(시작 > 끝) 반환할 값
    #     if inorder_start > inorder_end:
    #         return None
        
    #     # 루트 값: 후위 구간의 마지막 값
    #     root_value = postorder[postorder_end]

    #     # 중위 순회에서 루트의 위치를 딕셔너리에서 가져옴
    #     root_inorder_index = inorder_index_by_value[root_value]

    #     # 왼쪽 서브트리의 노드 수: (루트 위치 - 중위 구간 시작)
    #     left_size = root_inorder_index - inorder_start

    #     # 루트 값으로 노드 생성
    #     node = TreeNode(root_value)

    #     # 왼쪽 자식: 중위 (중위 시작 ~ 루트 위치 - 1), 후위 (후위 시작 ~ 후위 시작 + 왼쪽 노드 수 - 1)로 재귀
    #     node.left_node = build_range(inorder_start, root_inorder_index-1, postorder_start, postorder_start + left_size - 1)
    #     # 오른쪽 자식: 중위 (루트 위치 + 1 ~ 중위 끝), 후위 (후위 시작 + 왼쪽 노드 수 ~ 후위 끝 - 1)로 재귀
    #     node.right_node = build_range(root_inorder_index + 1, inorder_end, postorder_start + left_size, postorder_end - 1)

    #     # 노드를 반환
    #     return node

    # # 보조 함수를 전체 구간으로 호출하고 결과를 반환
    # return build_range(0, len(inorder)-1, 0, len(postorder)-1)

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: 보조 함수의 호출 하나를 작업(task) 하나로 보고 스택에 넣음
    #           작업 = (중위 시작, 중위 끝, 후위 시작, 후위 끝, 부모 노드, 왼쪽 자식 여부)

    # 중위 순회의 (값 -> 위치) 딕셔너리 생성
    inorder_index_by_value: dict[int, int] = {value: index for index, value in enumerate(inorder)}

    # 반환할 루트 노드를 담을 변수 (아직 없으므로 None)
    root_node: TreeNode | None = None

    # 초기화: 전체 구간과 부모 None으로 만든 첫 작업을 담은 스택
    stack: list[tuple[int, int, int, int, TreeNode | None, bool]] = [
        (0, len(inorder)-1, 0, len(postorder)-1, None, True)
    ]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 작업을 꺼냄
        inorder_start, inorder_end, postorder_start, postorder_end, parent_node, is_left_child = stack.pop()
        
        # 중위 구간이 비어 있으면 이 작업은 건너뜀
        if inorder_start > inorder_end:
            continue

        # 루트 값: 후위 구간의 마지막 값
        root_value = postorder[postorder_end]
        # 중위 순회에서 루트의 위치를 딕셔너리에서 가져옴
        root_inorder_index = inorder_index_by_value[root_value]
        # 왼쪽 서브트리의 노드 수: (루트 위치 - 중위 구간 시작)
        left_size = root_inorder_index - inorder_start
        # 루트 값으로 노드 생성
        node = TreeNode(root_value)

        # 부모가 None이면 이 노드를 반환할 루트로 기록
        if parent_node is None:
            root_node = node
        # 부모가 있고 왼쪽 자식 여부가 참이면 부모의 왼쪽 자식으로 연결
        elif is_left_child:
            parent_node.left_node = node
        # 부모가 있고 왼쪽 자식 여부가 거짓이면 부모의 오른쪽 자식으로 연결
        else:
            parent_node.right_node = node
        
        # 왼쪽 서브트리 작업을 스택에 추가 (부모는 방금 만든 노드, 왼쪽 자식 여부는 참)
        stack.append((inorder_start, root_inorder_index-1, postorder_start, postorder_start+left_size-1, node, True))
        # 오른쪽 서브트리 작업을 스택에 추가 (부모는 방금 만든 노드, 왼쪽 자식 여부는 거짓)
        stack.append((root_inorder_index+1, inorder_end, postorder_start+left_size, postorder_end-1, node, False))

    # 루트를 반환
    return root_node

# 전위 + 후위는 다루지 않는 이유
# 두 순회만으로는 트리가 유일하지 않을 수 있기 떄문에 제외함.
# 전위 [1, 2], 후위 [2, 1]은 2가 왼쪽 짜식인 경우와 오른쪽 자식인 경우 모두 가능함.

# 3. 정렬된 배열로 높이 균형 이진 탐색 트리 만들기
# 이진 탐색 트리(BST)의 중위 순회는 항상 오름차순이다.
# 오름차순 배열의 가운데 값을 루트로 정하고 양쪽 구간에서 같은 과정을 반복하면 높이 차이가 최소인 BST가 된다.
# 가운데를 고르는 규칙에 따라 결과가 달라지므로 규칙을 문제에서 고정한다.
def sorted_array_to_bst(sorted_values: list[int]) -> TreeNode | None:
    # (깊이가 약 log N이라 재귀 한도에 걸리지 않으므로 방법 1(재귀)만 작성)
    # 규칙: 구간 [low, high]의 루트는 (low + high) // 2 위치의 값 (짝수 개이면 앞쪽 가운데)

    # 보조 함수: 구간의 시작(low)과 끝(high)을 매개변수로 받아 그 구간의 서브트리를 반환
    def build_range(low: int, high: int) -> TreeNode | None:
        # 기저 조건: 구간이 비어 있으면(low > high) 반환할 값
        if low > high:
            return None
        
        # 가운데 위치 계산
        middle_index = (low + high) // 2
        # 가운데 값으로 노드 생성
        node = TreeNode(sorted_values[middle_index])
        
        # 왼쪽 자식: 구간 (low ~ 가운데 - 1)로 재귀
        node.left_node = build_range(low, middle_index-1)
        # 오른쪽 자식: 구간 (가운데 + 1 ~ high)로 재귀
        node.right_node = build_range(middle_index+1, high)
        
        # 노드를 반환
        return node

    # 보조 함수를 전체 구간으로 호출하고 결과를 반환
    return build_range(0, len(sorted_values)-1)

# 직렬화와 역직렬화
# - 직렬화: 트리를 저장하거나 전송할 수 있는 문자열로 바꾸는 작업
# - 역직렬화: 그 문자열을 다시 트리로 만드는 작업
# 전위 순회에 None 위치를 #로 함께 기록하면, 값 중복 여부와 상관없이 순회 결과 하나만으로 구조가 유일하게 정해진다.
# 위의 "순회 하나로는 부족하다"는 문제를 None 표시로 해결한 방식이다.

# 4. 트리를 문자열로 직렬화
def serialize_tree(root: TreeNode | None) -> str:
    # 형식: 전위 순회 (노드는 값, None은 "#"), 쉼표로 이어 붙임

    # --- 방법 1: 재귀 ---
    # # 토큰(문자열)을 담을 리스트
    # tokens: list[str] = []

    # # 보조 함수: 노드를 매개변수로 받음
    # def collect_tokens(node: TreeNode | None) -> None:
    #     # 기저 조건: 노드가 None이면 "#"을 토큰 리스트에 추가하고 종료
    #     if node is None:
    #         tokens.append("#")
    #         return
    #     # 노드의 값을 문자열로 바꿔 토큰 리스트에 추가
    #     tokens.append(str(node.value))
    #     # 왼쪽 자식으로 재귀
    #     collect_tokens(node.left_node)
    #     # 오른쪽 자식으로 재귀
    #     collect_tokens(node.right_node)

    # # 보조 함수를 루트에서 호출
    # collect_tokens(root)

    # # 토큰을 쉼표로 이어 붙여 반환
    # return ",".join(tokens)

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: None도 스택에 넣어서, 꺼냈을 때 "#"으로 기록

    # 토큰(문자열)을 담을 리스트
    tokens: list[str] = []

    # 초기화: 루트(None일 수도 있음)를 담은 스택
    stack: list[TreeNode | None] = [root]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 노드를 꺼냄
        node = stack.pop()
        # 노드가 None이면 "#"을 토큰 리스트에 추가하고 다음 반복으로 이동
        if node is None:
            tokens.append("#")
            continue
        
        # 노드의 값을 문자열로 바꿔 토큰 리스트에 추가
        tokens.append(str(node.value))
        # 오른쪽 자식을 스택에 추가 (None이어도 추가)
        stack.append(node.right_node)
        # 왼쪽 자식을 스택에 추가 (None이어도 추가, 나중에 넣어야 먼저 꺼내짐)
        stack.append(node.left_node)

    # 토큰을 쉼표로 이어 붙여 반환
    return ",".join(tokens)

# 5. 문자열을 트리로 역직렬화
def deserialize_tree(data: str) -> TreeNode | None:
    # --- 방법 1: 재귀 ---
    # # 문자열을 쉼표로 나눈 토큰 리스트를 이터레이터로 만듦 (재귀 호출들이 같은 이터레이터를 공유)
    # token_iterator = iter(data.split(","))

    # # 보조 함수: 인자 없음
    # def build_node() -> TreeNode | None:
    #     # 이터레이터에서 토큰 하나를 꺼냄
    #     token = next(token_iterator)
        
    #     # 토큰이 "#"이면 반환할 값
    #     if token == "#":
    #         return None
        
    #     # 토큰을 정수로 바꿔 노드 생성
    #     node = TreeNode(int(token))
    #     # 왼쪽 자식: 보조 함수 재귀 호출 결과 (왼쪽을 먼저 호출해야 토큰 순서가 맞음)
    #     node.left_node = build_node()
    #     # 오른쪽 자식: 보조 함수 재귀 호출 결과
    #     node.right_node = build_node()
    #     # 노드를 반환
    #     return node

    # # 보조 함수를 호출하고 결과를 반환
    # return build_node()

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: 스택에 (자식을 기다리는 노드, 다음에 채울 자리 "left" 또는 "right")를 쌓음

    # 문자열을 쉼표로 나눈 토큰 리스트
    tokens = data.split(",")

    # 예외 처리: 첫 토큰이 "#"이면 반환할 값
    if tokens[0] == "#":
        return None

    # 첫 토큰으로 루트 노드 생성
    root_node = TreeNode(int(tokens[0]))

    # 초기화: (루트, "left")를 담은 스택
    stack: list[tuple[TreeNode, str]] = [(root_node, "left")]

    # 반복: 첫 토큰 이후의 토큰마다
    for token in tokens[1:]:
        # 스택의 맨 위(꺼내지 않고 확인)에서 (부모 노드, 채울 자리)를 가져옴
        parent_node, slot = stack[-1]
        # 토큰이 "#"이면 자식은 None, 아니면 정수로 바꿔 노드 생성
        child_node = None if token == "#" else TreeNode(int(token))
        
        # 채울 자리가 "left"이면 부모의 왼쪽 자식으로 연결하고, 스택 맨 위를 (부모, "right")로 교체
        if slot == "left":
            parent_node.left_node = child_node
            stack[-1] = (parent_node, "right")
        # 채울 자리가 "right"이면 부모의 오른쪽 자식으로 연결하고, 스택 맨 위를 꺼냄 (부모는 더 채울 자리가 없음)
        else:
            parent_node.right_node = child_node
            stack.pop()

        # 자식이 None이 아니면 (자식, "left")를 스택에 추가
        if child_node is not None:
            stack.append((child_node, "left"))

    # 루트를 반환
    return root_node


build_tree_from_preorder_inorder_cases = [
    ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7]),
    ([1], [1], [1]),
    ([], [], []),
    ([1, 2], [2, 1], [1, 2]),
    ([1, 2], [1, 2], [1, None, 2]),
    ([1, 2, 3], [2, 1, 3], [1, 2, 3]),
    ([1, 2, 4, 5, 3, 6, 7], [4, 2, 5, 1, 6, 3, 7], [1, 2, 3, 4, 5, 6, 7]),
    ([1, 2, 3], [3, 2, 1], [1, 2, None, 3]),
]

build_tree_from_inorder_postorder_cases = [
    ([9, 3, 15, 20, 7], [9, 15, 7, 20, 3], [3, 9, 20, None, None, 15, 7]),
    ([1], [1], [1]),
    ([], [], []),
    ([2, 1], [2, 1], [1, 2]),
    ([1, 2], [2, 1], [1, None, 2]),
    ([4, 2, 5, 1, 6, 3, 7], [4, 5, 2, 6, 7, 3, 1], [1, 2, 3, 4, 5, 6, 7]),
    ([3, 2, 1], [3, 2, 1], [1, 2, None, 3]),
]

sorted_array_to_bst_cases = [
    ([-10, -3, 0, 5, 9], [0, -10, 5, None, -3, None, 9]),
    ([1, 3], [1, None, 3]),
    ([], []),
    ([1], [1]),
    ([1, 2, 3], [2, 1, 3]),
    ([1, 2, 3, 4, 5, 6, 7], [4, 2, 6, 1, 3, 5, 7]),
    ([1, 2, 3, 4], [2, 1, 3, None, None, None, 4]),
]

serialize_tree_cases = [
    ([1, 2, 3], "1,2,#,#,3,#,#"),
    ([], "#"),
    ([1], "1,#,#"),
    ([1, None, 2], "1,#,2,#,#"),
    ([1, 2, 3, None, None, 4, 5], "1,2,#,#,3,4,#,#,5,#,#"),
    ([-1, 0], "-1,0,#,#,#"),
]

deserialize_tree_cases = [
    ("1,2,#,#,3,#,#", [1, 2, 3]),
    ("#", []),
    ("1,#,#", [1]),
    ("1,#,2,#,#", [1, None, 2]),
    ("-1,0,#,#,#", [-1, 0]),
]

print("[build_tree_from_preorder_inorder]")
for preorder, inorder, expected in build_tree_from_preorder_inorder_cases:
    actual = tree_to_list(build_tree_from_preorder_inorder(preorder, inorder))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | preorder={preorder} | inorder={inorder} | expected={expected} | actual={actual}")

print("[build_tree_from_inorder_postorder]")
for inorder, postorder, expected in build_tree_from_inorder_postorder_cases:
    actual = tree_to_list(build_tree_from_inorder_postorder(inorder, postorder))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | inorder={inorder} | postorder={postorder} | expected={expected} | actual={actual}")

print("[sorted_array_to_bst]")
for sorted_values, expected in sorted_array_to_bst_cases:
    actual = tree_to_list(sorted_array_to_bst(sorted_values))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | sorted_values={sorted_values} | expected={expected} | actual={actual}")

print("[serialize_tree]")
for values, expected in serialize_tree_cases:
    actual = serialize_tree(list_to_tree(values))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | expected={expected!r} | actual={actual!r}")

print("[deserialize_tree]")
for data, expected in deserialize_tree_cases:
    actual = tree_to_list(deserialize_tree(data))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | data={data!r} | expected={expected} | actual={actual}")

# 한계 테스트: 깊은 트리 (출력은 리스트나 문자열 전체가 아니라 PASS/FAIL과 길이만)
# 편향 트리: skewed_values = [1, None] * 5000 (오른쪽 자식만 있는 깊이 5,000, len(values) = 10,000)
skewed_values: list[int | None] = [1, None] * 5000

# serialize_tree(skewed_values로 만든 트리) = "1,#," * 4999 + "1,#,#" (길이 20,001)
skewed_string = "1,#," * 4_999 + "1,#,#"

# deserialize_tree("1,#," * 4999 + "1,#,#")의 tree_to_list 결과가 skewed_values[:-1]과 같음
# 왕복: deserialize_tree(serialize_tree(skewed_values로 만든 트리))의 tree_to_list 결과가 skewed_values[:-1]과 같음

# 값이 모두 다른 편향 트리: distinct_values = -1000부터 1000까지 x마다 [x, None]을 이어 붙인 값 (노드 2,001개, 깊이 2,001)
distinct_values: list[int | None] = []
for value in range(-1000, 1001):
    distinct_values.extend([value, None])

# ascending_values = -1000부터 1000까지 오름차순 리스트, descending_values = ascending_values를 뒤집은 리스트
ascending_values = list(range(-1000, 1001))
descending_values = ascending_values[::-1]

# build_tree_from_preorder_inorder(ascending_values, ascending_values)의 tree_to_list 결과가 distinct_values[:-1]과 같음
# build_tree_from_inorder_postorder(ascending_values, descending_values)의 tree_to_list 결과가 distinct_values[:-1]과 같음
# (sorted_array_to_bst는 깊이가 약 log N이라 한계 테스트가 필요 없음)

# 검사마다 트리를 새로 만든다. 문자열과 리스트 전체를 출력하지 않도록 비교 결과나 길이만 반환한다.
skewed_checks = [
    (
        "serialize_tree(skewed) == 기대 문자열",
        lambda: serialize_tree(list_to_tree(skewed_values)) == skewed_string,
        True,
    ),
    (
        "len(serialize_tree(skewed))",
        lambda: len(serialize_tree(list_to_tree(skewed_values))),
        20001,
    ),
    (
        "deserialize_tree(기대 문자열) == skewed_values[:-1]",
        lambda: tree_to_list(deserialize_tree(skewed_string)) == skewed_values[:-1],
        True,
    ),
    (
        "왕복: deserialize_tree(serialize_tree(skewed))",
        lambda: tree_to_list(deserialize_tree(serialize_tree(list_to_tree(skewed_values)))) == skewed_values[:-1],
        True,
    ),
    (
        "build_tree_from_preorder_inorder(ascending, ascending)",
        lambda: tree_to_list(build_tree_from_preorder_inorder(ascending_values, ascending_values)) == distinct_values[:-1],
        True,
    ),
    (
        "build_tree_from_inorder_postorder(ascending, descending)",
        lambda: tree_to_list(build_tree_from_inorder_postorder(ascending_values, descending_values)) == distinct_values[:-1],
        True,
    ),
]

print(
    f"[limit test] skewed len={len(skewed_values)} | skewed_string len={len(skewed_string)} "
    f"| distinct len={len(distinct_values)} | ascending len={len(ascending_values)}"
)
for name, check_function, expected in skewed_checks:
    try:
        actual = check_function()
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name} | expected={expected} | actual={actual}")
    except RecursionError:
        print(f"FAIL | {name} | RecursionError")
print("-------------------------------------")