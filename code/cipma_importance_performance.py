import pandas as pd

df = pd.read_csv("../data/survey_clean_n328.csv")   # cột: PE, EE, SI, FC, HM, HB, TR, BI, UB (thang 1-5)

# Tác động tổng CHUẨN HÓA lên BI, lấy từ SmartPLS (Total effects)
total_std = {"PE":0.331,"EE":0.214,"SI":-0.031,"FC":0.062,
             "HM":0.080,"HB":0.233,"TR":0.079}

rows = []
for x, b in total_std.items():
    imp  = b * df["BI"].std() / df[x].std()
    perf = (df[x].mean() - 1) / 4 * 100
    rows.append((x, round(imp,3), round(perf,1)))
print(pd.DataFrame(rows, columns=["Yếu tố","Tầm quan trọng","Hiệu suất"]))