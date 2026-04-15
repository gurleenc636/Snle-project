from graph import Graph
from heap import MaxHeap
from hashmap import HashMap
from trie import Trie


def main():

    g = Graph()
    g.load_from_file("data/network.txt")   


    pq = MaxHeap()
    hm = HashMap()
    trie = Trie()


    hm.insert("DepotA", {"location": "Abbotsford", "capacity": 100})
    hm.insert("DepotB", {"location": "Surrey", "capacity": 80})

    for node in g.adj:
        trie.insert(node)

    pq.push(("PKG001", 8, "ZoneNorth", 2.5))
    pq.push(("PKG002", 5, "ZoneSouth", 10.0))
    pq.push(("PKG003", 10, "DepotC", 0.8))


    while True:
        print("\n===== Smart Network Logistics Engine =====")
        print("1. Display Network Summary")
        print("2. Find Shortest Path")
        print("3. Detect Cycles")
        print("4. Dispatch Highest-Priority Package")
        print("5. Search Depot by Name")
        print("6. Autocomplete Depot Name")
        print("7. Exit")
        print("==========================================")

        choice = input("Enter choice: ")

       
        if choice == "1":
            print("\nTotal Nodes:", len(g.adj))
            edges = sum(len(v) for v in g.adj.values())
            print("Total Edges:", edges)

       
        elif choice == "2":
            start = input("Enter start node: ")
            end = input("Enter end node: ")

            if start not in g.adj or end not in g.adj:
                print("Invalid node.")
                continue

            dist, prev = g.dijkstra(start)
            path = g.get_path(prev, start, end)

            if path:
                print("Shortest Path:", path)
                print("Total Cost:", dist[end])
            else:
                print("No path found.")

       
        elif choice == "3":
            if g.detect_cycle():
                print("Cycle detected ")
            else:
                print("No cycle ")

       
        elif choice == "4":
            if not pq.is_empty():
                pkg = pq.pop()
                print("Dispatched:", pkg)
            else:
                print("No packages left.")

    
        elif choice == "5":
            name = input("Enter depot name: ")
            result = hm.search(name)

            if result:
                print("Depot Info:", result)
            else:
                print("Depot not found.")

        elif choice == "6":
            prefix = input("Enter prefix: ")
            results = trie.autocomplete(prefix)

            print("Matches:", results)

        elif choice == "7":
            print("Exiting SNLE...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()