"""由 raw/ 的證交所、櫃買中心原始 CSV 產生兩份 xlsx（在 twse-revenue/ 目錄執行：python3 tools/convert.py）。
營收欄位轉為數值，其餘欄位保留文字，內容未增刪；工作表名稱「營收彙總」。"""
import pandas as pd
for code,name in [("L","上市公司每月營業收入彙總表_115年10月.xlsx"),("O","上櫃公司每月營業收入彙總表_115年10月.xlsx")]:
    df=pd.read_csv(f"raw/t187ap05_{code}.csv",dtype=str,encoding="utf-8-sig")
    num=[c for c in df.columns if c.startswith("營業收入") or c.startswith("累計營業收入")]
    for c in num: df[c]=pd.to_numeric(df[c],errors="coerce")
    df.to_excel(name,index=False,sheet_name="營收彙總")
    d=pd.read_excel(name,dtype={"公司代號":str,"資料年月":str,"出表日期":str})
    print(name,d.shape); print(d.dtypes); print(d["資料年月"].value_counts()); print(d["產業別"].value_counts().to_string()); print(d.isna().sum().to_string()); print(d["備註"].value_counts().head())
    print(d["公司代號"].duplicated().sum())
