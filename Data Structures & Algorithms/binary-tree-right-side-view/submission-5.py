# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """
            Nodes that are visible on the right side of the tree
                - root
                - right most nodes of right subtrees
                - right most nodes of left subtree with no right subtree
            
            Approach -> DFS (pre order traversal)
                - N R L
        """
        if not root:
            return []
        res = []
        depth_ls = []
        q = deque([root])
        while q:
            ls = []
            for _ in range(len(q)):
                node = q.popleft()
                ls.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            depth_ls.append(ls)
        for d in depth_ls:
            res.append(d[-1])
        return res


