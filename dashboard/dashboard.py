import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="E-Commerce Dashboard",
    page_icon="🛒",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

main_df = pd.read_csv(BASE_DIR / "main_data.csv")
rfm_df = pd.read_csv(BASE_DIR / "rfm_data.csv")

main_df["order_purchase_timestamp"] = pd.to_datetime(
    main_df["order_purchase_timestamp"],
    errors="coerce"
)

main_df["order_month"] = main_df["order_purchase_timestamp"].dt.to_period("M").astype(str)

st.title("E-Commerce Public Dataset Dashboard")
st.write(
    "Dashboard ini menampilkan tren penjualan, performa kategori produk, "
    "dan segmentasi pelanggan berdasarkan RFM Analysis."
)

st.caption(
    "Catatan: Total nilai transaksi dihitung dari price + freight_value, "
    "sehingga mencakup harga produk dan biaya pengiriman."
)

min_date = main_df["order_purchase_timestamp"].min().date()
max_date = main_df["order_purchase_timestamp"].max().date()

with st.sidebar:
    st.header("Filter Data")
    date_range = st.date_input(
        "Pilih rentang tanggal",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

if len(date_range) == 2:
    start_date, end_date = date_range
    filtered_df = main_df[
        (main_df["order_purchase_timestamp"].dt.date >= start_date)
        & (main_df["order_purchase_timestamp"].dt.date <= end_date)
    ]
else:
    filtered_df = main_df.copy()

total_orders = filtered_df["order_id"].nunique()
total_transaction_value = filtered_df["revenue"].sum()
total_customers = filtered_df["customer_unique_id"].nunique()
avg_order_value = total_transaction_value / total_orders if total_orders > 0 else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", f"{total_orders:,}")
col2.metric("Total Nilai Transaksi", f"R$ {total_transaction_value:,.2f}")
col3.metric("Total Customers", f"{total_customers:,}")
col4.metric("Average Order Value", f"R$ {avg_order_value:,.2f}")

st.subheader("Tren Jumlah Pesanan Bulanan")

monthly_orders_df = (
    filtered_df.groupby("order_month")
    .agg(total_orders=("order_id", "nunique"))
    .reset_index()
    .sort_values("order_month")
)

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(
    monthly_orders_df["order_month"],
    monthly_orders_df["total_orders"],
    marker="o"
)
ax.set_xlabel("Bulan")
ax.set_ylabel("Jumlah Pesanan")
ax.tick_params(axis="x", rotation=45)
st.pyplot(fig)

st.subheader("Tren Total Nilai Transaksi Bulanan")

monthly_transaction_df = (
    filtered_df.groupby("order_month")
    .agg(total_transaction_value=("revenue", "sum"))
    .reset_index()
    .sort_values("order_month")
)

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(
    monthly_transaction_df["order_month"],
    monthly_transaction_df["total_transaction_value"],
    marker="o"
)
ax.set_xlabel("Bulan")
ax.set_ylabel("Total Nilai Transaksi")
ax.tick_params(axis="x", rotation=45)
st.pyplot(fig)

st.subheader("Top 10 Kategori Produk Berdasarkan Total Nilai Transaksi")

top_transaction_category_df = (
    filtered_df.groupby("product_category_name_english")
    .agg(total_transaction_value=("revenue", "sum"))
    .reset_index()
    .sort_values("total_transaction_value", ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(12, 6))
ax.barh(
    top_transaction_category_df["product_category_name_english"],
    top_transaction_category_df["total_transaction_value"]
)
ax.set_xlabel("Total Nilai Transaksi")
ax.set_ylabel("Kategori Produk")
ax.invert_yaxis()
st.pyplot(fig)

st.subheader("Top 10 Kategori Produk Berdasarkan Jumlah Item Terjual")

top_items_category_df = (
    filtered_df.groupby("product_category_name_english")
    .agg(total_items=("order_item_id", "count"))
    .reset_index()
    .sort_values("total_items", ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(12, 6))
ax.barh(
    top_items_category_df["product_category_name_english"],
    top_items_category_df["total_items"]
)
ax.set_xlabel("Jumlah Item Terjual")
ax.set_ylabel("Kategori Produk")
ax.invert_yaxis()
st.pyplot(fig)

st.subheader("Segmentasi Pelanggan Berdasarkan RFM Analysis")

segment_summary_df = (
    rfm_df.groupby("customer_segment")
    .agg(total_customers=("customer_unique_id", "count"))
    .reset_index()
    .sort_values("total_customers", ascending=False)
)

fig, ax = plt.subplots(figsize=(12, 6))
ax.barh(
    segment_summary_df["customer_segment"],
    segment_summary_df["total_customers"]
)
ax.set_xlabel("Jumlah Pelanggan")
ax.set_ylabel("Segmen Pelanggan")
ax.invert_yaxis()
st.pyplot(fig)

st.subheader("Data RFM Pelanggan")

st.dataframe(rfm_df.head(100))