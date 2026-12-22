def match_words(words):
    ctr=0
    list1=[]
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            ctr+=1
            list1.append(word)
    print("The number of words that have the same first and last letters are:",list1)
    return ctr
count=match_words(['abc','xyz','aba','1221'])
print("The number of words that have the same first and last letters are:",count) 