def topKFrequent(nums: List[int], k: int) -> List[int]:
    hM = {}
    arr = []

    for i in nums:
        if i not in hM:
            hM[i] = 1
        else:
            hM[i] += 1
    
    hm_sorted = sorted(hM.items(), key=lambda x: x[1], reverse=True)

    for i in range(0, k):
        arr.append(hm_sorted[i][0])
    
    return arr