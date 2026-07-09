"""
An e-commerce platform collects user ratings (1 to 5) for various categories of gadgets. You need to predict the rating User A would give to a product they have not rated yet using Item-Based Collaborative Filtering with Cosine Similarity.
Dataset:
User	Laptop	Smartphone	Tablet	Smartwatch	Headphones
User A	5	?	4	3	?
User B	4	3	5	3	2
User C	3	5	2	5	4
User D	5	4	4	4	3
User E	4	3	5	4	3
"""
import math

users = {
    "A": [5, None, 4, 3, None],
    "B": [4, 3, 5, 3, 2],
    "C": [3, 5, 2, 5, 4],
    "D": [5, 4, 4, 4, 3],
    "E": [4, 3, 5, 4, 3]
}

items = ["Laptop", "Smartphone", "Tablet", "Smartwatch", "Headphones"]

# -----------------------------
# Step 1: Build item vectors
# Each item becomes a vector of user ratings
# -----------------------------
def get_item_vector(item_index):
    vector = []
    for user in users:
        vector.append(users[user][item_index])
    return vector

# -----------------------------
# Step 2: Cosine Similarity
# -----------------------------
def cosine_similarity(v1, v2):
    dot = 0
    mag1 = 0
    mag2 = 0

    for i in range(len(v1)):
        if v1[i] is not None and v2[i] is not None:
            dot += v1[i] * v2[i]

        if v1[i] is not None:
            mag1 += v1[i] ** 2

        if v2[i] is not None:
            mag2 += v2[i] ** 2

    if mag1 == 0 or mag2 == 0:
        return 0

    return dot / math.sqrt(mag1 * mag2)

# -----------------------------
# Step 3: Predict rating
# -----------------------------
def predict(user_id, target_item_index):
    numerator = 0
    denominator = 0

    print("\nSimilarity with target item:", items[target_item_index], "\n")

    for i in range(len(items)):
        if i == target_item_index:
            continue

        sim = cosine_similarity(
            get_item_vector(target_item_index),
            get_item_vector(i)
        )

        print(items[i], "Similarity =", round(sim, 3))

        rating = users[user_id][i]

        if rating is not None:
            numerator += sim * rating
            denominator += abs(sim)

    if denominator == 0:
        return 0

    return numerator / denominator

# -----------------------------
# Step 4: Predictions for User A
# -----------------------------

print("PREDICTION FOR USER A")

smartphone_rating = predict("A", 1)   # Smartphone
headphones_rating = predict("A", 4)   # Headphones

print("\n----------------------------")
print("Predicted Smartphone Rating:", round(smartphone_rating, 2))
print("Predicted Headphones Rating:", round(headphones_rating, 2))
