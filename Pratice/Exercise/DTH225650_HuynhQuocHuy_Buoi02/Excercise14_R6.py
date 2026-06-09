def Del_Duplicates(d):
    listValue = list()
    dictResult = d.copy()
    for key in d:
        if d[key] in listValue:
            dictResult.pop(key)
        else:
            listValue.append(d[key])
    return dictResult
   
def main():
    student_data = {
                        'id1':{'name':['Sara'],
                               'class':['V'],
                               'subject_integeration':['english, math,science']
                              },
                        'id2':{'name':['David'],
                               'class':['V'],
                               'subject_integeration':['english, math,science']
                              },
                        'id3':{'name':['Sara'],
                               'class':['V'],
                               'subject_integeration':['english, math,science']
                              },
                        'id4':{'name':['Surya'],
                               'class':['V'],
                               'subject_integeration':['english, math,science']
                              },
                   }
    d_Result = Del_Duplicates(student_data)
    print(d_Result)
main()