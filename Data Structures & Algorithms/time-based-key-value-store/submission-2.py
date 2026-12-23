class TimeMap:

    def __init__(self):
        self.Timemap={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.Timemap:
            self.Timemap[key]=[]
        tup=(timestamp,value)
        self.Timemap[key].append(tup)
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.Timemap:
            return ""
        x=self.Timemap[key]
        start=0
        end=len(x)-1
        ans=""
        while start <= end:
            mid = (start+end)//2
            if x[mid][0] <= timestamp:
                ans=x[mid][1]
                start=mid+1
            else:
                end = mid-1
        return ans
        
        
