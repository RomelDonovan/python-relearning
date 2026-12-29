sentence = input("Enter a sentence and I'll show you the top three most common words\n")
words = sentence.split()
word_counts = {}

for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

sorted_words = sorted(word_counts, key=word_counts.get, reverse=True)

for word in sorted_words[:3]:
    print(f"{word} appears {word_counts[word]} times")