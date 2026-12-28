def thanos(arr,len):
    temp = arr.copy()
    temp.sort()
    if temp != arr:
        t_left = arr[:len//2]
        t_right = arr[len//2:]
        len//=2
    else:
        return len

    return max(thanos(t_left,len),thanos(t_right,len))



arr = [7,6,5,4]
l = 4
print(thanos(arr,l))




