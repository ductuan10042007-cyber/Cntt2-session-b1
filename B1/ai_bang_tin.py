def remove_all(board, notice_id):
    count = 0

    while board.head is not None and board.head.value == notice_id:
        removed = board.head
        board.head = board.head.next
        removed.next = None
        board.size -= 1
        count += 1

    if board.head is None:
        board.tail = None
        board.size = 0
        return count

    previous = board.head
    current = board.head.next

    while current is not None:
        if current.value == notice_id:
            previous.next = current.next

            if current == board.tail:
                board.tail = previous

            removed = current
            current = current.next
            removed.next = None

            board.size -= 1
            count += 1
        else:
            previous = current
            current = current.next

    return count


def count_with_prefix(board, prefix):
    count = 0
    current = board.head

    while current is not None:
        if current.value.startswith(prefix):
            count += 1

        current = current.next

    return count


def oldest(board):
    if board.head is None:
        return None

    return board.tail.value