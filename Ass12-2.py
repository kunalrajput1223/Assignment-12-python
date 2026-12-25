def DisplayFactors(No):
    for i in range(1, No + 1):
        if No % i == 0:
            print(i, end=" ")

DisplayFactors(12)