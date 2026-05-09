
def is_safe(levels):
    diffs = [levels[i + 1] - levels[i] for i in range(len(levels) - 1)]

    increasing = all(1 <= d <= 3 for d in diffs)
    decreasing = all(-3 <= d <= -1 for d in diffs)

    return increasing or decreasing


def is_safe_with_dampener(levels):

    if is_safe(levels):
        return True


    for i in range(len(levels)):
        modified = levels[:i] + levels[i + 1:]

        if is_safe(modified):
            return True

    return False


safe_count = 0

with open("input.txt") as f:
    for line in f:
        levels = list(map(int, line.split()))

        if is_safe_with_dampener(levels):
            safe_count += 1

print("Part 2:", safe_count)