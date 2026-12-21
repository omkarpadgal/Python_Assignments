import sys

a = int(input("enter a value : "))

print("data type of entered value is : ",type(a))
print("memory address of entered value is : ",id(a))
print("size of entered value in bytes is : ",sys.getsizeof(a))