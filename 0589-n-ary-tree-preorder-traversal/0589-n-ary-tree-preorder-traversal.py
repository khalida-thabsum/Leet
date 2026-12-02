class Solution(object):
    def preorder(self, root):
        result = []

        def traverse(node):
            if not node:
                return

            result.append(node.val)

            for child in node.children:
                traverse(child)

        traverse(root)
        return result