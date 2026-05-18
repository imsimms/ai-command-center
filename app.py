import streamlit as st
import json


st.set_page_config(page_title="AI Command Center", layout="wide")
with open("data/dashboard_items.json", "r") as file:
    data = json.load(file)

st.title("🤖 AI Command Center Dashboard")

st.sidebar.header("Navigation")

st.header("📰 News Briefing")
for item in data["news"]:
    st.write(f"• {item['title']} — Priority: {item['priority']}")

st.header("📚 AI / Automation Learning")
for item in data["learning"]:
    st.write(f"• {item['topic']} ({item['priority']})")

st.header("🎬 Watchlist Recommendation")
for item in data["watchlist"]:
    st.write(f"• {item['title']} ({item['priority']})")

st.header("✅ Project Tasks")
for item in data["tasks"]:
    st.write(f"• {item['task']} — Status: {item['status']}")