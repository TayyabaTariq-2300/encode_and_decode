
#exercise:
word = input("Enter a word: ")
#encode
code_word = ""
decoded_word = ""
if len(word) >=3:
    b = word[1:] + word[0]
    print(b)
    random = input("Enter 3 random characters: ")
    code_word = random + b + random
    print("code word:",code_word)
elif 0<= len(word) <3:
    code_word = word[1] + word[0]
    print("code word:",code_word)

#decode:
if 0<= len(word) <3:
    decoded_word = code_word[0] + code_word[1]
    print("Decode word:", decoded_word)
else:
    random = code_word[3:-3]
    decoded_word = random[-1] + random[0:-1]
    print("Decode word:",decoded_word)