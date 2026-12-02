from abc import ABC, abstractmethod
from collections.abc import Iterator


class TreeNode(ABC):
    def __init__(self, number: int) -> None:
        self.number = number

    @property
    @abstractmethod
    def children(self) -> tuple["TreeNode", ...]:
        ...

    def walk(self) -> Iterator["TreeNode"]:
        stack = [self]
        while stack:
            node = stack.pop()
            yield node
            stack.extend(reversed(node.children))

    def contains(self, number: int) -> bool:
        return any(node.number == number for node in self.walk())

    @abstractmethod
    def all_leaves_even(self) -> bool:
        ...
