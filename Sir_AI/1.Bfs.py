# Define the graph as a dictionary (Adjacency List representation)
# Each key represents a node, and the value is a list of connected (neighbor) nodes
graph = {
    5: [3, 7],
    3: [2, 4],
    7: [8],
    2: [],
    4: [8],
    8: []
}

# Print the graph structure for reference
print("Graph Representation:", graph)

# Create two empty lists:
# 'visited' will keep track of visited nodes
# 'queue' will be used to maintain the BFS traversal order
visited = []
queue = []

# Define the BFS function
def bfs(visited, graph, start_node):
    # Step 1: Mark the starting node as visited and enqueue it
    visited.append(start_node)
    queue.append(start_node)

    # Step 2: Loop until the queue is empty
    while queue:
        # Dequeue a node from the front of the queue
        node = queue.pop(0)
        # Print the current node (this represents visiting the node)
        print(node, end=" ")

        # Step 3: Explore all unvisited neighbors of the current node
        for neighbour in graph[node]:
            if neighbour not in visited:
                # If neighbor has not been visited, mark it as visited and enqueue it
                visited.append(neighbour)
                queue.append(neighbour)

# Print traversal header
print("\nFollowing is the BFS Traversal:")

# Call the BFS function starting from node 5
bfs(visited, graph, 5)
