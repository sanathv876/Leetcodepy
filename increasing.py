def maxincreasing(arr):
    p1 = 0
    solutions = []
    while p1  < len(arr):
        t_p1 = p1
        curr_sol = [arr[p1]]
        p2 = p1+1
        while p2 < len(arr):
            if arr[p2] > arr[t_p1]:
                curr_sol.append(arr[p2])
                t_p1=p2
            p2+=1
        solutions.append(curr_sol)
        p1+=1


    max_arr = get_greatest_length(solutions)
    return max_arr


def get_greatest_length(arr):
    max_len = len(arr[0])
    max_arr = arr[0]
    for a in arr:
        if len(a) > max_len:
            max_len = len(a)
            max_arr = a

    return max_arr










arr = [7,3,5,3,6,2,9,8]
print(maxincreasing(arr))