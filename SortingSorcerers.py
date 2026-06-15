import time
import random
def mergesort(arr):
    if len(arr) <= 1:
        return arr
    mid= len(arr) // 2
    left = arr[:mid]
    right= arr[mid:]
    left= mergesort(left)
    right= mergesort(right)
    return merge(left, right)

def merge(left, right):
    result = []
    li, ri = 0, 0
    while li < len(left) and ri < len(right):
        if left[li] < right[ri]:
            result.append(left[li])
            li += 1
        else:
            result.append(right[ri])
            ri += 1
    
    result.extend(left[li:])
    result.extend(right[ri:])
    return result 

print("Welcome to magical sorting adventure")
time.sleep(1)
print("Once upon a time in the enchanted forest of numbers, chaos reigned")
time.sleep(1)
print("But fear not, brave adventurer!! You have been chosen to restore order and harmony.")
time.sleep(1)
print("Your quest begins with a mysterious list of numbers scattered around.")
time.sleep(1)
print("Only through the power of Merge Sort can you bring them into perfect sequence.")
time.sleep(1)
numbers= random.sample(range(1,50), 5)
print("Your mystical list of numbers is", numbers)
time.sleep(1)
print("Sorting in progress hold on tight")
time.sleep(1)
print("Let the magic begin")
time.sleep(1)
sortednumbers= mergesort(numbers)
print("Hooray the sorting puzzle is solved")
time.sleep(1)
print("Here is the sorted list", sortednumbers)