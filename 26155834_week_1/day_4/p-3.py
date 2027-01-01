sentence = "python is easy and python is powerful"

words = sentence.split()

counts = {}

for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

print("Word Counts:")

for word, count in counts.items():
    print(word, ":", count)
