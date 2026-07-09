"""
A music store maintains a catalog of songs, where each song is described using the following features: Genre, Artist Popularity, Release Year, and Tempo. These features are represented numerically. You want to recommend a song to a user based on their preferred song using Content-Based Filtering with Cosine Similarity.
Dataset:
Song	Genre	Artist Popularity	Release Year	Tempo
Song A	1.0	0.8	0.5	0.7
Song B	0.9	0.7	0.6	0.6
Song C	0.8	0.6	0.7	0.8
Song D	0.7	0.9	0.4	0.9
Song E	0.6	0.5	0.8	0.5
The features are normalized to fall between 0 and 1.
User's preferred song is Song A, and you need to recommend the most similar song to Song A based on its content.
"""
import math

songs = {
    "Song A": [1.0, 0.8, 0.5, 0.7],
    "Song B": [0.9, 0.7, 0.6, 0.6],
    "Song C": [0.8, 0.6, 0.7, 0.8],
    "Song D": [0.7, 0.9, 0.4, 0.9],
    "Song E": [0.6, 0.5, 0.8, 0.5]
}

# User preferred song
target_song = "Song A"

# -----------------------------
# Step 1: Cosine Similarity
# -----------------------------
def cosine_similarity(v1, v2):
    dot = 0
    mag1 = 0
    mag2 = 0

    for i in range(len(v1)):
        dot += v1[i] * v2[i]
        mag1 += v1[i] ** 2
        mag2 += v2[i] ** 2

    if mag1 == 0 or mag2 == 0:
        return 0

    return dot / (math.sqrt(mag1) * math.sqrt(mag2))

# -----------------------------
# Step 2: Compare target song with all songs
# -----------------------------
target_vector = songs[target_song]

similarities = []

print("Similarity with", target_song, ":\n")

for song in songs:
    if song != target_song:
        sim = cosine_similarity(target_vector, songs[song])
        similarities.append((song, sim))
        print(song, "->", round(sim, 4))

# -----------------------------
# Step 3: Find most similar song
# -----------------------------
most_similar_song = max(similarities, key=lambda x: x[1])


print("\n-----------------------------")
print("Recommended Song for User:")
print("Song:", most_similar_song[0])
print("Similarity Score:", round(most_similar_song[1], 4))
