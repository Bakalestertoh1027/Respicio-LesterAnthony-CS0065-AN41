from textblob import TextBlob

positive_count = 0
neutral_count = 0
negative_count = 0

for i in range(1, 11):
    sentence = input(f"Enter sentence {i}: ")
    s = TextBlob(sentence)
    p = s.sentiment.polarity

    if p < 0:
        print("Negative")
        negative_count += 1
    elif p == 0:
        print("Neutral")
        neutral_count += 1
    elif p > 0 and p <= 1:
        print("Positive")
        positive_count += 1

print("\nSentiment Analysis Summary")
print(f"Positive: {positive_count}")
print(f"Neutral: {neutral_count}")
print(f"Negative: {negative_count}")