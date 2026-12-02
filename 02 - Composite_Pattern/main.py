from branch import Branch
from leaf import Leaf


def main() -> None:
    tree = Branch(9, Leaf(2), Branch(7, Leaf(4), Leaf(6)))
    tree_with_odd_leaf = Branch(8, Leaf(2), Branch(4, Leaf(5)))
    tree_3 = Branch(3, Leaf(6), Leaf(8), Branch(7, Leaf(4), Leaf(6)), Branch(5, Leaf(14), Leaf(12)))

    print(f"\nNumbers in the first tree: {[node.number for node in tree.walk()]}")
    print(f"\nContains 7 on a branch: {tree.contains(7)}")
    print(f"Contains 6 on a leaf: {tree.contains(6)}")
    print(f"Contains 10: {tree.contains(10)}")
    print(f"All leaves in the first tree are even: {tree.all_leaves_even()}")
    print(f"\nNumbers in the second tree: {[node.number for node in tree_with_odd_leaf.walk()]}")
    print(f"\nAll leaves in the second tree are even: {tree_with_odd_leaf.all_leaves_even()}")
    print(f"\nNumbers in the third tree: {[node.number for node in tree_3.walk()]}")
    print(f"\nAll leaves in the third tree are even: {tree_3.all_leaves_even()}")


if __name__ == "__main__":
    main()
