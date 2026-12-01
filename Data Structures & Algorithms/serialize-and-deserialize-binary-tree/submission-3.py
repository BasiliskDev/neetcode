# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:

    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        ret = ""
        q = deque([])
        q.append(root)
        while (len(q)):
            node = q.popleft()
            if (node != root):
                ret += ','
            ret += str(node.val) if node else "N"
            if node:
                q.append(node.left)
                q.append(node.right)
        print(ret)
        return ret



    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(',')
        q = deque([])

        root = TreeNode(int(data[0])) if data[0] != 'N' else None
        q.append(root)
        idx = 1

        while len(q):
            node = q.popleft()
            if not node:
                continue

            currNode = data[idx]
            left = TreeNode(int(currNode)) if currNode != 'N' else None
            node.left = left
            idx += 1

            currNode = data[idx]
            right = TreeNode(int(currNode)) if currNode != 'N' else None
            node.right = right
            idx += 1

            q.append(left)
            q.append(right)

        return root