f = open("one.txt" , "r")
data = f.read()

print(data)
print(type(data))
f.close()

# if file is on other folder have to poste its all path 
# # f = open("one.txt" , "r")

# f = open(r"C:\Users\Com Plus\Documents\one.txt", "w") 