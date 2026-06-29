def is_palindrome(word):

  reversed_word = word[::-1]
  
  if word==reversed_word:
    print("palindrome")

  else:
    print("not a palindrome")


print(is_palindrome("madam"))
 

def palin(word):
  
  reversed_word = word[::-1]

  return word == reversed_word

print(palin("madam"))
