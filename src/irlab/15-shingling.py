# Documents
D1 = "Data science is fascinating and growing rapidly"
D2 = "Data science is evolving and growing rapidly"

k = 3  # tri-grams

# Step 1: Tokenize manually
def tokenize(text):
    return text.split()

# Step 2: Generate k-shingles (tri-grams)
def get_shingles(words, k):
    shingles = []
    for i in range(len(words) - k + 1):
        shingle = words[i:i+k]
        shingles.append(" ".join(shingle))
    return shingles

# Step 3: Create shingle sets
words1 = tokenize(D1)
words2 = tokenize(D2)

shingles1 = get_shingles(words1, k)
shingles2 = get_shingles(words2, k)

set1 = set(shingles1)
set2 = set(shingles2)

# Step 4: Print shingles
print("Shingles of D1:")
for s in set1:
    print(s)

print("\nShingles of D2:")
for s in set2:
    print(s)

# Step 5: Jaccard Similarity
intersection = set1.intersection(set2)
union = set1.union(set2)

print("\nIntersection:", intersection)
print("Union:", union)

jaccard_similarity = len(intersection) / len(union)

print("\nJaccard Similarity =", jaccard_similarity)
