import pandas as pd
from src.retail_intelligence.pipeline import clean_transactions, build_customer_rfm

def sample():
    return pd.DataFrame({
      "InvoiceNo":["1001","1001","C1002","1003","1004"],
      "StockCode":["A","B","A","C","D"],
      "Description":["Alpha","Beta","Alpha","Gamma","Delta"],
      "Quantity":[2,1,1,3,0],
      "InvoiceDate":["2011-01-01","2011-01-01","2011-01-02","2011-01-03","2011-01-04"],
      "UnitPrice":[10,5,10,2,4],"CustomerID":[1,1,1,2,2],
      "Country":["UK","UK","UK","France","France"]})

def test_cleaning_filters_cancellations_and_invalid_qty():
    sales=clean_transactions(sample())
    assert len(sales)==3
    assert sales.revenue.sum()==31
    assert not sales.invoice_no.str.startswith("C").any()

def test_rfm_is_customer_level():
    sales=clean_transactions(sample())
    rfm=build_customer_rfm(sales)
    assert set(rfm.customer_id.astype(int))=={1,2}
    assert rfm.frequency.sum()==2
