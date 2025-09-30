from apq import APQ, APQBinaryHeap, PQ
from graphreader import graphreader
from randomGraphs import randomGraph
import time

def initialDijkstra(sourceV, destV, g):
    '''First implementation of Dijktra using unsorted list APQ'''

    open = APQ() #open starts as an empty APQ
    closed = {} #closed starts as an empty dictionary
    locs = {} #locs starts an empty dictionary (each vertex is a key, its location in open is its value)
    preds = {sourceV : 0} #preds starts as a dictionary {s : None}

    s = open.add(0, sourceV)
    locs[sourceV] = s
    while open.length() > 0:
        #remove the min element v and its cost (key) from open
        p = open.remove_min()
        v = p[1]
        value = p[0]
        #remove the entry for v from locs and preds (which returns predecessor)
        if v in locs:
            locs[v] = None
        if v in preds:
            predecessor = preds[v]
            preds[v] = None
        #add an entry for v:(cost, predecessor) into closed
        closed[v] = (value, predecessor)
        
        if destV in closed:
            return closed

        for edge in g.get_edges(v):
            w = edge.opposite(v) # w is the opposite vertex to v in e
            newcost = 0
            if w not in closed: #if w is not in closed
                newcost = value + edge._element   #newcost is v's key plus e's cost
                if w not in locs: #if w is not in locs //i.e. not yet added into open
                    preds[w] = v #add w:v to preds,
                    c = open.add(newcost, w) #add w:newcost to open
                    locs[w] = c#add w:(elt returned from open) to locs
                else:   #else if newcost is better than w's oldcost
                    if newcost < locs[w]._key:
                        #update w:v in preds, update w's cost in open to newcost
                        preds[w] = v 
                        open.update_key(locs[w], newcost)
    return closed

def printPath(path, start, end):
    '''function to print the path of initialDijkstra()'''
    location = end
    while location != start:
        print(f'Vertex: {location} Cost: {path[location][0]}')
        location = path[location][1]
    print(f'Vertex: {start} Cost: 0')

def timedDijkstra(sourceV, destV, g):
    '''Same as initialDijkstra just returns the time elapsed between starting the function and it ending'''
    clocktime0 = time.time()
    open = APQ() #open starts as an empty APQ
    closed = {} #closed starts as an empty dictionary
    locs = {} #locs starts an empty dictionary (each vertex is a key, its location in open is its value)
    preds = {sourceV : 0} #preds starts as a dictionary {s : None}

    s = open.add(0, sourceV)
    locs[sourceV] = s
    while open.length() > 0:
        #remove the min element v and its cost (key) from open
        p = open.remove_min()
        v = p[1]
        value = p[0]
        #remove the entry for v from locs and preds (which returns predecessor)
        if v in locs:
            locs[v] = None
        if v in preds:
            predecessor = preds[v]
            preds[v] = None
        #add an entry for v:(cost, predecessor) into closed
        closed[v] = (value, predecessor)
        
        if destV in closed:
            clocktime1 = time.time()
            elapsed = clocktime1 - clocktime0
            return closed, elapsed

        for edge in g.get_edges(v):
            w = edge.opposite(v) # w is the opposite vertex to v in e
            newcost = 0
            if w not in closed: #if w is not in closed
                newcost = value + edge._element   #newcost is v's key plus e's cost
                if w not in locs: #if w is not in locs //i.e. not yet added into open
                    preds[w] = v #add w:v to preds,
                    c = open.add(newcost, w) #add w:newcost to open
                    locs[w] = c#add w:(elt returned from open) to locs
                else:   #else if newcost is better than w's oldcost
                    if newcost < locs[w]._key:
                        #update w:v in preds, update w's cost in open to newcost
                        preds[w] = v 
                        open.update_key(locs[w], newcost)
    clocktime1 = time.time()
    elapsed = clocktime1 - clocktime0
    return closed, elapsed

def increasingSizeTest(startSize, endSize):
    '''part of question three'''
    times = []
    for i in range(startSize, endSize):
        avgTimes = []
        avgPaths = []
        for _ in range(10):
            g, matrix = randomGraph(i, i)
            start = matrix[i//2][i//2]
            end = matrix[0][0]
            path, elapsed = timedDijkstra(start, end, g)
            pathlen = findPathLength(path, start, end)
            avgTimes.append(elapsed)
            avgPaths.append(pathlen)
        avgPath = sum(avgPaths) / len(avgPaths)
        avgtime = sum(avgTimes) / len(avgTimes)
        times.append(f'n and m = {i} average time = {avgtime} average path length = {avgPath}')
        print(i)
    return times

def findPathLength(path, start, end):
    '''function find the path from source to target of initialDijkstra()'''
    length = 0
    location = end
    while location != start:
        length += 1
        location = path[location][1]
    return length

def dijkstraAllNodes(sourceV, g):
    '''Implementation of Dijkstra which checks all nodes and does not stop when the target has been found'''
    clocktime0 = time.time()
    open = APQ() #open starts as an empty APQ
    closed = {} #closed starts as an empty dictionary
    locs = {} #locs starts an empty dictionary (each vertex is a key, its location in open is its value)
    preds = {sourceV : 0} #preds starts as a dictionary {s : None}

    s = open.add(0, sourceV)
    locs[sourceV] = s
    while open.length() > 0:
        #remove the min element v and its cost (key) from open
        p = open.remove_min()
        v = p[1]
        value = p[0]
        #remove the entry for v from locs and preds (which returns predecessor)
        if v in locs:
            locs[v] = None
        if v in preds:
            predecessor = preds[v]
            preds[v] = None
        #add an entry for v:(cost, predecessor) into closed
        closed[v] = (value, predecessor)
        
        for edge in g.get_edges(v):
            w = edge.opposite(v) # w is the opposite vertex to v in e
            newcost = 0
            if w not in closed: #if w is not in closed
                newcost = value + edge._element   #newcost is v's key plus e's cost
                if w not in locs: #if w is not in locs //i.e. not yet added into open
                    preds[w] = v #add w:v to preds,
                    c = open.add(newcost, w) #add w:newcost to open
                    locs[w] = c#add w:(elt returned from open) to locs
                else:   #else if newcost is better than w's oldcost
                    if newcost < locs[w]._key:
                        #update w:v in preds, update w's cost in open to newcost
                        preds[w] = v 
                        open.update_key(locs[w], newcost)
    clocktime1 = time.time()
    elapsed = clocktime1 - clocktime0
    return closed, elapsed
    
def timedDijkstraBinaryHeapAPQ(sourceV, destV, g):
    '''Same as timedDijkstra just uses the BinaryHeapAPQ'''
    clocktime0 = time.time()
    open = APQBinaryHeap() #open starts as an empty APQ
    closed = {} #closed starts as an empty dictionary
    locs = {} #locs starts an empty dictionary (each vertex is a key, its location in open is its value)
    preds = {sourceV : 0} #preds starts as a dictionary {s : None}

    s = open.add(0, sourceV)
    locs[sourceV] = s
    while open.length() > 0:
        #remove the min element v and its cost (key) from open
        p = open.remove_min()
        v = p[1]
        value = p[0]
        #remove the entry for v from locs and preds (which returns predecessor)
        if v in locs:
            locs[v] = None
        if v in preds:
            predecessor = preds[v]
            preds[v] = None
        #add an entry for v:(cost, predecessor) into closed
        closed[v] = (value, predecessor)
        
        if destV in closed:
            clocktime1 = time.time()
            elapsed = clocktime1 - clocktime0
            return closed, elapsed

        for edge in g.get_edges(v):
            w = edge.opposite(v) # w is the opposite vertex to v in e
            newcost = 0
            if w not in closed: #if w is not in closed
                newcost = value + edge._element   #newcost is v's key plus e's cost
                if w not in locs: #if w is not in locs //i.e. not yet added into open
                    preds[w] = v #add w:v to preds,
                    c = open.add(newcost, w) #add w:newcost to open
                    locs[w] = c#add w:(elt returned from open) to locs
                else:   #else if newcost is better than w's oldcost
                    if newcost < locs[w]._key:
                        #update w:v in preds, update w's cost in open to newcost
                        preds[w] = v 
                        open.update_key(locs[w], newcost)
    clocktime1 = time.time()
    elapsed = clocktime1 - clocktime0
    return closed, elapsed

def timedDijkstraPQ(sourceV, destV, g):
    '''Implementation of Dijkstra which uses a PQ instead of an APQ'''
    clocktime0 = time.time()
    open = PQ() #open starts as an empty APQ
    closed = {} #closed starts as an empty dictionary

    s = open.add(0, (sourceV, None))
    while open.length() > 0:
        #remove the min element v and its cost (key) from open
        p = open.remove_min()
        while p in closed:
            p = open.remove_min()
        v = p[1][0]
        value = p[0]
        pred = p[1][1]
        #add an entry for v:(cost, predecessor) into closed
        closed[v] = (value, pred)
        
        if destV in closed:
            clocktime1 = time.time()
            elapsed = clocktime1 - clocktime0
            return closed, elapsed

        for edge in g.get_edges(v):
            w = edge.opposite(v) # w is the opposite vertex to v in e
            newcost = 0
            if w not in closed: #if w is not in closed
                '''so when we expand out from a vertex, for each neighbour that is not already in closed, we just 
    add the new value into the open PQ, without checking if there is already an entry for it '''
                newcost = value + edge._element   
                open.add(newcost, (w, v))
                
    clocktime1 = time.time()
    elapsed = clocktime1 - clocktime0
    return closed, elapsed

def printPathPQ(path, start, end):
    '''Prints the path of the PQ implementation of Dijkstra'''
    for key in path:
        if path[key][1] == None:
            print(key._element, path[key][0], ' None')
        else:
            print(key._element, path[key][0], path[key][1]._element)
   







def questionOne():
    # part one
    g = graphreader('3.9\Alogrythms\Assignment\simplegraph1-2.txt')
    start = g.get_vertex_by_label(1)
    end = g.get_vertex_by_label(4)
    path = initialDijkstra(start, end, g)
    printPath(path, start, end)
    
    print('\n<--------------------------------------------------------->\n')

    g = graphreader('3.9\Alogrythms\Assignment\simplegraph2-2.txt')
    
    start = g.get_vertex_by_label(14)
    end = g.get_vertex_by_label(5)
    pathTwo = initialDijkstra(start, end, g)
    printPath(pathTwo, start, end)

def questionTwo():
    # part two
    g, matrix = randomGraph(4, 4) 
    start = matrix[0][0]
    end = matrix[3][3]
    pathThree = initialDijkstra(start, end, g)
    printPath(pathThree, start, end)

def questionThree():
    #part three
    x = increasingSizeTest(4, 126)
    for i in x:
        print(i)

def questionFour():
    #part four
    times = []
    for i in range(25, 251, 25):
        g, matrix = randomGraph(500, 500)
        start = matrix[i][i]
        end = matrix[0][0]
        path, elaspedReg = timedDijkstra(start, end, g)
        path, elaspedAllNodes = dijkstraAllNodes(start, g)
        times.append(f'At position [{i}][{i}] Specific Path Dijkstras took: {elaspedReg} All Nodes Dijkstras took: {elaspedAllNodes}  -> diff: {elaspedReg - elaspedAllNodes}')
        print(i)
    
    for time in times:
        print(time)

def questionFive():
    times = []
    for i in range(25, 250, 25):
        g, matrix = randomGraph(500, 500)
        start = matrix[i][i]
        end = matrix[0][0]
        path, elaspedUnsorted = timedDijkstra(start, end, g)
        path, elaspedBinaryHeap = timedDijkstraBinaryHeapAPQ(start, end, g)
        times.append(f'At position [{i}][{i}] Unsorted List APQ Dijkstras took: {elaspedUnsorted} Binary Heap APQ Dijkstras took: {elaspedBinaryHeap}  -> diff: {elaspedUnsorted - elaspedBinaryHeap}')
        print(i)
    
    for time in times:
        print(time)

def questionSix():
    #part six
    times = []
    for i in range(25, 101, 25):
        g, matrix = randomGraph(500, 500)
        start = matrix[i][i]
        end = matrix[0][0]
        path, elaspedReg = timedDijkstraPQ(start, end, g)
        times.append(f'At position [{i}][{i}] PQDijkstra took: {elaspedReg}')
        print(i)
    
    for time in times:
        print(time)

def dijkstraPQTest():
    
    g = graphreader('3.9\Alogrythms\Assignment\simplegraph1-2.txt')
    start = g.get_vertex_by_label(1)
    end = g.get_vertex_by_label(4)
    path, elapsed = timedDijkstraPQ(start, end, g)
    printPathPQ(path, start, end)
    
    print('\n<--------------------------------------------------------->\n')

    g = graphreader('3.9\Alogrythms\Assignment\simplegraph2-2.txt')
    
    start = g.get_vertex_by_label(14)
    end = g.get_vertex_by_label(5)
    pathTwo, elapsed = timedDijkstraPQ(start, end, g)
    printPathPQ(pathTwo, start, end)

if __name__ == '__main__':
    questionOne()
    #questionTwo()
    #questionThree()
    #questionFour()
    #questionFive()
    #questionSix()
    #dijkstraPQTest()
    