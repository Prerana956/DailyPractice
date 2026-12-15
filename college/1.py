#calculate multiple aggregate balues
category_report=df.groupby("Category").agg(
    Total_order=("OrderID","count"),
    Total_qty=()
)