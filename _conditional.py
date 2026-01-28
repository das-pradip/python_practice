a = (int(input("Enter your age: ")))
      
if a>=18: 
    print("You are eligible to vote.")

elif a<0:
    print("Invalid age entered.")   

elif a==0:
    print("Age cannot be zero.")    

else:
    print("You are not eligible to vote.")
    