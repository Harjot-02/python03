a=(input("Enter first string"))
b=(input("Enter second string"))   
print(id(a))
print(id(b))
print(a is b)
if(id(a)==id(b)):
   print("both are equal")
else:
   print("not equal") 