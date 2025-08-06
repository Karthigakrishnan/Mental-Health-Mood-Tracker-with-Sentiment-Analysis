import streamlit as st
from textblob import TextBlob
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Load or create data
def load_data():
    try:
        return pd.read_csv("mood_log.csv")
    except FileNotFoundError:
        return pd.DataFrame(columns=["Date", "Entry", "Polarity", "Subjectivity", "Mood"])

# Analyze mood
def analyze_mood(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.2:
        mood = "Happy 😊"
    elif polarity < -0.2:
        mood = "Sad 😢"
    else:
        mood = "Neutral 😐"

    return polarity, subjectivity, mood

# Save entry
def save_entry(date, entry, polarity, subjectivity, mood):
    df = load_data()
    new_data = {"Date": date, "Entry": entry, "Polarity": polarity, "Subjectivity": subjectivity, "Mood": mood}
    df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    df.to_csv("mood_log.csv", index=False)

# Streamlit UI
st.title("🧠 Mental Health Mood Tracker")
st.write("Write about your day. We'll analyze your mood!")

entry = st.text_area("Your journal entry here:")

if st.button("Analyze and Save"):
    if entry.strip():
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        polarity, subjectivity, mood = analyze_mood(entry)
        save_entry(date, entry, polarity, subjectivity, mood)
        st.success(f"Mood: {mood}")
    else:
        st.warning("Please enter something.")

# Mood History
st.subheader("📈 Mood Over Time")
df = load_data()
if not df.empty:
    mood_map = {"Happy 😊": 1, "Neutral 😐": 0, "Sad 😢": -1}
    df["Mood Score"] = df["Mood"].map(mood_map)

    fig, ax = plt.subplots()
    df["Date"] = pd.to_datetime(df["Date"])
    ax.plot(df["Date"], df["Mood Score"], marker='o', linestyle='-')
    ax.set_ylabel("Mood Score")
    ax.set_title("Mood Trend")
    st.pyplot(fig)
else:
    st.info("No entries yet. Start writing to track your mood!")

