# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """
            preorder = [1,2,3,4]
             inorder = [2,1,3,4]
            
            create the root: root = TreeNode(preorder[0])
            find the idx in inorder = inorder.index(preorder[0])
            create the left recursively: left = self.buildTree(preorder[1:idx + 1], inorder[:idx])
            create the right recursively: right = self.buildTree(preorder[idx + 1:], inorder[idx + 1:])
        """
        
        pos = {val: i for i, val in enumerate(inorder)}
        self.pre = 0
        
        def build(l, r):
            if l > r:
                return None
            
            val = preorder[self.pre]
            self.pre += 1
            root = TreeNode(val)
            
            root.left = build(l, pos[val] - 1)
            root.right = build(pos[val] + 1, r)

            return root
        return build(0, len(inorder) - 1)