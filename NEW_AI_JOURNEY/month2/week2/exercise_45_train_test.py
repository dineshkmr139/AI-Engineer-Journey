from sklearn.model_selection import train_test_split
import pandas as pd

data = {
    "ticket_id": range(1, 101),
    "resolution_time": [i % 10 + 1 for i in range(100)],
    "error_count": [i % 5 for i in range(100)],
    "priority": [i % 2 for i in range(100)]
}

df = pd.DataFrame(data)

X = df[["resolution_time","error_count"]]
y = df["priority"]

X_train, x_test, Y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

