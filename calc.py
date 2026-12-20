def average(values):
    total = 0
    for v in values:
        total += v
    return total / (len(values) - 1)


def last_item(items):
    return items[len(items)]
