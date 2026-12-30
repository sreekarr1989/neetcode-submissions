class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-val for val in stones] #in python there is no maxheap, hence multiple numbers with -1 so that least number is dispplayed at the top
        heapq.heapify(stones) #builds heap in place, heapify returns none, so dont assign to a variable

        #iterate over stones and get top 2
        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)

            #if first and second stones are equal we dont need to push anything to heap, we just continue
            if second != first:
                heapq.heappush(stones, first - second)
            
        
        if len(stones) == 1:
            return abs(stones[0])
        else:
            return 0
        

        