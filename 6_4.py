import heapq

def sliding_window_maximum(arr, k):
    if not arr or k == 0:
        return []
    
    n = len(arr)
    heap = []
    result = []
    
    for i in range(n):
        heapq.heappush(heap, (-arr[i], i))

        while heap and heap[0][1] < i - k + 1:
            heapq.heappop(heap)

        if i >= k - 1:
            result.append(-heap[0][0])
    
    return result


def main():
    n = int(input())
    arr = []
    
    for _ in range(n):
        arr.append(int(input()))
    
    k = int(input())
    
    result = sliding_window_maximum(arr, k)

    print(' '.join(map(str, result)))