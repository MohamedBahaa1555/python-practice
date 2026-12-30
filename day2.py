def top_words(text:str, n=3):

    top = {}

    text = text.lower()
    text = text.split()

    for i in text:
        if i in top:
            top[i] = top.get(i)+1

        else:
            top[i] = 1

    final = sorted(top.items(), key= lambda item : item[1], reverse=True)

    return final[0:n]
     



    

    











