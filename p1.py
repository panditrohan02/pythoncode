a="madam"
if a==a[::-1]:
   print(a,"its palandrom")
else:  print(a,"its not palandrom")



# Take input from user
num = int(input("Enter a number between -21 and +21: "))

# Check range
if num < -21 or num > 21:
    print("Invalid input! Please enter a number between -21 and +21.")
else:
    positive_basket = []
    negative_basket = []

    if num > 0:
        positive_basket.append(num)
    elif num < 0:
        negative_basket.append(num)
    else:
        print("0 is neither positive nor negative.")

    print("Positive Basket:", positive_basket)
    print("Negative Basket:", negative_basket)

a= list(range(-21,22))

pos=[]
neg=[]
zero=[]

for i in a:
    if i>0:
       pos.append(i)

    elif i<0:
       neg.append(i)
    else :
       zero.append(i)
print("+ve",pos)

print("-ve",neg)

print("zero",zero)
