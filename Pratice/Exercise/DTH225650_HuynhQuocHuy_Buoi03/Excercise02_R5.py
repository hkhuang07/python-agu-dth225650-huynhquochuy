def Duplicates_Dictionary(d):
    listValue = list()
    dictionnaryResult = d.copy()
    for key in d:
        if d[key] in listValue:
            dictionnaryResult.pop(key)
        else:
            listValue.append(d[key])
    return dictionnaryResult


def main():
    student_data = {'id1': 
                        {'name': ['Sara'], 
                            'class': ['V'], 
                            'subject_integration': ['english, math, science']
                        },
                        'id2': 
                        {'name': ['David'], 
                            'class': ['V'], 
                            'subject_integration': ['english, math, science']
                        },
                        'id3': 
                            {'name': ['Sara'], 
                            'class': ['V'], 
                            'subject_integration': ['english, math, science']
                        },
                        'id4': 
                        {'name': ['Surya'], 
                            'class': ['V'], 
                            'subject_integration': ['english, math, science']
                        },
                    }
    newData = Duplicates_Dictionary(student_data)
    print(newData)
main()