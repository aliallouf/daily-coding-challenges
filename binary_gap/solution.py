def solution(N):
    binary = bin(N)[2:]
    binary_str = str(binary)
    max_gap = 0
    current_gap = 0
    is_gap = False
    for bit in binary_str:
        if bit == '1':
            if is_gap:
                max_gap = max(max_gap, current_gap)
                current_gap = 0
            else:
                is_gap = True
        else:
            if is_gap:
                current_gap += 1
    return max_gap

x = eval(input())
print(solution(x))
