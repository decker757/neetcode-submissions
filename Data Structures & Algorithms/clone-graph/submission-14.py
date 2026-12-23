"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}


        def dfs(node):
            if not node:
                return None

            if node in oldToNew:
                return oldToNew[node]
            
            root = Node(node.val)
            oldToNew[node] = root

            for nei in node.neighbors:
                oldToNew[node].neighbors.append(dfs(nei))
            return root
        return dfs(node)