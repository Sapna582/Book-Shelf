import pandas as pd
import streamlit as st

# -----------------------------
# Book Data
# -----------------------------
data = {
    "Title": [
        "ACOTAR Series",
        "Crowns of Nyxia Series",
        "God and Monsters Series",
        "The Empyrean Series",
        "Zodiac Series",
    ],

    "Author": [
        "Sarah J. Maas",
        "Carissa Broadbent",
        "Amber V. Nicole",
        "Rebecca Yarros",
        "Caroline Peckham and Susanne Valenti",
    ],

    "Trope": [
        "fantasy, dark romance, fae, mystery, thriller, suspense, drama, touch her and die, magic, high lords, magical creatures",

        "fantasy, dark romance, enemies to lovers, mystery, touch her and die, thriller, suspense, drama, magic, vampires, magical creatures",

        "god and monsters, enemies to lovers, touch her and die, vampires, magic powers, magic, dark romance, human x god, witches, shifters, multiuniverse, political, romance, fantasy, adventure, action, mystery, thriller, suspense, drama, historical, contemporary",

        "enemies to lovers, betrayal, touch her and die, magic, dark romance, dragon, college, academic, romance, fantasy, adventure, action, mystery, thriller, suspense, drama, historical, contemporary",

        "enemies to lovers, vampires, paranormal, magic, dark romance, dragon, witches, shifters, college, academic, romance, fantasy, adventure, action, mystery, thriller, suspense, drama, historical, contemporary, werewolves, angels, demons, mythology, fairy tale, retelling",
    ],

    "Vibe": [
        "dark, mysterious, romantic, suspenseful, thrilling, emotional, intense, magical, fantastical, adventurous",

        "dark, mysterious, romantic, suspenseful, thrilling, emotional, intense, magical, fantastical, adventurous",

        "dark, mysterious, romantic, suspenseful, thrilling, emotional, intense, magical, fantastical, adventurous",

        "dark, mysterious, romantic, suspenseful, thrilling, emotional, intense, magical, fantastical, adventurous",

        "dark, mysterious, romantic, suspenseful, thrilling, emotional, intense, magical, fantastical, adventurous",
    ],

    "Cover": [
        r"C:\Users\admin\Desktop\Book Shelf\Streamlit_(2-4pm)\artifacts\images\ACOTAR.jpg",
        r"C:\Users\admin\Desktop\Book Shelf\Streamlit_(2-4pm)\artifacts\images\Crowns of Nyxia.jpg",
        r"C:\Users\admin\Desktop\Book Shelf\Streamlit_(2-4pm)\artifacts\images\God and Monsters.jpg",
        r"C:\Users\admin\Desktop\Book Shelf\Streamlit_(2-4pm)\artifacts\images\The Empyrean.jpg",
        r"C:\Users\admin\Desktop\Book Shelf\Streamlit_(2-4pm)\artifacts\images\Zodiac.jpg",
    ],
}

# Create DataFrame
df = pd.DataFrame(data)

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("📚 Book Shelf")
st.write("Welcome to the Book Shelf! Find your next Romantasy series.")

search_query = st.text_input("Search by book title or author:")

genres = [
    "All",
    "Fantasy",
    "Dark Romance",
    "Enemies to Lovers",
    "Fae",
    "Magic",
    "Vampires",
    "Dragon",
    "Witches",
    "Shifters",
    "Mystery",
    "Thriller",
    "Adventure",
    "Romance",
]

selected_genre = st.selectbox("Choose a subgenre:", genres)

results = df.copy()

# -----------------------------
# Search
# -----------------------------
if search_query:
    results = results[
        results["Title"].str.contains(search_query, case=False, na=False)
        | results["Author"].str.contains(search_query, case=False, na=False)
    ]

# -----------------------------
# Genre Filter
# -----------------------------
if selected_genre != "All":
    results = results[
        results["Trope"].str.contains(selected_genre, case=False, na=False)
    ]

# -----------------------------
# Display Results
# -----------------------------
st.subheader("📖 Matching Books")

if not results.empty:
    for _, row in results.iterrows():

        st.image(row["Cover"], width=220)

        st.markdown(f"## 📚 {row['Title']}")
        st.write(f"**Author:** {row['Author']}")
        st.write(f"**Trope:** {row['Trope']}")
        st.write(f"**Vibe:** {row['Vibe']}")

        st.divider()

else:
    st.warning("No matching Romantasy series found.")