def linear_search(ids, target):
    for position, ticket_id in enumerate(ids):
        if ticket_id == target:
            return position
    return -1


def binary_search(sorted_ids, target):
    low = 0
    high = len(sorted_ids) - 1
    while low <= high:
        middle = (low + high) // 2
        if sorted_ids[middle] == target:
            return middle
        if sorted_ids[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def build_index(ids):
    return {ticket_id: position for position, ticket_id in enumerate(ids)}


def dict_search(index, target):
    return index.get(target, -1)
