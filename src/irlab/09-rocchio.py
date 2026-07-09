data = {
    "China": [(0.8, 0.1), (0.7, 0.2)],
    "UK": [(0.2, 0.7), (0.3, 0.8)],
    "Kenya": [(0.1, 0.4), (0.2, 0.5)]
}

# Step 1: Compute centroids
centroids = {}

for cls in data:
    sum_x = 0
    sum_y = 0
    n = len(data[cls])
    
    for vec in data[cls]:
        sum_x += vec[0]
        sum_y += vec[1]
    
    centroids[cls] = (sum_x / n, sum_y / n)

# Step 2: Distance function (Euclidean)
def distance(v1, v2):
    return ((v1[0] - v2[0])**2 + (v1[1] - v2[1])**2) ** 0.5

# New document
doc7 = (0.3, 0.6)

# Step 3: Find closest class
min_dist = float('inf')
predicted_class = None

for cls in centroids:
    dist = distance(doc7, centroids[cls])
    print(f"Distance to {cls}: {dist:.4f}")
    
    if dist < min_dist:
        min_dist = dist
        predicted_class = cls

print("\nPredicted Class for Doc7:", predicted_class)