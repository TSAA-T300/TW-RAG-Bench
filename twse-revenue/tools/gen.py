"""重新產生 40 題與標準答案（在 twse-revenue/ 目錄執行：python3 tools/gen.py），輸出 questions/questions.jsonl。
每題的 pandas_code 即標準答案的計算方式；金額四捨五入到整數千元，百分比四捨五入到小數第 2 位。"""
import json, pandas as pd
FL="上市公司每月營業收入彙總表_115年10月.xlsx"; FO="上櫃公司每月營業收入彙總表_115年10月.xlsx"
HL=f'df = pd.read_excel("{FL}", dtype={{"公司代號": str}})\n'
HO=f'df = pd.read_excel("{FO}", dtype={{"公司代號": str}})\n'
C="營業收入-當月營收"; P="營業收入-上月營收"; Y="營業收入-去年當月營收"; A="累計營業收入-當月累計營收"; AY="累計營業收入-去年累計營收"
YP="營業收入-去年同月增減(%)"; AP="累計營業收入-前期比較增減(%)"
def k(v): return f"{v:,.0f} 千元"
def pct(v): return f"{v:.2f}%"
Q=[]
def add(t,q,code,fmt,file):
    Q.append(dict(type=t,question=q,code=code,fmt=fmt,file=file))
SRC_L="依證交所「上市公司每月營業收入彙總表」（115年10月，單位千元）"
SRC_O="依櫃買中心「上櫃公司每月營業收入彙總表」（115年10月，單位千元）"
# 單格查詢
for q,code,f,fl in [
 (f"{SRC_L}，國泰金（2882）115 年 10 月的當月營收是多少？", HL+f'result = df.loc[df["公司代號"]=="2882","{C}"].item()', k, FL),
 (f"{SRC_L}，富邦金（2881）115 年 1 到 10 月的累計營收是多少？", HL+f'result = df.loc[df["公司代號"]=="2881","{A}"].item()', k, FL),
 (f"{SRC_L}，台積電（2330）去年同月（114 年 10 月）的營收是多少？", HL+f'result = df.loc[df["公司代號"]=="2330","{Y}"].item()', k, FL),
 (f"{SRC_L}，新產（2850）上個月（115 年 9 月）的營收是多少？", HL+f'result = df.loc[df["公司代號"]=="2850","{P}"].item()', k, FL),
 (f"{SRC_L}，中再保（2851）10 月營收跟去年同月比增減了幾 %？（取表上「去年同月增減(%)」欄，四捨五入到小數第 2 位）", HL+f'result = df.loc[df["公司代號"]=="2851","{YP}"].item()', pct, FL),
 (f"{SRC_L}，彰銀（2801）去年 1 到 10 月（114 年）的累計營收是多少？", HL+f'result = df.loc[df["公司代號"]=="2801","{AY}"].item()', k, FL),
 (f"{SRC_L}，鴻海（2317）115 年 10 月的當月營收是多少？", HL+f'result = df.loc[df["公司代號"]=="2317","{C}"].item()', k, FL),
 (f"{SRC_O}，元大期貨（6023）115 年 10 月的當月營收是多少？", HO+f'result = df.loc[df["公司代號"]=="6023","{C}"].item()', k, FO),
 (f"{SRC_O}，公勝保經（6028）115 年 1 到 10 月的累計營收是多少？", HO+f'result = df.loc[df["公司代號"]=="6028","{A}"].item()', k, FO),
 (f"{SRC_O}，康和證（6016）115 年 10 月的當月營收是多少？（表上數字可能為負）", HO+f'result = df.loc[df["公司代號"]=="6016","{C}"].item()', k, FO),
]: add("單格查詢",q,code,f,fl)
# 篩選後加總或平均
for q,code,f,fl in [
 (f"{SRC_L}，產業別為「金融保險業」的所有公司（共 31 家）10 月當月營收合計是多少？", HL+f'result = df.loc[df["產業別"]=="金融保險業","{C}"].sum()', k, FL),
 (f"{SRC_L}，金融保險業中公司名稱最後一個字是「金」的金控公司（共 13 家），1 到 10 月累計營收加起來是多少？", HL+f'm = (df["產業別"]=="金融保險業") & df["公司名稱"].str.endswith("金")\nresult = df.loc[m,"{A}"].sum()', k, FL),
 (f"{SRC_L}，旺旺保、台產、新產、中再保、第一保這 5 家產險／再保公司，1 到 10 月累計營收合計是多少？", HL+f'result = df.loc[df["公司名稱"].isin(["旺旺保","台產","新產","中再保","第一保"]),"{A}"].sum()', k, FL),
 (f"{SRC_L}，半導體業公司 10 月當月營收的平均值是多少？（簡單平均，四捨五入到千元）", HL+f'result = df.loc[df["產業別"]=="半導體業","{C}"].mean()', k, FL),
 (f"{SRC_O}，產業別為「金融業」的上櫃公司 10 月當月營收合計是多少？（負數照表上數字一併加總）", HO+f'result = df.loc[df["產業別"]=="金融業","{C}"].sum()', k, FO),
 (f"{SRC_L}，航運業公司 1 到 10 月累計營收合計是多少？", HL+f'result = df.loc[df["產業別"]=="航運業","{A}"].sum()', k, FL),
 (f"{SRC_O}，生技醫療業上櫃公司 10 月當月營收平均是多少？（簡單平均，四捨五入到千元）", HO+f'result = df.loc[df["產業別"]=="生技醫療業","{C}"].mean()', k, FO),
 (f"{SRC_L}，全部上市公司（表上所有列，含存託憑證，表中沒有小計列）10 月當月營收總和是多少？", HL+f'result = df["{C}"].sum()', k, FL),
 (f"{SRC_L}，電子零組件業中，10 月營收比去年同月成長（當月營收大於去年當月營收）的公司，10 月當月營收合計是多少？", HL+f'm = (df["產業別"]=="電子零組件業") & (df["{C}"] > df["{Y}"])\nresult = df.loc[m,"{C}"].sum()', k, FL),
 (f"{SRC_L}，金融保險業各公司「去年同月增減(%)」欄的簡單平均是多少？（空白不計，四捨五入到小數第 2 位）", HL+f'result = df.loc[df["產業別"]=="金融保險業","{YP}"].mean()', pct, FL),
]: add("篩選後加總或平均",q,code,f,fl)
def name(fl,col,asc=False,n=1,ind=None,file=None):
    pass
# 排名
for q,code,f,fl in [
 (f"{SRC_L}，金融保險業中 10 月當月營收最高的是哪一家？營收多少？", HL+f'd = df[df["產業別"]=="金融保險業"].nlargest(1,"{C}")\nresult = (d["公司名稱"].item(), d["{C}"].item())', "nv", FL),
 (f"{SRC_L}，金融保險業 1 到 10 月累計營收排第 3 名的是哪一家？累計營收多少？", HL+f'd = df[df["產業別"]=="金融保險業"].sort_values("{A}", ascending=False).iloc[2]\nresult = (d["公司名稱"], d["{A}"])', "nv", FL),
 (f"{SRC_L}，全部上市公司 10 月當月營收排第 5 名的是哪一家？營收多少？", HL+f'd = df.sort_values("{C}", ascending=False).iloc[4]\nresult = (d["公司名稱"], d["{C}"])', "nv", FL),
 (f"{SRC_O}，全部上櫃公司中 10 月當月營收最高的是哪一家？營收多少？", HO+f'd = df.sort_values("{C}", ascending=False).iloc[0]\nresult = (d["公司名稱"], d["{C}"])', "nv", FO),
 (f"{SRC_L}，半導體業中 10 月營收「去年同月增減(%)」最高的是哪一家？增幅多少？（該欄空白的公司不列入）", HL+f'd = df[df["產業別"]=="半導體業"].dropna(subset=["{YP}"]).sort_values("{YP}", ascending=False).iloc[0]\nresult = (d["公司名稱"], d["{YP}"])', "np", FL),
 (f"{SRC_L}，金融保險業中 10 月當月營收最低的是哪一家？營收多少？", HL+f'd = df[df["產業別"]=="金融保險業"].sort_values("{C}").iloc[0]\nresult = (d["公司名稱"], d["{C}"])', "nv", FL),
 (f"{SRC_O}，上櫃半導體業 1 到 10 月累計營收排第 2 名的是哪一家？累計營收多少？", HO+f'd = df[df["產業別"]=="半導體業"].sort_values("{A}", ascending=False).iloc[1]\nresult = (d["公司名稱"], d["{A}"])', "nv", FO),
 (f"{SRC_L}，產業別為「航運業」（含航空公司）的公司中，10 月當月營收前三名依序是哪三家？", HL+f'result = df[df["產業別"]=="航運業"].nlargest(3,"{C}")["公司名稱"].tolist()', "list", FL),
]: add("排名",q,code,f,fl)
# 跨列計算
for q,code,f,fl in [
 (f"{SRC_L}，國泰金 10 月當月營收比富邦金多（或少）多少？（國泰金減富邦金）", HL+f'g = df.set_index("公司名稱")["{C}"]\nresult = g["國泰金"] - g["富邦金"]', k, FL),
 (f"{SRC_L}，國泰金 10 月當月營收占整個金融保險業 10 月營收合計的幾 %？（四捨五入到小數第 2 位）", HL+f'f = df[df["產業別"]=="金融保險業"]\nresult = f.loc[f["公司名稱"]=="國泰金","{C}"].item() / f["{C}"].sum() * 100', pct, FL),
 (f"{SRC_L}，把金融保險業 31 家公司加總來看，10 月營收比去年同月成長或衰退幾 %？（以合計數計算：當月合計÷去年當月合計−1，四捨五入到小數第 2 位）", HL+f'f = df[df["產業別"]=="金融保險業"]\nresult = (f["{C}"].sum() / f["{Y}"].sum() - 1) * 100', pct, FL),
 (f"{SRC_L}，金融保險業整體 1 到 10 月累計營收比去年同期成長幾 %？（以合計數計算，四捨五入到小數第 2 位）", HL+f'f = df[df["產業別"]=="金融保險業"]\nresult = (f["{A}"].sum() / f["{AY}"].sum() - 1) * 100', pct, FL),
 (f"{SRC_L}，中信金 10 月營收比 9 月增減幾 %？（以當月營收與上月營收計算，四捨五入到小數第 2 位）", HL+f'r = df[df["公司名稱"]=="中信金"].iloc[0]\nresult = (r["{C}"] / r["{P}"] - 1) * 100', pct, FL),
 (f"{SRC_L}，半導體業 10 月當月營收合計占全部上市公司 10 月營收總和的幾 %？（四捨五入到小數第 2 位）", HL+f'result = df.loc[df["產業別"]=="半導體業","{C}"].sum() / df["{C}"].sum() * 100', pct, FL),
 (f"{SRC_L}，元大金今年 1 到 10 月累計營收比去年同期多了多少？", HL+f'r = df[df["公司名稱"]=="元大金"].iloc[0]\nresult = r["{A}"] - r["{AY}"]', k, FL),
 (f"把證交所上市「金融保險業」與櫃買中心上櫃「金融業」合在一起（兩份 115 年 10 月營收彙總表，單位千元），10 月當月營收合計是多少？（上櫃負數照表上數字加總）", f'L = pd.read_excel("{FL}", dtype={{"公司代號": str}})\nO = pd.read_excel("{FO}", dtype={{"公司代號": str}})\nresult = L.loc[L["產業別"]=="金融保險業","{C}"].sum() + O.loc[O["產業別"]=="金融業","{C}"].sum()', k, f"{FL};{FO}"),
]: add("跨列計算",q,code,f,fl)
# 條件計數
for q,code,f,fl in [
 (f"{SRC_L}，金融保險業有幾家公司 10 月營收比去年同月少？（當月營收小於去年當月營收）", HL+f'f = df[df["產業別"]=="金融保險業"]\nresult = int((f["{C}"] < f["{Y}"]).sum())', "cnt", FL),
 (f"{SRC_L}，10 月當月營收超過新臺幣 1,000 億元的上市公司有幾家？", HL+f'result = int((df["{C}"] > 100_000_000).sum())', "cnt", FL),
 (f"{SRC_O}，10 月當月營收為零或負數的上櫃公司有幾家？", HO+f'result = int((df["{C}"] <= 0).sum())', "cnt", FO),
 (f"{SRC_L}，半導體業中 1 到 10 月累計營收比去年同期成長超過 20% 的有幾家？（依「累計營業收入-前期比較增減(%)」欄，大於 20）", HL+f'f = df[df["產業別"]=="半導體業"]\nresult = int((f["{AP}"] > 20).sum())', "cnt", FL),
]: add("條件計數",q,code,f,fl)

out=[]
for i,x in enumerate(Q,1):
    code="import pandas as pd\n"+x["code"]
    ns={}; exec(code,ns); r=ns["result"]; f=x["fmt"]
    if f=="nv": ans=f"{r[0]}，{k(r[1])}"; val=float(r[1])
    elif f=="np": ans=f"{r[0]}，{pct(r[1])}"; val=round(float(r[1]),2)
    elif f=="list": ans="、".join(r); val=None
    elif f=="cnt": ans=f"{r} 家"; val=r
    elif f is pct: ans=pct(r); val=round(float(r),2)
    else: ans=k(r); val=round(float(r))
    if isinstance(val,float) and val.is_integer() and f is not pct and f!="np": val=int(val)
    out.append(dict(id=f"xlsx-{i:02d}",question=x["question"],answer=ans,answer_value=val,type=x["type"],pandas_code=code,file=x["file"]))
with open("questions/questions.jsonl","w",encoding="utf-8") as fh:
    for o in out: fh.write(json.dumps(o,ensure_ascii=False)+"\n")
for o in out: print(o["id"],o["type"],"|",o["answer"],"|",o["answer_value"])
from collections import Counter; print(Counter(o["type"] for o in out))
