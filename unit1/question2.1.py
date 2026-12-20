# Text Forensics & Password Policy Auditor
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter candidate password: ")

# Word and sentence count
words = paragraph.split()
sentences = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

print("\n===== TEXT ANALYSIS REPORT =====")
print("Word Count:", len(words))
print("Sentence Count:", sentences)
print("Character Count:", len(paragraph))

# Character breakdown
upper = lower = digits = special = spaces = 0

for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
palindromes = []
for word in words:
    w = word.strip(".,!?;:").lower()
    if len(w) > 1 and w == w[::-1]:
        palindromes.append(w)

print("Palindrome Words:", palindromes)

# Reversed words
reversed_words = [word[::-1] for word in words]
print("Reversed Words:", reversed_words)

# Masked preview
masked = paragraph
for word in words:
    if "@" in word:
        parts = word.split("@")
        if len(parts) == 2 and parts[0]:
            hidden = parts[0][0] + "*" * (len(parts[0]) - 1)
            masked = masked.replace(word, hidden + "@" + parts[1])

print("Masked Preview:", masked)

# Password security check
print("\n===== PASSWORD SECURITY REPORT =====")

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and
    any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]

labels = [
    "Length >= 10",
    "Mixed case",
    "Contains digit",
    "Contains symbol",
    "No spaces"
]

score = 0
for i in range(5):
    if rules[i]:
        print(labels[i], ": Passed")
        score += 1
    else:
        print(labels[i], ": Failed")

print("Password Strength:", score, "/ 5")

if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")
