import csv
def decimalToBinary(n):
    if n < 0:
        n = (1 << 8) + n  
    return format(n & ((1 << 8) - 1), '0{}b'.format(8))

def exactMultiplier(x,n):
    return x * n

def approximateMultiplier(n,x,m):
    MSO = (int(n,2)).bit_length() - 1
    # print("n:", n)
    if MSO == -1:
        return 0
    approxDum = list(n)
    if MSO == 0:
        for i in range(len(approxDum)):
            if(i==len(approxDum)-1):
                approxDum[i] = '1'
            else:
                approxDum[i] = approxDum[i+1]
        MSO = MSO + 1
    MSOList = len(n) - (MSO + 1) 
    approxDum[MSOList+1] = '0'
    k = m-2
    for i in range(MSOList+2,len(n)):
        if(k<=0):
            # print(i)
            approxDum[i] = '1'
            for j in range(i+1,len(n)):
                approxDum[j] = '0'
            break
        while(k!=0):
            approxDum[i] = '1'
            k = k-1
            i = i+1
            if(i>=len(n)):
                break
        if(i>=len(n)):
            break
    if MSO == 0 or MSO == 1:
        for i in range(len(approxDum)):
            if(i==len(approxDum)-1):
                approxDum[i] = '1'
            else:
                approxDum[i] = approxDum[i+1]
    approxDum = "".join(approxDum)
    # print("approxDum:", approxDum)
    resultApprox = 0
    bitpos = 0
    temp = int(approxDum, 2)
    # print("temp:", temp)
    while temp > 0:
        if temp & 1:             # if LSB is 1
            resultApprox += (x << bitpos)
        temp >>= 1               # move to next bit
        bitpos += 1
    return resultApprox
def multiply(x,n,k,m):
    multiplicand = x
    multiplier = n
    sign_multiplicand = -1 if multiplicand < 0 else 1
    sign_multiplier = -1 if multiplier < 0 else 1

    magMultiplicand = abs(multiplicand)
    magMultiplier = abs(multiplier)

    magMultiplierBin = decimalToBinary(magMultiplier)

    exactPartMultiplier = magMultiplierBin[:8-k]
    approxPartMultiplier = magMultiplierBin[8-k:]

    exactResultPartial = exactMultiplier(int(exactPartMultiplier, 2), magMultiplicand)
    exactResult = exactResultPartial << k

    approxResult = approximateMultiplier(approxPartMultiplier, magMultiplicand,m)
    
    finalResult = exactResult + approxResult
    if (sign_multiplicand * sign_multiplier) == -1:
        finalResult = -finalResult
    return finalResult

# x = int(input("Enter first number: "))
# n = int(input("Enter second number: "))
# k = int(input("Enter k value: "))
# m = int(input("Enter m value: "))

with open("results.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    # Write header
    writer.writerow(["x", "n", "approx_result", "correct_result"])

    for x in range(-128, 128):
        for n in range(-128, 128):
            approx = multiply(x, n, 4, 2)   # your function result
            correct = x * n                 # ground truth
            writer.writerow([x, n, approx, correct])

print("✅ Results written to results.csv")
# for i in range(16,32):
#     multiply(1, i, 4, 2)

# # print(multiply(1, 25, 4, 2))