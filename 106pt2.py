l = int(input("enter a lower number"))
u = int(input("enter a upper number"))
print("prime number between lower and upper are :")
for num in range (l, u + 1):
     if num > 1 :
        for i in range (2, num):
            if (num % i)==0:
                break
        else:
            print(num)