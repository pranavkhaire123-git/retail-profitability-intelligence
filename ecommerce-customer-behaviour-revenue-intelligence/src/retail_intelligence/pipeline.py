from __future__ import annotations
from pathlib import Path
from datetime import datetime, timezone
import io, json, sqlite3, zipfile
import requests
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[2]
DATASET_URL = "https://archive.ics.uci.edu/static/public/352/online%2Bretail.zip"

def clean_transactions(raw: pd.DataFrame) -> pd.DataFrame:
    rename = {"InvoiceNo":"invoice_no","StockCode":"stock_code","Description":"description",
              "Quantity":"quantity","InvoiceDate":"invoice_date","UnitPrice":"unit_price",
              "CustomerID":"customer_id","Country":"country"}
    df = raw.copy().rename(columns=rename)
    missing = sorted(set(rename.values()) - set(df.columns))
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    for col in ("invoice_no","stock_code","description","country"):
        df[col] = df[col].astype("string").str.strip()
    df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
    for col in ("quantity","unit_price","customer_id"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["invoice_no","stock_code","invoice_date","quantity","unit_price","country"])
    df = df[~df.invoice_no.str.upper().str.startswith("C", na=False)]
    df = df[(df.quantity > 0) & (df.unit_price > 0)].drop_duplicates().copy()
    df["customer_id"] = df["customer_id"].astype("Int64")
    df["revenue"] = (df.quantity * df.unit_price).round(2)
    df["order_id"] = df["invoice_no"]
    df["year_month"] = df.invoice_date.dt.to_period("M").astype(str)
    return df.reset_index(drop=True)

def build_customer_rfm(sales: pd.DataFrame) -> pd.DataFrame:
    d = sales.dropna(subset=["customer_id"]).copy()
    cols = ["customer_id","recency_days","frequency","monetary","R_score","F_score","M_score","segment"]
    if d.empty:
        return pd.DataFrame(columns=cols)
    snapshot = d.invoice_date.max().normalize() + pd.Timedelta(days=1)
    rfm = d.groupby("customer_id").agg(last_purchase=("invoice_date","max"),
        frequency=("order_id","nunique"), monetary=("revenue","sum")).reset_index()
    rfm["recency_days"] = (snapshot - rfm.last_purchase.dt.normalize()).dt.days
    rfm["R_score"] = pd.qcut(rfm.recency_days.rank(method="first"),5,labels=[5,4,3,2,1]).astype(int)
    rfm["F_score"] = pd.qcut(rfm.frequency.rank(method="first"),5,labels=[1,2,3,4,5]).astype(int)
    rfm["M_score"] = pd.qcut(rfm.monetary.rank(method="first"),5,labels=[1,2,3,4,5]).astype(int)
    rfm["segment"] = np.select(
        [(rfm.R_score>=4)&(rfm.F_score>=4)&(rfm.M_score>=4),
         (rfm.F_score>=4)&(rfm.M_score>=3),(rfm.R_score<=2)&(rfm.F_score>=3),
         rfm.F_score==1],
        ["Champions","Loyal Customers","At Risk","New / Low Frequency"],
        default="Potential Loyalists")
    return rfm.drop(columns="last_purchase").sort_values("monetary",ascending=False).reset_index(drop=True)

def download_source(destination: Path) -> Path:
    response = requests.get(DATASET_URL, timeout=120)
    response.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
        workbook = next(n for n in archive.namelist() if n.lower().endswith(".xlsx"))
        destination.parent.mkdir(parents=True,exist_ok=True)
        destination.write_bytes(archive.read(workbook))
    return destination

def main():
    raw_path = ROOT/"data/raw/Online Retail.xlsx"
    if not raw_path.exists():
        download_source(raw_path)
    raw = pd.read_excel(raw_path,engine="openpyxl")
    sales = clean_transactions(raw)
    rfm = build_customer_rfm(sales)
    processed = ROOT/"data/processed"; processed.mkdir(parents=True,exist_ok=True)
    sales.to_csv(processed/"sales_lines.csv",index=False)
    rfm.to_csv(processed/"customer_rfm.csv",index=False)
    with sqlite3.connect(processed/"retail_intelligence.sqlite") as db:
        sales.to_sql("sales_lines",db,if_exists="replace",index=False)
        rfm.to_sql("customer_rfm",db,if_exists="replace",index=False)
    monthly = sales.groupby("year_month",as_index=False).agg(revenue=("revenue","sum"),
        orders=("order_id","nunique"),units=("quantity","sum"))
    countries = sales.groupby("country",as_index=False).agg(revenue=("revenue","sum"),
        orders=("order_id","nunique")).sort_values("revenue",ascending=False)
    products = sales.groupby(["stock_code","description"],as_index=False).agg(
        revenue=("revenue","sum"),units=("quantity","sum")).sort_values("revenue",ascending=False).head(100)
    report = ROOT/"reports/ecommerce_revenue_intelligence.xlsx"; report.parent.mkdir(exist_ok=True)
    with pd.ExcelWriter(report,engine="openpyxl") as writer:
        monthly.to_excel(writer,sheet_name="Monthly Trends",index=False)
        countries.to_excel(writer,sheet_name="Country Analysis",index=False)
        products.to_excel(writer,sheet_name="Top Products",index=False)
        rfm.to_excel(writer,sheet_name="Customer RFM",index=False)
        sales.head(50000).to_excel(writer,sheet_name="Sales Sample (50k)",index=False)
    charts = ROOT/"outputs/charts"; charts.mkdir(parents=True,exist_ok=True)
    sns.set_theme(style="whitegrid")
    fig,ax=plt.subplots(figsize=(11,5)); sns.lineplot(data=monthly,x="year_month",y="revenue",marker="o",ax=ax)
    ax.set(title="Monthly Revenue Trend",xlabel="Month",ylabel="Revenue (£)"); ax.tick_params(axis="x",rotation=45)
    fig.tight_layout(); fig.savefig(charts/"monthly_revenue.png",dpi=160); plt.close(fig)
    for name,series,title in [
        ("top_countries",countries.set_index("country").revenue.nlargest(10).sort_values(),"Top 10 Countries by Revenue"),
        ("top_products",products.head(10).set_index("description").revenue.sort_values(),"Top 10 Products by Revenue")]:
        fig,ax=plt.subplots(figsize=(10,6)); series.plot(kind="barh",ax=ax)
        ax.set(title=title,xlabel="Revenue (£)",ylabel=""); fig.tight_layout()
        fig.savefig(charts/f"{name}.png",dpi=160); plt.close(fig)
    orders=sales.order_id.nunique(); revenue=float(sales.revenue.sum())
    kpis={"revenue_gbp":round(revenue,2),"orders":int(orders),
          "customers_with_id":int(sales.customer_id.nunique()),
          "average_order_value_gbp":round(revenue/orders,2) if orders else 0,
          "units_sold":int(sales.quantity.sum()),
          "repeat_customer_rate":round(float((rfm.frequency>1).mean()),4) if len(rfm) else 0}
    metadata={"project":"E-commerce Customer Behaviour & Revenue Intelligence System",
      "source":"UCI Online Retail","source_url":"https://archive.ics.uci.edu/dataset/352/online+retail",
      "license":"CC BY 4.0","run_utc":datetime.now(timezone.utc).isoformat(),
      "raw_rows":int(len(raw)),"clean_sales_rows":int(len(sales)),"customer_rfm_rows":int(len(rfm)),"kpis":kpis}
    (ROOT/"reports/run_metadata.json").write_text(json.dumps(metadata,indent=2),encoding="utf-8")
    print(json.dumps(metadata,indent=2))

if __name__ == "__main__":
    main()
