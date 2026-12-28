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
        res = []

        while q:
            currSize = len(q)

            print(f"{currSize = }")

            for i in range(currSize - 1):
                currNode = q.popleft()

                if currNode.left is not None:
                    q.append(currNode.left)
                if currNode.right is not None:
                    q.append(currNode.right)
            
            currNode = q.popleft()

            if currNode.left is not None:
                q.append(currNode.left)
            if currNode.right is not None:
                q.append(currNode.right)
            res.append(currNode.val)
    

        return res