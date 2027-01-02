import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Synthetic support tickets
data = {
    "ticket": ["T1", "T2", "T3", "T4", "T5", "T6"],
    "resolution_time": [5, 8, 45, 50, 10, 60],
    "error_count": [1, 2, 12, 15, 2, 18]
}

df = pd.DataFrame(data)

# Select features
X = df[["resolution_time", "error_count"]]

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create clustering model
model = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

# Assign clusters
df["cluster"] = model.fit_predict(X_scaled)

print(df)