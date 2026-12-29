class TimeMap:

    def __init__(self):
        self.name_index = {}
        self.values = []
        self.times = []

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.name_index.keys():
            index = self.name_index[key]
        else:
            index = len(self.values)
            self.name_index[key] = index
            self.values.append([])
            self.times.append([])
        
        self.values[index].append(value)
        self.times[index].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.name_index.keys():
            return ""
        
        index = self.name_index[key]

        l, r = 0, len(self.times[index]) - 1

        while l <= r:
            m = l + (r - l) // 2
            if self.times[index][m] <= timestamp:
                l = m + 1
            else:
                r = m - 1

        return self.values[index][r] if r >= 0 else ""