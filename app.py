import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Pocket Option Smart Scanner",
    layout="wide"
)

st.title("🚀 Pocket Option Smart Scanner PRO")
st.caption("Manual Trading Edition")

st.warning(
    "DEMO MODE: Aya makuru ni ayo kugerageza. "
    "Ntabwo ari live market signals."
)

st.subheader("Market Scanner")

data = {
    "Asset": ["EUR/USD", "GBP/USD", "USD/JPY", "BTC/USD", "XAU/USD"],
    "Timeframe": ["1M"] * 5,
    "UP": ["60%", "35%", "75%", "50%", "80%"],
    "DOWN": ["30%", "55%", "15%", "40%", "10%"],
    "Status": ["WAIT", "WAIT", "UP", "WAIT", "UP"]
}

df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True)

st.info(
    "Signal percentages are demonstration values, "
    "not verified probabilities of winning."
)

st.subheader("Trading Rules")
st.write("• UP: Potential upward direction")
st.write("• DOWN: Potential downward direction")
st.write("• WAIT: No clear opportunity")

st.success("Scanner interface is ready!")
st.write("You make the final decision. No automatic trading.")
