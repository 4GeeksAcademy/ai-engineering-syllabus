import random


def make_ids(amount):
    """Return a list of ticket IDs in random order. The seed makes it repeatable."""
    ids = [f"KLV-{number:06d}" for number in range(1, amount + 1)]
    random.seed(6)
    random.shuffle(ids)
    return ids
