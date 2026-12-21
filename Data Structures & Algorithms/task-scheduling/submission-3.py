class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # we cna use a negative min heap to see which task should be used next
        # starting from the largest first
        # next we can use a queue to keep trakc of when a certain task can be used again
        # by keeping track of tiimeout
        tracker = deque()
        counts = Counter(tasks)
        # the actual tasks dont really matter so we dont need to keep them
        heap = [-x for val,x in counts.items()]
        heapq.heapify(heap)
        t = 1
        while heap or tracker:
            # print('heap:',heap,'tracker:',tracker,'t:',t)
            if tracker:
                if tracker[0][1] <= t: #cooldown down put back on heap
                    
                    task,time = tracker.popleft()
                    # print('task off queue:',task, 't=',t)
                    heapq.heappush(heap,task)
                    
            if heap: # if heap empty and tracker has values we jsut idle until cooldown
                task = heapq.heappop(heap)
                # print('popped off heap:',task, 't=',t)
                task += 1 # reducing number of task to be done i.e processing
                if task != 0:
                    # print('task added to queue:',task, 't=',t,'cooldown=',t+n+1)
                    tracker.append((task,t+n+1))
            # else:
                # print('idle t=',t)
            t += 1
            
        return t-1

        