
with open("one.txt" , "r") as f:
	data = f.read()
	print(data)
	#everyting in here, will work under f : 

with open("one.txt" , "w") as f:
	data = f.write("roshni")
	print(data)
