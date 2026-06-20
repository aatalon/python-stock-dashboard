import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.title("Python Stock Dashboard")

ticker = st.text_input("Enter stock ticker:", "AAPL")
period = st.selectbox("Select time period:", ["1mo", "3mo", "6mo", "1y", "5y"])

stock = yf.Ticker(ticker)
data = stock.history(period=period)

st.subheader(f"{ticker} Stock Price")

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=data.index,
    y=data["Close"],
    mode="lines",
    name="Closing Price"
))

fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Price",
)

st.plotly_chart(fig)

st.subheader("Recent Data")
st.dataframe(data.tail())