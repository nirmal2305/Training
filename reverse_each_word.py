def reverse_individual_words(sentence):
    
    words = sentence.split()
    
    reversed_words = [word[::-1] for word in words]
    
    return " ".join(reversed_words)

text = "Hello World"
result = reverse_individual_words(text)
print(f"Original: {text}")
print(f"Result:   {result}")