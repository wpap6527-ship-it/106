number = int(input("enter your number"))
t =number
numlen = 0
while t >0 :
    numlen = numlen + 1
    t = int(t/10)
if numlen>=4:
    numlen = int(numlen/2)
    chk = 0
    while number>0:
      rem= number%10
      if chk == numlen :
         mid1 = rem

      elif chk == (numlen-1):
         mid2 = rem
      number  = int(number/10)
      chk = chk +1
    prod = mid1 + mid2

    print(prod)
                 