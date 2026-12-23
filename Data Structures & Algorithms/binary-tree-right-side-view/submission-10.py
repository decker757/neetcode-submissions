# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
            
        q = deque([root])
        depth = []
        while q:
            ls = []
            for _ in range(len(q)):
                node = q.popleft()
                ls.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            depth.append(ls)
        
        res = []
        for d in depth:
            res.append(d[-1])
        return res