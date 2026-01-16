import random

def sortArray(nums: List[int]) -> List[int]:
    def quicksort(arr):
        if len(arr) < 2:
            return arr
        
        p = random.choice(arr)
        left = [i for i in arr if i < p]
        right = [i for i in arr if i > p]
        middle = [i for i in arr if i == p]

        return quicksort(left) + middle + quicksort(right)
    
    return quicksort(nums)
