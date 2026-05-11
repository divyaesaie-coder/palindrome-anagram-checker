# Program to check palindrome, anagram, and character frequency

from collections import Counter

# ---------------- PALINDROME CHECK ----------------

word = input("Enter a word to check palindrome: ").lower()

reverse_word = word[::-1]

if reverse_word == word:
    print("The word is a palindrome.")
else:
    print("The word is not a palindrome.")

# ---------------- ANAGRAM CHECK ----------------

first_word = input("\nEnter first word for anagram check: ").lower()
second_word = input("Enter second word for anagram check: ").lower()

if sorted(first_word) == sorted(second_word):
    print("The words are anagrams.")
else:
    print("The words are not anagrams.")

# ---------------- CHARACTER FREQUENCY ----------------

text = input("\nEnter a word or sentence to count characters: ").lower()

frequency = Counter(text)

print("\nCharacter Frequency:")
print(frequency)
