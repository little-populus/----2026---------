import pandas as pd
import os

df = pd.read_csv("scores.csv")

# 移除第一列
df = df.iloc[:, 1:]

# 仅保留报考专业码为 85404
df = df[df["报考专业码"] == 85404]

# 将缺考替换为 NaN 并转换为数字
df["口语成绩"] = df["口语成绩"].replace("缺考", pd.NA)
df["笔试成绩"] = df["笔试成绩"].replace("缺考", pd.NA)
df["面试成绩"] = df["面试成绩"].replace("缺考", pd.NA)
df["口语成绩"] = pd.to_numeric(df["口语成绩"], errors="coerce")
df["笔试成绩"] = pd.to_numeric(df["笔试成绩"], errors="coerce")
df["面试成绩"] = pd.to_numeric(df["面试成绩"], errors="coerce")

df.fillna(0, inplace=True)

# 过滤未达到及格线的行
df = df[(df["口语成绩"] >= 30) & (df["笔试成绩"] >= 60) & (df["面试成绩"] >= 60)]

# 重置索引并从1开始
df.reset_index(drop=True, inplace=True)
df.index = df.index + 1

# 写入 CSV（Windows 下避免空行）
if os.name == "nt":  # Windows
    df.to_csv("results.csv", index=True, encoding="utf-8-sig")
else:  # 其他系统
    df.to_csv("results.csv", index=True, encoding="utf-8")

# 查找本人排名
name = input("请输入本人姓名: ")
rank = df[df["考生姓名"] == name].index[0]
print(f"本人结果排名: {rank}")
df.iloc[:, 9:].describe()
