import streamlit as st

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="AI Music Companion",
    page_icon="🎵",
    layout="wide"
)

# ================= UI STYLING =================
st.markdown("""
<style>
body {
    background-color: #e9f7f6;
}
.stApp {
    background: linear-gradient(135deg, #e9f7f6, #f2fbfa);
}
section[data-testid="stSidebar"] {
    background-color: #dff3f2;
}
h1, h2, h3 {
    color: #1f4f4f;
}
</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
st.sidebar.title("🎧 Music Controls")

energy_level = st.sidebar.slider("Energy Level", 1, 10, 5)
tempo_level = st.sidebar.slider("Tempo Preference", 1, 10, 5)

preferred_genre = st.sidebar.selectbox(
    "Preferred Genre",
    ["Any", "Pop", "Hip-Hop", "Rock", "Electronic", "Lo-Fi", "Indie"]
)

force_mood = st.sidebar.selectbox(
    "Force Mood",
    ["Auto Detect", "Calm", "Energetic", "Dark"]
)

st.sidebar.info("No internet needed.\nFully offline AI logic.")

# ================= MAIN UI =================
st.title("🎵 AI Music Companion")
st.caption("Personalized Mood-Based Music Recommendation System")

user_text = st.text_input(
    "Describe what kind of music you want",
    placeholder="e.g., calm music for workout, dark songs, energetic study music"
)

# ================= HELPER FUNCTIONS =================
def detect_mood(text, energy):
    text = text.lower()

    if "dark" in text or "sad" in text:
        return "Dark"
    if "calm" in text or "relax" in text or "peace" in text:
        return "Calm"
    if "energetic" in text or "workout" in text or "gym" in text:
        return "Energetic"

    if energy >= 7:
        return "Energetic"
    elif energy <= 4:
        return "Calm"
    else:
        return "Calm"

def generate_music_explanation(mood, energy, tempo, purpose):
    if mood == "Calm":
        return (
            f"Based on your request for **{purpose}**, the system detected a calm emotional state. "
            f"Calm music with moderate energy ({energy}/10) and controlled tempo ({tempo}/10) "
            "helps reduce mental stress, regulate breathing, and improve sustained focus. "
            "This music style is especially effective for workouts, studying, or relaxation sessions "
            "where emotional balance and consistency are important."
        )

    elif mood == "Energetic":
        return (
            f"Your request indicates an energetic emotional state aligned with **{purpose}**. "
            f"High-energy music ({energy}/10) combined with an upbeat tempo ({tempo}/10) "
            "stimulates motivation, increases alertness, and enhances physical performance. "
            "This music profile is ideal for workouts, motivation, and productivity-focused activities."
        )

    elif mood == "Dark":
        return (
            f"The system detected a darker emotional tone based on your request. "
            "Dark-themed music often reflects introspection, emotional depth, and intensity. "
            "Such music can help users process emotions, maintain deep focus, and create an immersive "
            "mental environment, especially during late-night or reflective moments."
        )

    return "Your music preference reflects a balanced emotional state suitable for general listening."

# ================= MUSIC LIBRARY =================
music_library = {
    "Calm": [
        "River – Leon Bridges",
        "Cold Little Heart – Michael Kiwanuka",
        "Weightless – Marconi Union",
        "Night Owl – Galimatias",
        "Holocene – Bon Iver",
        "Pink + White – Frank Ocean",
        "Moon – Kid Francescoli"
    ],
    "Energetic": [
        "Stronger – Kanye West",
        "Lose Yourself – Eminem",
        "Believer – Imagine Dragons",
        "Power – Hardwell",
        "Till I Collapse – Eminem",
        "Can't Hold Us – Macklemore",
        "Remember The Name – Fort Minor"
    ],
    "Dark": [
        "The Hills – The Weeknd",
        "After Dark – Mr. Kitty",
        "Lovely – Billie Eilish",
        "Do I Wanna Know – Arctic Monkeys",
        "Bury a Friend – Billie Eilish",
        "Way Down We Go – Kaleo"
    ]
}

# ================= GENERATE BUTTON =================
if st.button("🎵 Generate AI Music Plan") and user_text:

    if force_mood != "Auto Detect":
        mood_detected = force_mood
    else:
        mood_detected = detect_mood(user_text, energy_level)

    songs = music_library.get(mood_detected, music_library["Calm"])

    st.markdown("---")
    st.subheader("🎯 Your Personalized Music Analysis")

    st.markdown(f"""
### 🧠 Detected Emotional State: **{mood_detected}**

{generate_music_explanation(
    mood_detected,
    energy_level,
    tempo_level,
    user_text
)}
""")

    st.subheader("🎧 AI-Curated Playlist")
    for song in songs:
        st.markdown(f"• {song}")