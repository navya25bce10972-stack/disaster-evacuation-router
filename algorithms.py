import heapq
import math
def bfs(graph,start,goal,blocked):
    queue=[[start]]
    visited=set()
    while queue:
        path=queue.pop(0)
        node=path[-1]
        if node==goal:
            return path
        if node in visited:
            continue
        visited.add(node)
        for neighbour in graph.neighbors(node):
            if (node,neighbour) not in blocked:
                new_path=path+[neighbour]
                queue.append(new_path)
    return None
def ucs(graph,start,goal,blocked):
    queue=[(0,[start])]
    visited=set()
    while queue:
        cost,path=heapq.heappop(queue)
        node=path[-1]
        if node==goal:
            return path,cost
        if node in visited:
            continue
        visited.add(node)
        for neighbor in graph.neighbors(node):
            if (node,neighbor) not in blocked:
                edge_cost=graph[node][neighbor][0].get('length',1)
                new_cost=cost+edge_cost
                heapq.heappush(queue,(new_cost,path+[neighbor]))
    return None,float('inf')
def heuristic(graph,node,goal):
    n=graph.nodes[node]
    g=graph.nodes[goal]
    lat1,lon1=n['y'],n['x']
    lat2,lon2=g['y'],g['x']
    return math.sqrt((lat1-lat2)**2+(lon1-lon2)**2)*111000
def astar(graph,start,goal,blocked,danger_zones):
    queue=[(0,0,[start])]
    visited=set()
    while queue:
        f,g,path=heapq.heappop(queue)
        node=path[-1]
        if node==goal:
            return path,g 
        if node in visited:
            continue
        visited.add(node)
        
        for neighbor in graph.neighbors(node):
            if (node,neighbor) not in blocked:
                edge_cost=graph[node][neighbor][0].get('length',1)
                danger_penalty=5000 if neighbor in danger_zones else 0
                new_g=g+edge_cost+danger_penalty
                new_h=heuristic(graph,neighbor,goal)
                new_f=new_g+new_h
                heapq.heappush(queue,(new_f,new_g,path+[neighbor]))
    return None,float('inf')

