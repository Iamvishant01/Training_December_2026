class Graph:
    def __init__(self,v):
        self.vertices = v
        self.graph = [[] for i in range (v)]

    def addEdge(self,source,destination):
        self.graph[source].append(destination)
        self.graph[destination].append(source)
        # add only this line for undirected graph

    def display(self):
        for vertex in range(self.vertices):
            print(vertex,"-->",self.graph[vertex])

    def graphDegree(self):
        print("\n degree of the vertex")
        for vertex in range(self.vertices):
            outDegree = len(self.graph[vertex])

            inDegree = 0

            for i in range(self.vertices):
                # outerr for loop
                for n in self.graph[i]:
                    # inner for loop
                    if n == vertex:
                        inDegree += 1
            print("vertex :",vertex)
            print("Indegree :",inDegree)
            print("Outdegree :",outDegree)
            
g = Graph(4)
g.addEdge(0,1)
g.addEdge(0,2)
g.addEdge(1,3)
g.addEdge(2,3)
g.display()
g.graphDegree()