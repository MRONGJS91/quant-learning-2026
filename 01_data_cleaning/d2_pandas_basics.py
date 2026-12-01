# 日期：2026-12-02
# 任务编号：D2
# 任务：DataFrame、loc/iloc、布尔筛选、描述统计
# 数据来源：自造示例数据（无外部数据）

import pandas as pd

# ---------- 1. 造一个 DataFrame ----------
df = pd.DataFrame({
    "code": ["000001"] * 3 + ["600000"] * 3 + ["000002"] * 3,
    "date": ["2026-12-01", "2026-12-02", "2026-12-03"] * 3,
    "close": [10.0, 10.2, 10.1, 8.5, 8.7, 8.6, 20.0, 19.5, 19.8],
    "volume": [1000, 1200, 900, 800, 1100, 950, 500, 600, 550],
    "industry": ["银行"] * 3 + ["银行"] * 3 + ["地产"] * 3,
})
df["date"] = pd.to_datetime(df["date"])

print("1. 数据长这样")
print(df.head())  #df.head() 看前 5 行
print("形状：", df.shape)  #df.shape 是 (9, 5)，
print(df.dtypes) #df.dtypes 能看到 date 已被转成日期类型

# ---------- 2. loc / iloc ----------

print("\n2. loc 与 iloc")
#打印单个元素
print("loc[1, 'close'] =", df.loc[1, "close"]) #loc[1, "close"] 按行标签和列名取
print("iloc[1, 2] =", df.iloc[1, 2]) #iloc[1, 2] 按行号和列号取
#打印多行多列
print("loc 取前 3 行的 code 和 close：")
print(df.loc[0:2, ["code", "close"]]) #包含第二行
print("iloc 取前 3 行前 3 列：")
print(df.iloc[0:3, 0:3]) #不包含第三行和第三列
   
# ---------- 3. 布尔筛选 ----------
print("\n3. 布尔筛选")
print("close > 10：")
print(df[df["close"] > 10]) #筛选出 close 列中大于 10 的行
print("volume > 900 且 industry == 银行：")
print(df[(df["volume"] > 900) & (df["industry"] == "银行")]) #筛选出 volume 列中大于 900 且 industry 列等于 "银行" 的行

# ---------- 4. 描述统计 ----------
print("\n4. 描述统计")
print(df["close"].describe()) ##describe() 可以快速查看数值列的描述统计信息
print("按行业分组：")
print(df.groupby("industry")["close"].agg(["mean", "max", "min"])) # 按行业分组，计算 close 列的均值、最大值和最小值

# ---------- 5. 自测 ----------
print("\n5. 自测")
#用 loc 取出第一行的 code 和 close
print("第一行的 code 和 close：")
print(df.loc[0, ["code", "close"]])
#筛选出 volume > 900 且 industry == ‘银行’ 的行
print("volume > 900 且 industry == '银行' 的行：")
print(df[(df["volume"] > 900) & (df["industry"] == "银行")])
#按 code 分组，死算每支股票 close 的均值
print("按 code 分组，计算每支股票 close 的均值：")
print(df.groupby("code")["close"].mean())