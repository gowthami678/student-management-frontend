def xor(x, y):
    ans = ""
    for i in range(1, len(y)):
        if x[i] == y[i]:
            ans += '0'
        else:
            ans += '1'
    return ans


def divide(dividend, divisor):
    a = len(divisor)
    temp = dividend[0:a]

    while a < len(dividend):
        if temp[0] == '1':
            temp = xor(divisor, temp) + dividend[a]
        else:
            temp = xor('0' * a, temp) + dividend[a]

        a += 1

    if temp[0] == '1':
        temp = xor(divisor, temp)
    else:
        temp = xor('0' * a, temp)

    return temp


# Predefined CRC keys
keys = ['1100000001111', '11000000000000101', '10001000000100001']

print("Choose the CRC")
print("1. CRC - 12")
print("2. CRC - 16")
print("3. CRC - CCITT")

n = int(input("Enter your choice (1/2/3): "))

send = input("Enter the binary data bits (0's and 1's) to be sent from the sender: ")
rec = input("Enter the binary data bits (0's and 1's) received at the receiver side: ")

key = keys[n - 1]

# Encoding (Sender Side)
length = len(key)
send1 = send + '0' * (length - 1)

rem = divide(send1, key)

print("\n--- Sender Side ---")
print("Dataword: ", send)
print("Divisor (Key): ", key)
print("Remainder: ", rem)
print("Transmitted Frame: ", send + rem)

# Decoding (Receiver Side)
ans = divide(rec, key)

print("\n--- Receiver Side ---")
print("Received Frame: ", rec)

if ans == '0' * (len(key) - 1):
    print("No Error Detected")
else:
    print("Frame Error Detected")