#ask user to write  a sentence
sentence= input("write a sentence:")

#replce all spaces with an underscoreusing  replace
new_sentence= sentence.replace(" ","_")

#print the new and old sentences
print(f"Before Changes: {sentence}")
print(f"After Changes: {new_sentence}")