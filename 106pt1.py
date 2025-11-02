string = input("enter your number")
c = input("please enter your character")
i = 0 
count = 0
while(i< len(string)):
    if(string[i]==c):
     count = count + 1
    i=i + 1
print("the total number of times" , c ,"has ocurred = ", count)