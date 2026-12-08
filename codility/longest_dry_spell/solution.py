def solution(A):
    max_gap = 0
    current_gap = 0
    in_gap = False
    for digit in A:
        if digit != 0:
            if in_gap:
                max_gap = max(max_gap, current_gap)
                current_gap = 0
            else:
                in_gap = True
        else:
            if in_gap:
                current_gap += 1
    return max_gap

arr = list(map(int, input().split()))
print(solution(arr))
