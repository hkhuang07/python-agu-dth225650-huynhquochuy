filename = 'F:\Study\Programming_With_Python\Project_Learning\Example\Buoi05\test.txt'
try:
    myfile = open('filename',"r")
    a = myfile.read(33) #Read first 28 character 
    print('Content of first 33 character:\n',(a))
    b = myfile.read(35) #Read next 35 character 
    print('Content of next 35 character:\n',(b))
    c = myfile.read() #Read the final characters  
    print('Content of another characters:\n',(c))
    myfile.close()

except:
    print("There is no file named", filename)