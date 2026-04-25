def isPalindrome(x: int) -> bool:
    arr = [i for i in str(x)]
    l = 0
    r = len(arr)-1

    while l < r:
        if arr[l] != arr[r]:
            return False
        l += 1
        r -= 1
        
    return True