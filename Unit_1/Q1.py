# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re
import string

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
reversed_words = [w[::-1] for w in words]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper, "Lowercase:", lower, "Digits:", digits)
print("Special symbols:", special, "Spaces:", spaces)
print("Palindrome words:", palindrome_words or "None")
print("Reversed words:", reversed_words)
print("Masked preview:", paragraph[:3] + "*" * max(0, len(paragraph)-6) + paragraph[-3:] if len(paragraph) > 6 else "*" * len(paragraph))

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    not any(c.isspace() for c in password)
]
print("\n--- PASSWORD AUDIT ---")
labels = ["At least 10 characters", "Mixed uppercase and lowercase", "Contains a digit",
          "Contains a symbol", "Contains no spaces"]
for label, passed in zip(labels, rules):
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
score = sum(rules)
print(f"Password strength: {score}/5")
