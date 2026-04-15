class Graph:
    def __init__(self):
        self.adj = {}   

    def add_node(self, node):
        if node not in self.adj:
            self.adj[node] = []

    def add_edge(self, src, dest, weight):
        self.add_node(src)
        self.add_node(dest)
        self.adj[src].append((dest, weight))

    def load_from_file(self, filepath):
        with open(filepath, "r") as file:
            lines = file.readlines()

        mode = None

        for line in lines:
            line = line.strip()

            if line == "NODES":
                mode = "nodes"
                continue
            elif line == "EDGES":
                mode = "edges"
                continue

            if not line:
                continue

            if mode == "nodes":
                for node in line.split():
                    self.add_node(node)

            elif mode == "edges":
                parts = line.split()
                src = parts[0]
                dest = parts[1]
                weight = int(parts[2])
                self.add_edge(src, dest, weight)

    def dijkstra(self, start):
        from heap import MinHeap

        dist = {node: float('inf') for node in self.adj}
        prev = {node: None for node in self.adj}

        dist[start] = 0

        heap = MinHeap()
        heap.push((0, start))

        while not heap.is_empty():
            current_dist, current_node = heap.pop()

            for neighbor, weight in self.adj[current_node]:
                new_dist = current_dist + weight

                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    prev[neighbor] = current_node
                    heap.push((new_dist, neighbor))

        return dist, prev

    def get_path(self, prev, start, end):
        path = []
        current = end

        while current:
            path.append(current)
            current = prev[current]

        path.reverse()

        if path and path[0] == start:
            return path
        return []

    def detect_cycle(self):
        color = {node: "WHITE" for node in self.adj}

        def dfs(node):
            color[node] = "GRAY"

            for neighbor, _ in self.adj[node]:
                if color[neighbor] == "GRAY":
                    return True
                if color[neighbor] == "WHITE":
                    if dfs(neighbor):
                        return True

            color[node] = "BLACK"
            return False

        for node in self.adj:
            if color[node] == "WHITE":
                if dfs(node):
                    return True

        return False