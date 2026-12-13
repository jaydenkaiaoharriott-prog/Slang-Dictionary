meme_dict = {
            "CRINGE": "Something exceptionally weird or embarrassing",
            "LOL": "A common response to something funny ",
            "IDK": "I don't know",
            "IDC": "I don't care",
            "YO": "Slash term for saying hi."
            }

word = input("What slang term do you want to know the definition of")

if word.upper() in meme_dict:
    print(meme_dict[word.upper()])
else:
    print("I don't know what that means, sorry :(")
