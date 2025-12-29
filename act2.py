list=["aba","baa","cda","bdb"]
count=0
for words in list:
    if len(words)>=2 and words[0]==words[-1]:
         count=count+1
    print("matching word counts are",count)

