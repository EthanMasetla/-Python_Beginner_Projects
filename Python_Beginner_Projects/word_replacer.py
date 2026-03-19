#ask user to enter a sentence which has do in it
sentence=input("Write any sentence which has the word dog in it:")
print("")
#replace the word dog with madara
new_sentence=sentence.replace("dog","madara").replace("Dog","madara").replace("DOG","madara")

#print the new sentence
print(f"before change: {sentence}")
print(f"after change: {new_sentence}")