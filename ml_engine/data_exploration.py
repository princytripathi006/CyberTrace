import pandas as pd
df = pd.read_csv("data/raw/advanced_cybersecurity_data.csv")
#print(df.head())
#print(df.shape)
#print(df.columns)
#print(df.info())
#print("Dataset dimensions:", df.shape)

#print("\nMissing values:")
#print(df.isnull().sum())

#print("\nDuplicate rows:")
#print(df.duplicated().sum())

#print("\nStatistical summary:")
#print(df.describe())

#print("\nAnomaly distribution:")
#print(df["Anomaly_Flag"].value_counts())
#print(df["Anomaly_Flag"].value_counts())
#print(df["Anomaly_Flag"].value_counts(normalize=True) * 100)
#print(df["Request_Type"].value_counts())
#print(df["Status_Code"].value_counts())
#print(pd.crosstab(df["Request_Type"], df["Status_Code"]))
#print(df["User_Agent"].value_counts())
#print(df["Location"].value_counts())
#north_korea_logs = df[df["Location"] == "North Korea"]

#print(north_korea_logs)
#print(north_korea_logs["Anomaly_Flag"].value_counts())
#print(north_korea_logs["Request_Type"].value_counts())
#print("IP address frequency:")
#print(north_korea_logs["IP_Address"].value_counts())

#print("\nTimestamps:")
#print(north_korea_logs["Timestamp"])
#print(north_korea_logs.groupby("Timestamp").size())
#print(north_korea_logs["Session_ID"].value_counts())
"""print(north_korea_logs[[
    "IP_Address",
    "Session_ID",
    "Request_Type",
    "Status_Code"
]])"""
print(df["Request_Type"].unique())
print(df["User_Agent"].unique())
print(df["Location"].unique())
