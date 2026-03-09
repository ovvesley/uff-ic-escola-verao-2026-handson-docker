import heapq

data = [3, 1, 7, 2]

heapq.heapify_max(data)

heapq.heappush_max(data, 10)

print(heapq.heappop_max(data))