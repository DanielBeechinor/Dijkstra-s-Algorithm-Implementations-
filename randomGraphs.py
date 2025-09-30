from graph import Graph
from random import randint



def randomGraph(n, m):
    matrix = []
    g = Graph()
    for i in range(n):
        h = [None] * m
        matrix.append(h)

    # make vertices
    num = 0
    for i in range(n):
        for j in range(m):
            matrix[i][j] = g.add_vertex(num)
            num += 1

    for i in range(n):
        for j in range(m):
            if i < n - 1:
                g.add_edge(matrix[i][j], matrix[i+1][j], randint(1, max(n, m)//2))
            if j < m - 1:
                g.add_edge(matrix[i][j], matrix[i][j+1], randint(1, max(n, m)//2))
    #print(g)
    
    return g, matrix


if __name__ == '__main__':
    x, matrix = randomGraph(500, 500)
    p = x.num_edges()
    print(p)