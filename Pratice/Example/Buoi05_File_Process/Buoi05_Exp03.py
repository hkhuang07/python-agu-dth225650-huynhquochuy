import numpy as np
import pandas as pd
import openpyxl as op
#import mathplotlib.pyplot as ptl
#OPEN FILE TO WRITE AS BINARY RESULT
filename = 'F:\Study\Programming_With_Python\Project_Learning\Example\Buoi05\filecsv.csv'
try:
    #Open file to write:
    fo = open('filename','wb')
    print("File Name is: ",fo.name)
    print("File was close or not?", fo.closed)
    print("File Mode is :",fo.mode)
    #print("Softspace is: ",fo.softspace)
    fo.close()

except:
    print("There is not file named",filename)