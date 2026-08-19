def match_words(words):
    ctr= 0
    lst= []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)
    print("List of words and they satisfy both the condidtions",lst)
    return ctr
count = match_words(["five", "four", "three", "ohio", "sus"]) 
print("Count value", count)


    
