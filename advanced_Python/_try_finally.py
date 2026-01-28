def main():
    try:
        a = int(input("Enter a number: "))
        print(a)
        return
    except Exception as e:
        print("Value Error occurred:", e)
        return
    finally:  
        print("Hey I am inside of finally")   # finally block always executes irrespective of exception or no exception and return or no return and its have to be inside function 

main() # finally block always executes