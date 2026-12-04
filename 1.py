f = open("one.txt" , "r")


line1 = f.readline()
print(line1)

line2 = f.readline()
print(line2)


f.close()

# if file is on other folder have to poste its all path 
# # f = open("one.txt" , "r")

# f = open(r"C:\Users\Com Plus\Documents\one.txt", "w") 