from collections import defaultdict

class Counter():
    def __init__(self, string: str | None = None) -> None:
        self.items: defaultdict[str, int] = defaultdict(int)
        if string is not None:
            self.count(string)

    def count(self, string: str) -> None:
        self.items = defaultdict(int)
        for c in string:
            self.items[c] += 1

    def add_char(self, char: str) -> None:
        self.items[char] += 1

    def remove_char(self, char: str) -> None:
        if char in self.items:
            self.items[char] -= 1
            if self.items[char] <= 0:
                self.delete_char(char)

    def delete_char(self, char: str) -> None:
        self.items.pop(char, None)
    