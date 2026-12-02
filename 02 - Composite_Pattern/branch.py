from typing import override

from tree_node import TreeNode


class Branch(TreeNode):
    def __init__(self, number: int, *children: TreeNode) -> None:
        super().__init__(number)
        if not children:
            raise ValueError('A branch must have at least one child')
        self._children = children

    @property
    @override
    def children(self) -> tuple[TreeNode, ...]:
        return self._children

    @override
    def all_leaves_even(self) -> bool:
        return all(child.all_leaves_even() for child in self.children)
