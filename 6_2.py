def main():

    n = int(input())

    numbers = []
    for _ in range(n):
        numbers.append(int(input()))
    
    total_time = 0

    while len(numbers) > 1:

        min1 = min(numbers)
        numbers.remove(min1)
        
        min2 = min(numbers)
        numbers.remove(min2)
        
        current_sum = min1 + min2
        total_time += current_sum
        
        numbers.append(current_sum)
    
    print(total_time)

# Данную задачу можно было реализовать через import heapq, который бы упростил данный алгоритм.