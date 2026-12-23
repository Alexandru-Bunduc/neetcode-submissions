class TimeMap:

    def __init__(self):
        self.maps={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.maps:
         self.maps[key] = []
        self.maps[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.maps:
            return ""
        else:
            values = self.maps[key]
            left, right = 0, len(values) - 1
            res = ""
            while left<=right:
               mid=(left+right)//2
               if values[mid][1]==timestamp:
                res=values[mid][0]
                return res
               elif values[mid][1]>timestamp:
                right=mid-1
               else:
                left=mid+1
                res = values[mid][0]
        return res


        
