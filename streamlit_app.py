# app.py — versi aplikasi web (pilihan) dengan Streamlit
import streamlit as st

st.title("Kalkulator Harga Jual")
harga_pokok = st.number_input("Harga pokok (Rp)", min_value=0, step=500)
margin = st.slider("Keuntungan (%)", 0, 100, 20)
harga_jual = harga_pokok + harga_pokok * margin / 100
st.metric("Harga jual", f"Rp{harga_jual:,.0f}".replace(",", "."))
