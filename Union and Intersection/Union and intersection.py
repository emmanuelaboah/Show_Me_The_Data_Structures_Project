class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return str(self.value)

class LinkedList:
    def __init__(self):
        self.head = None

    def __str__(self):
        cur_head = self.head
        out_string = ""
        while cur_head:
            out_string += str(cur_head.value) + " -> "
            cur_head = cur_head.next
        return out_string

    def append(self, value):
        if self.head is None:
            self.head = Node(value)
            return

        node = self.head
        while node.next:
            node = node.next

        node.next = Node(value)

    def size(self):
        size = 0
        node = self.head
        while node:
            size += 1
            node = node.next

        return size


def values(linked):
    node = linked.head
    while node is not None:
        yield node.value
        node = node.next


def from_values(items):
    result = LinkedList()
    tail = None
    for item in items:
        node = Node(item)
        if tail is None:
            result.head = node
        else:
            tail.next = node
        tail = node
    return result


def union(llist_1, llist_2):
    return from_values(set(values(llist_1)) | set(values(llist_2)))


def intersection(llist_1, llist_2):
    return from_values(set(values(llist_1)) & set(values(llist_2)))


if __name__ == "__main__":
    cases = [
        ([], [], [], []),
        ([1, 1], [], [1], []),
        ([1, 2, 2], [2, 3], [1, 2, 3], [2]),
        ([2, 1], [1, 2], [1, 2], [1, 2]),
        ([1], [2], [1, 2], []),
    ]
    for left, right, all_items, common in cases:
        first, second = from_values(left), from_values(right)
        assert sorted(values(union(first, second))) == all_items
        assert sorted(values(intersection(first, second))) == common
        assert list(values(first)) == left and list(values(second)) == right
