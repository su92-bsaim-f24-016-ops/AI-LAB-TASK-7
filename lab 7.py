from collections import deque

class Graph:
    def __init__(self, adjacency_map):
        self.adjacency_map = adjacency_map

    def get_neighbors(self, node):
        return self.adjacency_map.get(node, [])

    def heuristic(self, node):
        heuristic_values = {
            'A': 2,
            'B': 3,
            'C': 1,
            'D': 0
        }
        return heuristic_values.get(node, 0)

    def a_star_search(self, start, goal):
        open_set = set([start])
        closed_set = set()
        cost_from_start = {start: 0}
        parent_map = {start: None}

        while open_set:
            current_node = min(
                open_set,
                key=lambda node: cost_from_start[node] + self.heuristic(node)
            )

            if current_node == goal:
                return self.reconstruct_path(parent_map, start, goal)

            open_set.remove(current_node)
            closed_set.add(current_node)

            for (neighbor, weight) in self.get_neighbors(current_node):
                if neighbor in closed_set:
                    continue

                new_cost = cost_from_start[current_node] + weight

                if neighbor not in open_set or new_cost < cost_from_start.get(neighbor, float('inf')):
                    parent_map[neighbor] = current_node
                    cost_from_start[neighbor] = new_cost
                    if neighbor not in open_set:
                        open_set.add(neighbor)

        print("Path does not exist!")
        return None

    def reconstruct_path(self, parent_map, start, goal):
        path = deque()
        current = goal
        while current is not None:
            path.appendleft(current)
            current = parent_map[current]
        print(f"Path found: {list(path)}")
        return list(path)


if __name__ == "__main__":
    graph_data = {
        'A': [('B', 1), ('C', 3), ('D', 7)],
        'B': [('D', 5)],
        'C': [('D', 12)],
        'D': []
    }

    graph = Graph(graph_data)
    graph.a_star_search('A', 'D')
