try :
    num1=int(input("Please enter a number ."))
    num2=int(input("Please enter a number ."))
 result = num1/num2
 print("Result is:",result)
 rint("Result is:",result)

 except ZeroDivisionError:
 print("Division by zero is not allowed.")
 except ValueError:
 print("Plase enter a numerical value.")
 except NameError as ex:
 print("The exception is ",ex)
except:
print("some error has occured")
finally:
print("I will excecute no matter what happens.")