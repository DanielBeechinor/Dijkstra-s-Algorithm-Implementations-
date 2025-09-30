class Element:
    """ A key, value and index. """
    def __init__(self, k, v, i):
        self._key = k
        self._value = v
        self._index = i

    def __eq__(self, other):
        return self._key == other._key
    
    def __lt__(self, other):
        return self._key < other._key
    
    def _wipe(self):
        self._key = None
        self._value = None
        self._index = None

class PQElement:
    """ A key, value and index. """
    def __init__(self, k, v):
        self._key = k
        self._value = v

    def __eq__(self, other):
        return self._key == other._key
    
    def __lt__(self, other):
        return self._key < other._key
    
    def _wipe(self):
        self._key = None
        self._value = None

class PQ:
    """ An APqueue using a python list."""
    def __init__(self):
        self._queue = []
        self._size = 0

    def add(self, key, item):
        '''add a new item into the priority queue with priority key, and return its Element in the APQ'''
        self._size += 1
        element = PQElement(key, item)
        self._queue.append(element)
        return element
    
    def min(self):
        lowestKey = self._queue[0]
        for item in self._queue:
            if lowestKey > item:
                lowestKey = item
        return lowestKey
    
    def remove_min(self):
        #search
        lowestKey = self._queue[0]
        index = 0
        for i in range(len(self._queue)):
            if self._queue[i] < lowestKey:
                lowestKey = self._queue[i]
                index = i
        
        #swap with last
        if self.length() < 1:
            #pop
            x = self._queue.pop()
            returnvalue = x._value
            returnkey = x._key
            x._wipe
            self._size -= 1
            return returnkey, returnvalue
        else:        
            self._queue[index], self._queue[-1] = self._queue[-1], self._queue[index]
            #pop
            x = self._queue.pop()
            returnvalue = x._value
            returnkey = x._key
            x._wipe
            self._size -= 1
            return returnkey, returnvalue
    
    def length(self):
        return len(self._queue)

class APQ:
    """ An APqueue using a python list."""
    def __init__(self):
        self._queue = []
        self._size = -1

    def add(self, key, item):
        '''add a new item into the priority queue with priority key, and return its Element in the APQ'''
        self._size += 1
        element = Element(key, item, self._size)
        self._queue.append(element)
        return element
    
    def min(self):
        lowestKey = self._queue[0]
        for item in self._queue:
            if lowestKey > item:
                lowestKey = item
        return lowestKey
    
    def remove_min(self):
        returnvalue = None
        returnkey = None
        #search
        lowestKey = self._queue[0]
        for item in self._queue:
            if item < lowestKey:
                lowestKey = item
        #swap with last
        if lowestKey._index == self._size:
            #pop
            x = self._queue.pop()
            returnvalue = x._value
            returnkey = x._key
            x._wipe
            self._size -= 1
            return returnkey, returnvalue
        else:        
            lastPlace = self._queue[self._size]
            impIndex = lowestKey._index
            self._queue[lowestKey._index], self._queue[self._size] = self._queue[self._size], self._queue[lowestKey._index]
            lastPlace._index = impIndex
            #pop
            x = self._queue.pop()
            returnvalue = x._value
            returnkey = x._key
            x._wipe
            self._size -= 1
            return returnkey, returnvalue
    
    def length(self):
        return len(self._queue)
    
    def update_key(self, element, newKey):
        if element in self._queue:
            element._key = newKey
        else:
            print('Element not found')

    def get_key(self, element):
        if element in self._queue:
            return element._key
        else:
            return None
    
    def remove(self, element):
        if element._index == self._size:
            #pop
            x = self._queue.pop()
            self._size -= 1
            return x
        else:        
            lastPlace = self._queue[self._size]
            impIndex = element._index
            self._queue[element._index], self._queue[self._size] = self._queue[self._size], self._queue[element._index]
            lastPlace._index = impIndex
            #pop
            x = self._queue.pop()
            self._size -= 1
            return x

class APQBinaryHeap:
    """ Maintain an collection of items, popping by lowest key.

        This implementation maintains the collection using a binary heap.
        Uses an internally-defined class Element to store the items as a
        key (i.e. priority) and value (i.e. the actual item) pair.
        Use this class by typing PQBinaryHeap.Element() etc.
    """
    class Element:
        """ An element with a key and value. """
        
        """ A key, value and index. """
        def __init__(self, k, v, i):
            self._key = k
            self._value = v
            self._index = i

        def __eq__(self, other):
            return self._key == other._key

        def __lt__(self, other):
            return self._key < other._key

        def _wipe(self):
            self._key = None
            self._value = None
            self._index = None

    def __init__(self):
        """ Create a PQ with no elements. """

        # this is an array-based heap, so you need to create
        # an empty python list, and then maintain it
        # properly in the add and remove-min methods.
        self._heap = []
        self._size = 0
        
    def __str__(self):
        """ Return a breadth-first string of the values. """
        outstr = '['
        index = 0
        for elt in self._heap:
            outstr += str(index) \
                      + ':' + str(elt._value) \
                      + ':' + str(elt._key) + ','
            index += 1
        return outstr + ']'

    #
    # First, the four standard methods for the ADT

    def add(self, key, value):
        """ Add Element(key,value) to the heap. """
        e = APQBinaryHeap.Element(key, value, self._size)
        self._heap.append(e)
        self._upheap(self._size)
        self._size += 1
        return e

    def min(self):
        """ Return the min priority key,value. """
        if self._size:
            return self._heap[0]
        return None

    def remove_min(self):
        """ Remove and return the min priority key,value. """
        returnvalue = None
        returnkey = None
        if self._size > 0:
            returnkey = self._heap[0]._key
            returnvalue = self._heap[0]._value
            self._heap[0]._wipe()
            if self._size > 1: #if other items, restructure
                self._heap[0] = self._heap[-1]
                self._heap.pop()
                self._size -= 1
                self._downheap(0)
            else:
                self._heap.pop()
                self._size -= 1
        return returnkey, returnvalue

 
    def length(self):
        """ Return the number of items in the heap. """
        return self._size

    def update_key(self, element, newkey):
        if element in self._heap:
            pastkey = element._key
            element._key = newkey
            if newkey > pastkey:
                self._downheap(element._index)
            elif newkey < pastkey:
                self._upheap(element._index)

    def get_key(self, element):
        if element in self._heap:
            return element._key
        else:
            return None
        
    def remove(self, element):
        if self._size == 1:
            x = self._heap.pop()
            self._size -= 1
            return x
        else:
            lastplace = self._heap[-1]
            impIndex = element._index
            self._heap[element._index], self._heap[-1] = self._heap[-1], self._heap[element._index]
            lastplace._index = impIndex
            self._downheap(element._index)
            x = self._heap.pop()
            self._size -= 1
            return x




    def _left(self, posn):
        """ Return the index of the left child of elt at index posn. """
        return 1 + 2*posn

    def _right(self, posn):
        """ Return the index of the right child of elt at index posn. """
        return 2 + 2*posn

    def _parent(self, posn):
        """ Return the index of the parent of elt at index posn. """
        return (posn - 1)//2
    
    def _upheap(self, posn):
        """ Bubble the item in posn in the heap up to its correct place. """
        if posn > 0 and self._upswap(posn, self._parent(posn)):
            self._upheap(self._parent(posn))

    def _upswap(self, posn, parent):
        """ If heap elt at posn has lower key than parent, swap. """
        try:
            if parent == 0:
                self._heap[posn], self._heap[parent] = self._heap[parent], self._heap[posn]
                self._heap[posn]._index = posn
                self._heap[parent]._index = parent
                return True
            elif self._heap[posn] < self._heap[parent]:
                self._heap[posn], self._heap[parent] = self._heap[parent], self._heap[posn]
                self._heap[posn]._index = posn
                self._heap[parent]._index = parent
                return True
            return False
        except IndexError as e:
            print(self._size, posn, parent)

    def _downheap(self, posn):
        """ Bubble the item in posn in the heap down to its correct place. """
        #find minchild position
        #if minchild is in the heap
        #    if downswap with minchild is true
        #        downheap minchild
        minchild = self._left(posn)
        if minchild < self._size:
            if (minchild + 1 < self._size and
                self._heap[minchild]._key > self._heap[minchild + 1]._key):
                minchild +=1
            if self._downswap(posn, minchild):
                self._downheap(minchild)

    def _downswap(self, posn, child):
        """ If healp elt at posn has lower key than child, swap; else return False. """
        #Note: this could be merged with _upswap to provide a general
        #heapswap(first, second) method, which swaps if the element
        #first has lower key than the element second
        if self._heap[posn]._key > self._heap[child]._key:
            self._heap[posn], self._heap[child] = self._heap[child], self._heap[posn]
            self._heap[posn]._index = posn
            self._heap[child]._index = child
            return True
        return False

    def _printstructure(self):
        """ Print out the elements one to a line. """
        for elt in self._heap:
            if elt is not None:
                print('(', elt._key, ',', elt._value, ')')
            else:
                print('*')


if __name__ == '__main__':
    '''
    queue = APQ()
    a = queue.add(0, 'hey')
    b = queue.add(2, 'Hello')
    c = queue.add(1, 'Howdy')
    d = queue.add(3, 'howa re we') 
    e = queue.add(0, 'heyyyy')

    #print(queue.min())

    #print(queue.remove_min()._value)
    #print(queue.length())
    #print(queue.remove_min()._value)
    f = queue.add(0, 'who?')
    g = queue.add(1, 'fdsahk')
    h = queue.add(0, 'words')
    #print(queue.remove_min()._value)
    #print(queue.length())
    #print(queue.remove_min()._value)
    
    apq = [a,b,c,d,e,f,g]

    print(queue.min()._key)
    queue.update_key(apq[3], -1)
    print(queue.min()._key)
    print(queue.get_key(apq[3]))

    print(queue.remove(apq[3]))
    del apq[3]
    print(queue.remove(apq[5]))
    

    queue = APQBinaryHeap()
    a = queue.add(0, 'hey')
    b = queue.add(2, 'Hello')
    c = queue.add(1, 'Howdy')
    d = queue.add(3, 'howa re we') 
    e = queue.add(0, 'heyyyy')

    #print(queue.min())

    #print(queue.remove_min()._value)
    #print(queue.length())
    #print(queue.remove_min()._value)
    f = queue.add(0, 'who?')
    g = queue.add(1, 'fdsahk')
    h = queue.add(0, 'words')
    #print(queue.remove_min()._value)
    #print(queue.length())
    #print(queue.remove_min()._value)
    
    apq = [a,b,c,d,e,f,g]

    print(queue.min()._key)
    queue.update_key(apq[3], -1)
    print(queue.min()._key)
    print(queue.get_key(apq[3]))

    print(queue.remove(apq[3]))
    del apq[3]
    print(queue.remove(apq[5]))'
    '''

    queue = PQ()
    a = queue.add(0, 'hey')
    b = queue.add(2, 'Hello')
    c = queue.add(1, 'Howdy')
    d = queue.add(3, 'howa re we') 
    e = queue.add(0, 'heyyyy')
    f = queue.add(0, 'who?')
    g = queue.add(1, 'fdsahk')
    h = queue.add(0, 'words')

    print(queue.remove_min())
    print(queue.remove_min()) 
    print(queue.remove_min())
    print(queue.remove_min())
    print(queue.remove_min())

