def encrypt(string, key):
    res = []
    string = string.split()

    for word in string:
        new_word = ""
        for letter in word:
            letter = ord(letter) - key
            letter = chr(letter)
            new_word += letter
        res.append(new_word)
    return " ".join(res)

string = "Uif rvjdl cspxo gpy kvnqt pwfs uif mbaz eph"
key = 1
print(encrypt(string, key))