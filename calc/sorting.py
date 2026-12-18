from calc.arrays import MIN_VALUE, MAX_VALUE

def out_of_order(a, b, descending):
    """True, если пара (a, b) стоит в неверном порядке."""
    if descending:
        return a < b
    return a > b

def bubble(values, descending=False):
    n = len(values)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break

def selection(values, descending=False):
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]

def insertion(values, descending=False):
    for i in range(1, len(values)):
        current = values[i]
        j = i
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j = j - 1
        values[j] = current

def counting(values, descending=False):
    counters = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for v in values:
        counters[v - MIN_VALUE] += 1
    indexes = range(len(counters))
    if descending:
        indexes = reversed(indexes)
    k = 0
    for index in indexes:
        for _ in range(counters[index]):
            values[k] = index + MIN_VALUE
            k = k + 1

METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
}
