
import random
def insertion_sort(array, n):
    for i in range(n):
        key = array[i]
        j = i - 1
        while j >= 0 and array[j] < key:
            array[j + 1] = array[j]
            j = j - 1
        array[j + 1] = key
    return array


if __name__ == "__main__":
    array = [random.randint(1,100) for i in range(100)]
    print(array)
    print(insertion_sort(array, len(array)))