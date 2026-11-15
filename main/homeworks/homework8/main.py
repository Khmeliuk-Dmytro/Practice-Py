arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current_max = global_max = arr[0]
start = end = temp_start = 0

for i in range(1, len(arr)):
    if arr[i] > current_max + arr[i]:
        current_max = arr[i]
        temp_start = i
    else:
        current_max += arr[i]

    if current_max > global_max:
        global_max = current_max
        start = temp_start
        end = i

subarray = arr[start:end + 1]

print(f"Максимальна сума підмасиву {subarray}: {global_max}")
