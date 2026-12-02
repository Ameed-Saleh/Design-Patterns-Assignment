from typing import override

from tree_node import TreeNode


class Leaf(TreeNode):
    @property
    @override
    def children(self) -> tuple[TreeNode, ...]:
        return ()

    @override
    def all_leaves_even(self) -> bool:
        return self.number % 2 == 0
