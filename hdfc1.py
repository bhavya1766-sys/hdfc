import streamlit as st
import pandas as pd
from supabase import create_client
SUPABASE_URL="https://fbmqbxfutwdnkdkshzqg.supabase.co"
SUPABASE_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImZibXFieGZ1dHdkbmtka3NoenFnIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYxMTI5NzgsImV4cCI6MjA4MTY4ODk3OH0.p9TxQrA2YAgpNDB-55ePbACcsur_FsOf_F1Hk_psF7U"
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
st.title("HDFC BANK(supabase)")
menu=["REGISTER","VIEW"]
choice = st.sidebar.selectbox("menu",menu)
if choice == "REGISTER":
    name=st.text_input("enter name")
    age=st.number_input("AGE",min_value=18)
    account=int(st.number_input("ACCOUNT NUMBER"))
    bal=st.number_input("BALANCE",min_value=500)
    if st.button("Save"):
        supabase.table("emp").insert({
            "name": name,
            "age": age,
            "account": account,
            "balance":bal}).execute()
        st.success("user added successfully")
if choice == "VIEW":
    st.subheader("view emp")
    data = supabase.table("emp").select("*").execute()
    df = pd.DataFrame(data.data)
    st.dataframe(df)
