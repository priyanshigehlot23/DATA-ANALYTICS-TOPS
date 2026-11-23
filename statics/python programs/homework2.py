"""multiplication table with conditions 
print only even products,skip product greater than 50  
if product divisible by 10 print special"""
num = int(input ("entr number:"))
for i in range(1,11):
    product=num*i
    if product>50:
        continue

        
    if product%2==0:
        if product%10==0:
            print(f"{num}x{i}={product}-special")
        else:
            print(f"{num}x{i}={product}")
        

 
 