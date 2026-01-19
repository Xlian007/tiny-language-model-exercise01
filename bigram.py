from collections import Counter

# =========================
# Training Data
# =========================
sentences = [
    "I like pizza",
    "I like pasta",
    "I like pizza",
    "You like pizza"
]

# =========================
# Build Bigram Model
# =========================
bigrams = Counter()

for s in sentences:
    words = s.split()
    for i in range(len(words) - 1):
        bigrams[(words[i], words[i+1])] += 1

print("Bigram counts:")
print(bigrams)

# =========================
# Predict Next Word
# =========================
def predict_next(previous_word):
    candidates = {w2: c for (w1, w2), c in bigrams.items() if w1 == previous_word}
    if not candidates:
        return None
    return max(candidates, key=candidates.get)

print("Next word after 'like':", predict_next("like"))

# =========================
# Zero Probability Problem
# =========================
def probability(prev, word):
    total = sum(c for (w1, w2), c in bigrams.items() if w1 == prev)
    count = bigrams.get((prev, word), 0)
    if total == 0:
        return 0
    return count / total

print("P(like -> sushi):", probability("like", "sushi"))

# =========================
# Add-One Smoothing
# =========================
vocab = set(word for s in sentences for word in s.split())

def smoothed_probability(prev, word):
    total = sum(c for (w1, w2), c in bigrams.items() if w1 == prev)
    return (bigrams.get((prev, word), 0) + 1) / (total + len(vocab))

print("Smoothed P(like -> sushi):", smoothed_probability("like", "sushi"))
print("Smoothed P(like -> pizza):", smoothed_probability("like", "pizza"))
