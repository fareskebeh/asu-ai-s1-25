'''myGraph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'D': [],
    'E': []
}

def depth_search(graph: dict, root: str, target: str, visited: set)-> bool:
    if root==target:
        print(f"node {target} found")
        return True
    if not root in visited:
        visited.add(root)
        for n in graph[root]:
            if depth_search(graph, n, target,visited):
                return True
    return False

visited = set()

depth_search(myGraph, 'A', 'D', visited)'''

# better version

class Tree:
    def __init__(self, val: str, left=None, right=None):
        self.val = val
        self.left = left
        self.right= right
    def depth_search(self, root: str, target: str, visited: set, level: int)-> str:
        level=0
        if root==target:
            return(f"{target} found at level {level}")
        else:
            level+=1
            root=root.left

tree_1 = Tree('A')

# first layer

tree_1.left = Tree('B')
tree_1.right = Tree ('C')

# second layer

tree_1.left.left = Tree('D')
tree_1.left.right = Tree('E')

tree_1.right.left = Tree('F')
tree_1.right.right = Tree('G')
