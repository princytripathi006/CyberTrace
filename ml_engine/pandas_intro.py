import pandas as pd

data = {
    "username": ["Alice", "Bob", "Charlie"],
    "failed_attempts": [2, 5, 15],
    "data_transferred": [100, 500, 2048]
}

df = pd.DataFrame(data)

print(df.info())