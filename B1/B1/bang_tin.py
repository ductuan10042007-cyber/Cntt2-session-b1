class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeBoard:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.value)
            current = current.next

        result.append("None")
        return " -> ".join(result)


def post(board, notice_id):
    new_node = Node(notice_id)

    new_node.next = board.head
    board.head = new_node

    if board.tail is None:
        board.tail = new_node

    board.size += 1


def latest(board, k):
    result = []
    current = board.head

    if k <= 0:
        return result

    count = 0

    while current is not None and count < k:
        result.append(current.value)
        current = current.next
        count += 1

    return result


def pin(board, notice_id):
    if board.head is None:
        return False

    if board.head.value == notice_id:
        return True

    previous = board.head
    current = board.head.next

    while current is not None:
        if current.value == notice_id:
            previous.next = current.next

            if current == board.tail:
                board.tail = previous

            current.next = board.head
            board.head = current

            return True

        previous = current
        current = current.next

    return False


def archive_old(board, keep):
    removed = []

    if keep <= 0:
        current = board.head

        while current is not None:
            removed.append(current.value)
            current = current.next

        board.head = None
        board.tail = None
        board.size = 0

        return removed

    if keep >= board.size:
        return removed

    current = board.head
    count = 1

    while current is not None and count < keep:
        current = current.next
        count += 1

    if current is None:
        return removed

    old_node = current.next
    current.next = None
    board.tail = current

    while old_node is not None:
        removed.append(old_node.value)
        old_node = old_node.next

    board.size = keep

    return removed


ANSWERS = {
    "post": "O(1)",
    "pin": "O(n)",
    "archive_old": "O(n)",
    "list_insert_zero": "O(n)"
}