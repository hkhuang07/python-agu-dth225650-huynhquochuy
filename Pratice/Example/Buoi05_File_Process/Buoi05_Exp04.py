import numpy as np
import pandas as pd
import openpyxl as op
#import mathplotlib.pyplot as ptl
#
filename = 'F:\Study\Programming_With_Python\Project_Learning\Example\Buoi05\test.txt'
try:
    myfile = open('filename', 'w')
    myfile.write("My first file written from Python\n")
    myfile.write("=================================\n")
    myfile.write("Hello World\n")
    myfile.write("=================================")
    myfile.close()

    myfile = open('filename','r')
    content = myfile.read()
    print(content)
    myfile.close()

    f = open('filename','r')
    xs = f.readlines()
    print("Number of Lines: ",len(xs))
    for row in range (1,10):
        print(xs[row])
    myfile.close()

except:
    print("There is no file named", filename)