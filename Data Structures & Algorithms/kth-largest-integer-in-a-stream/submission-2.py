import heapq
class KthLargest:


    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        self.heap = []

        for n in self.nums:
            heapq.heappush(self.heap, n)
            if len(self.heap) > self.k:
                heapq.heappop(self.heap)
        
    def add(self, val: int) -> int:
        # kth largest = min heap the size of len(nums) - k
        self.nums.append(val)
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]