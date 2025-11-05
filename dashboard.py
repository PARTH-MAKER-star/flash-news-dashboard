import streamlit as st
import websocket
import json
import threading
import time

# ---------------------------------------------------------
# ⚡ Backend WebSocket URL (Render)
# ---------------------------------------------------------
WS_URL = "wss://flash-news.onrender.com/ws"

# ---------------------------------------------------------
# ⚙️ Streamlit Setup
# ---------------------------------------------------------
st.set_page_config(page_title="FLASH NEWS - Live Twitter Feed", layout="wide")
st.title("⚡ FLASH NEWS: Real-Time Twitter Stream")

placeholder = st.empty()
tweets = []

# ---------------------------------------------------------
# 🧠 WebSocket Handling
# ---------------------------------------------------------
def on_message(ws, message):
    global tweets
    data = json.loads(message)
    text = data.get("data", {}).get("text", "")
    if text:
        tweets.insert(0, text)
        tweets = tweets[:100]

def run_websocket():
    while True:
        try:
            ws = websocket.WebSocketApp(WS_URL, on_message=on_message)
            ws.run_forever()
        except Exception as e:
            print("WebSocket error:", e)
            time.sleep(5)

threading.Thread(target=run_websocket, daemon=True).start()

# ---------------------------------------------------------
# 🖥️ Live Feed Display
# ---------------------------------------------------------
while True:
    with placeholder.container():
        st.markdown("### 📰 Live Feed")
        for tweet in tweets[:30]:
            color = "lightgreen" if "breaking" in tweet.lower() else "white"
            st.markdown(
                f"<div style='padding:10px;border-bottom:1px solid #444;color:{color};'>{tweet}</div>",
                unsafe_allow_html=True,
            )
    time.sleep(1)
