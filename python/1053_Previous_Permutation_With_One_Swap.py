class Solution:
    def prevPermOpt1(self, arr: list[int]) -> list[int]:
        n = len(arr)
        pos = n - 2

        while pos >= 0 and arr[pos] <= arr[pos+1]:
            pos -= 1

        if pos < 0:
            return arr
        
        swap_index = n - 1

        while arr[swap_index] >= arr[pos] or arr[swap_index] == arr[swap_index-1]:
            swap_index -= 1
        
        arr[pos], arr[swap_index] = arr[swap_index], arr[pos]

        return arr
