import sys
from dataclasses import dataclass, field
from itertools import chain, product
from pathlib import Path


@dataclass
class MicrowaveOperations:
    buttons: tuple
    operations: list = field(init=False)  # (method, args) for each button, in order

    def __post_init__(self):
        self.operations = [self.parse(button) for button in self.buttons]

    def parse(self, button):
        """Turn one button's text into (method to call, numbers on the button)."""
        text = button.strip("[]")
        match text:
            case "oct":
                return self.octal, ()
            case "bksp":
                return self.backspace, ()
            case _ if text.startswith("*"):
                return self.multiply, (int(text[1:]),)
            case _ if text.startswith("/"):
                return self.divide, (int(text[1:]),)
            case _ if "->" in text:
                a, b = text.split("->")
                return self.replace, (int(a), int(b))
            case _:
                return self.append, (int(text),)

    def apply_operations(self):
        value = 0
        for operation, args in self.operations:
            value = operation(value, *args)
        return value

    @staticmethod
    def append(value, a):
        # [A]: append A to the display; a 0 on screen is replaced
        if value == 0:
            return a
        return int(str(value) + str(a))

    @staticmethod
    def multiply(value, a):
        # [*A]
        return value * a

    @staticmethod
    def divide(value, a):
        # [/A]: rounded down
        return value // a

    @staticmethod
    def replace(value, a, b):
        # [A->B]: replace every A in the digits with B
        return int(str(value).replace(str(a), str(b)))

    @staticmethod
    def octal(value):
        # [oct]: show the octal digits as a decimal number
        return int(oct(value)[2:])

    @staticmethod
    def backspace(value):
        # [bksp]: drop the rightmost digit (one digit left becomes 0)
        return value // 10


def read_input(path="input.txt"):
    # one string per button, e.g. ["[9]", "[*9]", "[oct]"]
    return Path(path).read_text().split()


def total_combinations(buttons, max_presses=3):
    sequences = chain.from_iterable(
        product(buttons, repeat=presses) for presses in range(max_presses + 1)
    )
    return enumerate(sequences)


def part1(buttons):    
    operation_combos = total_combinations(buttons)
    return sum({MicrowaveOperations(combo).apply_operations() for i, combo in operation_combos})



def part2(buttons):
    operations = [MicrowaveOperations(()).parse(b) for b in buttons]
    seen = {0}
    pending = [0]
    while pending:
        value = pending.pop()
        for operation, args in operations:
            new = operation(value, *args)
            if new > 9999:      # more than four digits: the button does nothing
                new = value
            if new not in seen:
                seen.add(new)
                pending.append(new)
    return sum(seen)


if __name__ == "__main__":
    buttons = read_input()

    print("Part 1:", part1(buttons))
    print("Part 2:", part2(buttons))
