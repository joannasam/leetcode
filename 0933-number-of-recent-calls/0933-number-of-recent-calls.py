from bisect import bisect_right
class RecentCounter:
    def __init__(self):
        self.counter = [] # initializing

    def ping(self, t: int) -> int:
        self.counter.append(t)
        if len(self.counter)==0:
            return null
        else:
            return len(self.counter) - bisect_right(self.counter, t - 3001)
        
        
# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)