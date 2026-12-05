import re
import sys
from collections import deque


MAX_VALUE = 9999


def parse_buttons(text):
    buttons = []
    for label in re.findall(r"\[([^]]+)\]", text):
        if label == "oct":
            buttons.append(("oct",))
        elif label == "bksp":
            buttons.append(("bksp",))
        elif "->" in label:
            source, replacement = map(int, label.split("->"))
            buttons.append(("replace", source, replacement))
        elif label.startswith("*"):
            buttons.append(("multiply", int(label[1:])))
        elif label.startswith("/"):
            buttons.append(("divide", int(label[1:])))
        else:
            buttons.append(("append", int(label)))
    return buttons


def press(value, button):
    operation = button[0]
    if operation == "append":
        digit = str(button[1])
        result = int(digit if value == 0 else str(value) + digit)
    elif operation == "multiply":
        result = value * button[1]
    elif operation == "divide":
        result = value // button[1]
    elif operation == "replace":
        result = int(str(value).replace(str(button[1]), str(button[2])))
    elif operation == "oct":
        result = int(format(value, "o"))
    elif operation == "bksp":
        result = value // 10
    else:
        raise ValueError(f"unknown operation: {operation}")

    return value if result > MAX_VALUE else result


def reachable_sum(text):
    buttons = parse_buttons(text)
    reached = {0}
    queue = deque([0])
    while queue:
        value = queue.popleft()
        for button in buttons:
            next_value = press(value, button)
            if next_value not in reached:
                reached.add(next_value)
                queue.append(next_value)
    return sum(reached)


if __name__ == "__main__":
    print(reachable_sum(sys.stdin.read()))
