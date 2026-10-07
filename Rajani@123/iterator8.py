# 8. Create an iterator that yields words from a sentence one by one.

def word(sentance):
    words = sentance.split(" ")
    for word in words:
        yield word


sentance = "Create an iterator that yields words from a sentence one by one"
for word in word(sentance):
    print(word)
