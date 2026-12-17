
























# --------------------------------- file containing numbers seperated by commmas , print  count of even numbers  



# with split method checking only even numbers 

# count = 0
# with open("praactice.text" , "r") as f:
# 		data = f.read()
# 		print(data) 

# 		nums = data.split(",")
# 		for val in nums:
# 			if(int(val) % 2 == 0):
# 				count += 1

# print(count)



# with split method checking all numbers at once 

# count = 0
# with open("praactice.text" , "r") as f:
# 		data = f.read()
# 		print(data) 

# 		nums = data.split(",")
# 		for val in nums:
# 			if(int(val) % 2 == 0):
# 				print("even")
# 			else:
# 				print("odd")
# 				count += 1




# without split method using for loops 

# with open("praactice.text" , "r") as f:
# 		data = f.read()
# 		print(data)

# 		num = ""
# 		for i in range(len(data)):
# 			if(data[i] == ","):
# 				print(int(num)) 
# 				num = ""
# 			else:
# 				num += data[i]





# --------------------------------- finding word in x number of line 
#43
# def check_word():  #checking word in whole file 
# 	a = "way"
# 	with open("praactice.text" , "r" ) as f:
# 		data = f.read()
# 		if(a in data):
# 			print("found on line")
# 		else:
# 			print("not found")

# check_word()

# def check_line():    #checking in one line only 
# 	a = " way"
# 	data = True
# 	line_no = 1
# 	with open("praactice.text" , "r") as f:
# 		while data:
# 			data = f.readline()
# 			if(a in data):
# 				print(line_no)
# 				return
# 			line_no += 1

# 	return -1

# check_line()




# --------------making code in funcation 

# def check_for_word():
# 	a = "engineer"
# 	with open("praactice.text" , "r") as f:
# 		data = f.read()
# 		if(data.find(a) != -1):
# 			print("found")
# 		else:
# 			print("not found")

# check_for_word()








#find how many times there is engineer written 
# word = "engineer"
# with open("praactice.text" , "r") as f:
# 	data = f.read()
# 	new_data = data.count("engineer")
# 	print(new_data)



#--------------------  search for word enigineer in file 

#find how many times there is engineer written 
# word = "engineer"
# with open("praactice.text" , "r") as f:
# 	data = f.read()
# 	if(data.find(word) != -1):
# 	    print("found")
# 	else:
# 	  	print("not found")








#--------------------  replacing word engineer with ml enginner 

# with open("praactice.text" , "w") as f:
# 	data = f.write("I am engineer and roshni the engineer is on the way\nI am also engineer\nAnd great Enginenr")

# with open("praactice.text" , "r") as f:
# 	data = f.read()
# 	new_data = data.replace("engineer" , "ML enginner ")
# 	print(new_data)







#--------------------  replacing word engineer with ml enginner 
# all file data first get printed then its changes in file 

# with open("praactice.text" , "r") as f:
# 	data = f.read()
# 	print(data)

# with open("praactice.text" , "w+") as f:
# 	data = f.write("I am Engineer")
# 	print(data)





# --------------------making file and adding data in second method 

# with open("praactice.text" , "w") as f:
# 	f.write("I am Roshni, \nI am machine learning engineer \nI am 24")
# 	f.write("\nTo the moon and back i am Engineer here")






#-------------------making file + adding data first method
# f = open("practice.txt" , "w+")

# line1 = f.write("This is roshni, \nI am aspiring ml enginner , \ni am proud to be a ml enginner")







#------------------------------ deleting file
# f.close()
# import os 
# os.remove("practice.txt")