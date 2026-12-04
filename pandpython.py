# import pandas as pd
# data={
#     "name":["ravi","hemendra"],
#     "age":[23,21],
#     "marks":[23,56]
# }
# df=pd.DataFrame(data)
# print(df) 

# import pandas as pd

# data = {
#     "Name": [
#         "Ravi", "Priya", "Arun",
#         "Ravi", "KIRAN", "Meena"
#     ],
#     "Age": [20, 21, None, 20, 22, 21],
#     "Marks": [85, 90, 75, 85, None, 88],
#     "City": [
#         "Hyderabad", "Chennai", "Mumbai",
#         "Hyderabad", "HYDERABAD", "Chennai"
#     ]
# }

# df = pd.DataFrame(data)

# print("Original Dataset:")
# print(df)
# print("\nDataset Information:")
# print(df.info())

# print("\nDataset Shape:")
# print(df.shape)

# print("\nMissing Values:")
# print(df.isnull().sum())

# print("\nDuplicate Records:")
# print(df.duplicated().sum())
# dj=df.drop_duplicates()
# print(dj)
# df["Age"] = df["Age"].fillna(
#     df["Age"].median()
# )

# # df["Marks"] = df["Marks"].fillna(
# #     df["Marks"].mean()
# # )
# # df["Name"] = df["Name"].str.title()

# df["City"] = df["City"].str.title()

# # df["Result"] = df["Marks"].apply(
# #     lambda marks: "Pass" if marks >= 40 else "Fail"
# # )
# print("\nCleaned Dataset:")
# print(df)

# print("\nFinal Missing Values:")
# print(df.isnull().sum())
# # print(df)