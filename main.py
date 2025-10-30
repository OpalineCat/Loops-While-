num = int(input("Enter the value of terms"))

sum = 0
i = 1

while i <= num :
    sum = sum + i
    i = i + 1

print(" \n sum =" , sum)




#Never ending


i = 0
while i<=0:
    print("I am very nice")
    i = i + 1




# Amstrong Number


num = int(input("Enter a number of three digits or less"))
sum = 0

temp = num
while temp > 0 :
    digit = temp % 10
    sum += digit ** 3
    temp //= 10

if (num == sum):
    print(num , "is an amstrong number")
else:
    print(num , "is not an amstrong number")