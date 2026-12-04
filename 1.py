f = open("one.txt" , "r")

# reading data 
# now DATA IS READED AT ONE TIME  , OTHER LINES WILL BE IGNORED 

data = f.read()
print(data)


# IGNORED 

#again realing dat 
line1 = f.readline()
print(line1)
line2 = f.readline()
print(line2)
f.close()

