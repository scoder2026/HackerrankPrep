def isBalanced(s):
    pass


def findMedian(arr):
    arr.sort()
    mid = len(arr) // 2
    return arr[mid]


if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    print(findMedian(arr)) 