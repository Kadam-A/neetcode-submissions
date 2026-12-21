class LRUCache:

    # ill use linked list to keep track of most recently used key and another for least
    # recently used, this way as we remove element the pointer can adjust accordingly

    # to keep track of all the items in the cache ill use a mhashmap

    # the hasmmap will hold the actual nodes of the linked list


    class Node:
        def __init__(self,key:int, val: int, prev=None,nxt=None):
            self.key = key
            self.val = val
            self.nxt = nxt
            self.prev = prev

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.LRU = None
        self.MRU = None
        

    def get(self, key: int) -> int:
        if not key in self.cache:
            return -1
        # remove then reinsrt into cache
        val = self.cache[key].val
        self.remove(key)
        self.insert(key,val)
        return val

    def remove(self, key:int):
        # remove from the cache hashmap
        curr = self.cache[key]
        del self.cache[key]
        # sort out the linkedlist
        if len(self.cache) == 0:
            self.LRU = self.MRU = None
        else:
            if self.LRU.key == curr.key:
                self.LRU = self.LRU.nxt
                self.LRU.prev = None
            elif self.MRU.key == curr.key:
                self.MRU = curr.prev
                curr.prev.nxt = None
            else:
                nextt = curr.nxt
                prev = curr.prev
                prev.nxt = nextt
                nextt.prev = prev


    def insert(self, key: int, value: int):
        # create key value put into cache
        self.cache[key] = self.Node(key,value)
        curr = self.cache[key]
        if len(self.cache) == 1: # empty cache case
            self.LRU = curr
            self.MRU = curr
        else:
            self.MRU.nxt = curr
            curr.prev = self.MRU
            self.MRU = self.MRU.nxt

    def put(self, key: int, value: int) -> None:
        
        # if already in cache remove then insert
        # else just insert



        if key in self.cache:
            self.remove(key)


        if len(self.cache) == self.capacity:
            # must remove LRU node
            self.remove(self.LRU.key)
            
        self.insert(key,value)
        
        
        
        

        
