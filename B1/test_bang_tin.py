from bang_tin import NoticeBoard, post
from ai_bang_tin import remove_all, count_with_prefix, oldest


def create_board(values):
    board = NoticeBoard()

    for value in values:
        post(board, value)

    return board


def test_remove_all_basic():
    board = create_board(["TB101", "TB102", "TB103"])

    result = remove_all(board, "TB102")

    assert result == 1
    assert board.to_text() == "TB103 -> TB101 -> None"
    assert board.size == 2
    assert board.tail.value == "TB101"


def test_count_with_prefix():
    board = create_board(["TB101", "KT01", "TB102", "KT02"])

    assert count_with_prefix(board, "TB") == 2
    assert count_with_prefix(board, "KT") == 2


def test_oldest():
    board = create_board(["TB101", "TB102", "TB103"])

    assert oldest(board) == "TB101"


def test_empty_board():
    board = NoticeBoard()

    assert remove_all(board, "TB101") == 0
    assert count_with_prefix(board, "TB") == 0
    assert oldest(board) is None
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_remove_all_at_head():
    board = create_board(["TB101", "TB102", "TB103"])

    result = remove_all(board, "TB103")

    assert result == 1
    assert board.to_text() == "TB102 -> TB101 -> None"
    assert board.size == 2
    assert board.tail.value == "TB101"


def test_em_remove_all_at_tail():
    board = create_board(["TB101", "TB102", "TB103"])

    result = remove_all(board, "TB101")

    assert result == 1
    assert board.to_text() == "TB103 -> TB102 -> None"
    assert board.size == 2
    assert board.tail.value == "TB102"


def test_em_remove_all_consecutive():
    board = create_board(["TB101", "TB102", "TB102", "TB103"])

    result = remove_all(board, "TB102")

    assert result == 2
    assert board.to_text() == "TB103 -> TB101 -> None"
    assert board.size == 2
    assert board.tail.value == "TB101"


def test_em_remove_all_every_node():
    board = create_board(["TB101", "TB101", "TB101"])

    result = remove_all(board, "TB101")

    assert result == 3
    assert board.to_text() == "None"
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_count_empty_prefix():
    board = create_board(["TB101", "KT01"])

    assert count_with_prefix(board, "") == 2


def test_em_oldest_empty():
    board = NoticeBoard()

    assert oldest(board) is None


def test_em_oldest_single_node():
    board = create_board(["TB101"])

    assert oldest(board) == "TB101"