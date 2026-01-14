import time

def bubble_sort(data):
    n = len(data)
    for i in range(n):
        for j in range(0, n-i-1):
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]
    return data

def selection_sort(data):
    n = len(data)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if data[j] < data[min_idx]:
                min_idx = j
        data[i], data[min_idx] = data[min_idx], data[i]
    return data

def insertion_sort(data):
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and key < data[j]:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data

def sort_and_measure(data, method):
    start_time = time.time()
    sorted_data = method(data[:])  # Copy data to avoid in-place modification
    end_time = time.time()
    return sorted_data, end_time - start_time

# Input dari user
data = input("Masukkan data (pisahkan dengan koma): ").split(',')
data = [item.strip() for item in data]

# Memeriksa apakah semua elemen numerik atau string
if all(item.replace('.', '', 1).isdigit() for item in data):
    data = [float(item) for item in data]

print("\nData asli:", data)

# Bubble Sort
sorted_bubble, time_bubble = sort_and_measure(data, bubble_sort)
print(f"\nBubble Sort: {sorted_bubble} (Waktu: {time_bubble:.6f} detik)")

# Selection Sort
sorted_selection, time_selection = sort_and_measure(data, selection_sort)
print(f"Selection Sort: {sorted_selection} (Waktu: {time_selection:.6f} detik)")

# Insertion Sort
sorted_insertion, time_insertion = sort_and_measure(data, insertion_sort)
print(f"Insertion Sort: {sorted_insertion} (Waktu: {time_insertion:.6f} detik)")
