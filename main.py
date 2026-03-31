import osmnx as ox
import networkx as nx
import os
from algorithms import bfs, ucs, astar
from visualize import visualize, show_selection_map
from cities import get_city, CITIES

def load_map(city_data):
    cache = city_data['cache_file']
    if os.path.exists(cache):
        print(f"Loading {city_data['name']} map from cache...")
        G = ox.load_graphml(cache)
    else:
        print(f"Downloading {city_data['name']} map for first time...")
        G = ox.graph_from_place(city_data['osmnx_name'], network_type="drive")
        ox.save_graphml(G, cache)
        print("Map saved to cache!")
    print(f"Map loaded! Nodes: {len(G.nodes)} | Edges: {len(G.edges)}")
    return G

def setup_danger_zones(G, epicenter_node, danger_radius):
    danger_zone_nodes = set(
        nx.ego_graph(G, epicenter_node, radius=danger_radius, distance='length').nodes()
    )
    blocked_roads = set()
    for u, v in list(G.edges(epicenter_node))[:30]:
        blocked_roads.add((u, v))
        blocked_roads.add((v, u))
    danger_list = list(danger_zone_nodes)[:30]
    for i in range(len(danger_list) - 1):
        u, v = danger_list[i], danger_list[i + 1]
        if G.has_edge(u, v):
            blocked_roads.add((u, v))
            blocked_roads.add((v, u))
    print(f"Danger zone nodes: {len(danger_zone_nodes)}")
    print(f"Blocked roads: {len(blocked_roads)}")
    return danger_zone_nodes, blocked_roads

def show_menu():
    print("\n=== DISASTER EVACUATION ROUTER ===")
    print("\nSelect a city:")
    for key, city in CITIES.items():
        print(f"  {key}. {city['name']} — {city['disaster']}")
    print("  5. Custom city")
    return input("\nEnter choice (1-5): ").strip()

def get_start_node(G):
    print("\nPaste your coordinates from the map (format: lat, lon):")
    coords = input("Coordinates: ").strip()
    lat, lon = map(float, coords.split(","))
    node = ox.nearest_nodes(G, X=lon, Y=lat)
    print(f"Snapped to node: {node}")
    return node

def run_algorithms(G, start_node, shelter_node, blocked_roads, danger_zone_nodes):
    print("\nRunning BFS...")
    bfs_path = bfs(G, start_node, shelter_node, blocked_roads)
    print(f"BFS → {len(bfs_path)} nodes" if bfs_path else "BFS → No path found")

    print("Running UCS...")
    ucs_path, ucs_cost = ucs(G, start_node, shelter_node, blocked_roads)
    print(f"UCS → {len(ucs_path)} nodes | {ucs_cost:.0f}m" if ucs_path else "UCS → No path found")

    print("Running A*...")
    astar_path, astar_cost = astar(G, start_node, shelter_node, blocked_roads, danger_zone_nodes)
    print(f"A*  → {len(astar_path)} nodes | {astar_cost:.0f}m" if astar_path else "A* → No path found")

    print("\n--- ALGORITHM COMPARISON ---")
    print(f"BFS  → {len(bfs_path) if bfs_path else 'N/A'} nodes | distance unknown")
    print(f"UCS  → {len(ucs_path) if ucs_path else 'N/A'} nodes | {ucs_cost:.0f}m" if ucs_path else "UCS  → N/A")
    print(f"A*   → {len(astar_path) if astar_path else 'N/A'} nodes | {astar_cost:.0f}m" if astar_path else "A*   → N/A")

    return bfs_path, ucs_path, ucs_cost, astar_path, astar_cost

# --- MAIN PROGRAM ---
choice = show_menu()

if choice == "5":
    city_name = input("Enter city name (e.g. Kolkata, India): ").strip()
    cache = city_name.split(",")[0].lower().strip() + ".graphml"
    print("Enter epicenter coordinates (right click on Google Maps to get these):")
    epi_lat = float(input("Epicenter Latitude: "))
    epi_lon = float(input("Epicenter Longitude: "))
    print("Enter shelter coordinates:")
    shel_lat = float(input("Shelter Latitude: "))
    shel_lon = float(input("Shelter Longitude: "))
    city_data = {
        "name": city_name,
        "osmnx_name": city_name,
        "disaster": input("Disaster type (e.g. Flood, Earthquake): ").strip(),
        "epicenter": (epi_lat, epi_lon),
        "shelter": (shel_lat, shel_lon),
        "danger_radius": int(input("Danger radius in metres (e.g. 2000): ").strip()),
        "cache_file": cache
    }
else:
    city_data = get_city(choice)

if city_data is None:
    print("Invalid choice!")
else:
    G = load_map(city_data)

    epicenter_coords = city_data['epicenter']
    shelter_coords = city_data['shelter']

    epicenter_node = ox.nearest_nodes(G, X=epicenter_coords[1], Y=epicenter_coords[0])
    shelter_node = ox.nearest_nodes(G, X=shelter_coords[1], Y=shelter_coords[0])

    danger_zone_nodes, blocked_roads = setup_danger_zones(G, epicenter_node, city_data['danger_radius'])

    show_selection_map(G, epicenter_node, shelter_node, city_data['name'], city_data['disaster'])
    input("\nPress Enter once you have your coordinates...")

    start_node = get_start_node(G)

    bfs_path, ucs_path, ucs_cost, astar_path, astar_cost = run_algorithms(
        G, start_node, shelter_node, blocked_roads, danger_zone_nodes
    )

    if astar_path:
        visualize(G, astar_path, danger_zone_nodes, start_node, epicenter_node, shelter_node)