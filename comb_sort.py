def comb_sort(arr):
    n = len(arr)
    gap = n
    shrink = 1.3
    swapped = True

    while gap > 1 or swapped:
        # Update gap
        gap = int(gap / shrink)
        if gap < 1:
            gap = 1

        swapped = False
        # Compare elements 'gap' apart
        for i in range(n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True

    return arr

# Example usage
data = [8, 4, 1, 56, 3, -44, 23, -6, 28, 0]
print("Before sorting:", data)

sorted_data = comb_sort(data.copy())  # use copy to keep original unchanged
print("After comb sort:", sorted_data)