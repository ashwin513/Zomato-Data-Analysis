
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Zomato Data Analysis", layout="wide")
st.title("Zomato Restaurant Data Analysis")

data = {
    "Restaurant": ["Spice Hub","Foodies","Tandoor","Urban Cafe","Green Leaf"],
    "Rating": [4.2, 3.8, 4.5, 4.0, 3.6],
    "Cost": [300, 250, 450, 400, 200]
}

df = pd.DataFrame(data)

def cost_category(cost):
    if cost <= 250:
        return "Budget"
    elif cost <= 400:
        return "Mid-Range"
    else:
        return "Premium"

df["Cost_Category"] = df["Cost"].apply(cost_category)

st.subheader("Overview")
st.metric("Average Rating", round(df["Rating"].mean(),2))

st.subheader("Restaurant Data")
st.dataframe(df)

st.subheader("Ratings Comparison")
st.bar_chart(df.set_index("Restaurant")["Rating"])

st.subheader("Insights")
st.write("- Premium restaurants generally have higher ratings.")
st.write("- Budget restaurants remain popular among customers.")
