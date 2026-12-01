import heapq
a=[5, 3, 8, 1, 9]
heapq.heapify(a)
print(a)
print(heapq.heappop(a))
print(a)
print(heapq.heappush(a, 4))
print(a)
max_heap = [-x for x in a]
heapq.heapify(max_heap)
print(max_heap[0])
min_heap = [x for x in a]
heapq.heapify(min_heap)
print(min_heap[0])