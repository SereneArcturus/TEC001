import random
digitcode_3 = ""
for i in range(3):
    digitcode_3 += str(random.randint(0, 9))
digitcode_4 = ""
for i in range(4):
    digitcode_4 += str(random.randint(1, 6))
print("The 3-digit code randomly is:", digitcode_3)
print("The 4-digit code randomly is:", digitcode_4)
