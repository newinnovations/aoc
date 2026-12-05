import re
import sys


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
        return int(digit if value == 0 else str(value) + digit)
    if operation == "multiply":
        return value * button[1]
    if operation == "divide":
        return value // button[1]
    if operation == "replace":
        return int(str(value).replace(str(button[1]), str(button[2])))
    if operation == "oct":
        return int(format(value, "o"))
    if operation == "bksp":
        return value // 10
    raise ValueError(f"unknown operation: {operation}")


def reachable_sum(text, max_presses=3):
    buttons = parse_buttons(text)
    reached = {0}
    frontier = {0}
    for _ in range(max_presses):
        frontier = {press(value, button) for value in frontier for button in buttons}
        reached.update(frontier)
    return sum(reached)


if __name__ == "__main__":
    print(reachable_sum(sys.stdin.read()))
