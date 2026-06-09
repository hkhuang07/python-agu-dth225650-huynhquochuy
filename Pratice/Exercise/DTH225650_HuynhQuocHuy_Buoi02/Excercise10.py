def match_words(words):
    ctr = 0
    for word in words:
        if(len(word)>1 and word[0] == word[-1]):
            ctr+=1
    return ctr

def main():
    print(match_words(['abc','xyz','aba','1221',]))
main()