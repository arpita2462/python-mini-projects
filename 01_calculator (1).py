a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))

print("Enter the operation you want to perform:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")
print("6. Exponentiation")
print("7. Floor Division")

choice=int(input("Enter your choice (1/2/3/4/5/6/7):"))

if choice==1:
    print("Addition of two numbers is = ",a+b)
elif choice==2:
    print("Subtraction of two numbers is = ",a-b)    
elif choice==3:
    print("a*b = ",a*b)    
elif choice==4:
    print(" a/b = ",a/b)    
elif choice==5:
    print(" remainder when a/b = ",a%b)    
elif choice==6:
    print(" a**b = ",a**b)    
elif choice==7:
    print("integer quotient if a/b is = ",a//b)   
else:
    print("Invalid Choice!")
    print("Please enter a choice from 1 to 7") 