from collections import Counter

# =========================
# Training Data
# =========================
sentences = [
    "I like pizza",
    "I like pasta",
    "I like pizza",
    "You like pizza",
    "I like pizza with cheese",
    "I like pizza with olives",
    "You like pasta with sauce"
]

# =========================
# Build Trigram Model
# =========================
trigrams = Counter()

for s in sentences:
    words = s.split()
    for i in range(len(words) - 2):
        trigrams[(words[i], words[i+1], words[i+2])] += 1

print("===== Trigram Counts =====")
for k, v in trigrams.items():
    print(k, "->", v)

# =========================
# Trigram Prediction
# =========================
def predict_next(word1, word2):
    candidates = {
        w3: c for (w1, w2, w3), c in trigrams.items()
        if w1 == word1 and w2 == word2
    }

    if not candidates:
        return None

    return max(candidates, key=candidates.get)

print("\nPrediction after 'I like':", predict_next("I", "like"))
print("Prediction after 'pizza with':", predict_next("pizza", "with"))


if __name__ == "__main__":
    print("\nTrigram model ready.")
