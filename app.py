import streamlit as st
import pandas as pd
import os


st.set_page_config(
    page_title="Romantasy Bookshelf",
    page_icon="📚",
    layout="wide"
)


st.markdown("""
<style>

.stApp{
    background:#F8F4FF;
}

h1,h2,h3{
    color:#5E548E;
}

.book-card{
    background:white;
    padding:20px;
    border-radius:20px;
    box-shadow:0px 5px 20px rgba(0,0,0,.08);
    margin-bottom:20px;
    transition:0.3s;
}

.book-card:hover{
    transform:translateY(-5px);
    box-shadow:0px 10px 25px rgba(0,0,0,.15);
}

div[data-testid="stTextInput"] input{
    border-radius:15px;
}

div[data-testid="stSelectbox"]{
    border-radius:15px;
}

.stButton button{
    border-radius:15px;
    background:#E8DDF5;
    color:#5E548E;
}

</style>
""", unsafe_allow_html=True)


books = [

{
"title":"ACOTAR Series",
"author":"Sarah J. Maas",
"genre":"Fantasy",
"trope":"Fae • Romance • Magic • Enemies to Lovers",
"vibe":"Dark • Emotional • Magical",
"cover":"images/ACOTAR.jpg"
},

{
"title":"Crowns of Nyxia",
"author":"Carissa Broadbent",
"genre":"Fantasy",
"trope":"Vampires • Romance • Magic",
"vibe":"Dark • Fantasy",
"cover":"images/Crowns_of_Nyxia.jpg"
},

{
"title":"God and Monsters",
"author":"Amber V. Nicole",
"genre":"Fantasy",
"trope":"Gods • Monsters • Witches",
"vibe":"Epic • Dark",
"cover":"images/God_and_Monsters.jpg"
},

{
"title":"The Empyrean",
"author":"Rebecca Yarros",
"genre":"Fantasy",
"trope":"Dragons • Academy • Romance",
"vibe":"Adventure • Magic",
"cover":"images/The_Empyrean.jpg"
},

{
"title":"Zodiac Academy",
"author":"Caroline Peckham & Susanne Valenti",
"genre":"Fantasy",
"trope":"Academy • Zodiac • Paranormal",
"vibe":"Dark Academy",
"cover":"images/Zodiac.jpg"
}

]


df = pd.DataFrame(books)


st.title("📚 Romantasy Bookshelf")
st.caption("Find your next magical romance ✨")


st.sidebar.header("🔮 Filters")


search = st.sidebar.text_input(
    "🔍 Search books"
)


genre = st.sidebar.selectbox(
    "Choose Genre",
    ["All"] + sorted(df.genre.unique())
)


sort = st.sidebar.selectbox(
    "Sort By",
    ["Title", "Author"]
)


results = df.copy()


if search:

    results = results[
        results.title.str.contains(search, case=False, na=False)
        |
        results.author.str.contains(search, case=False, na=False)
        |
        results.trope.str.contains(search, case=False, na=False)
        |
        results.vibe.str.contains(search, case=False, na=False)
    ]


if genre != "All":

    results = results[
        results.genre == genre
    ]


if sort == "Title":

    results = results.sort_values("title")


elif sort == "Author":

    results = results.sort_values("author")


st.subheader(
    f"✨ {len(results)} Magical Book(s) Found"
)


cols = st.columns(3)


for index, (_, row) in enumerate(results.iterrows()):

    with cols[index % 3]:

        st.markdown(
            '<div class="book-card">',
            unsafe_allow_html=True
        )


        if os.path.exists(row.cover):

            st.image(
                row.cover,
                use_container_width=True
            )

        else:

            st.info("📷 Image missing")


        st.subheader(row.title)


        st.write(
            "✍️ **Author:**",
            row.author
        )


        st.write(
            "📖 **Genre:**",
            row.genre
        )


        st.write(
            "❤️ **Tropes:**",
            row.trope
        )


        st.write(
            "✨ **Vibe:**",
            row.vibe
        )


        if st.button(
            "❤️ Favorite",
            key=row.title
        ):

            st.success(
                f"{row.title} added to favorites!"
            )


        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )


if results.empty:

    st.warning(
        "No books found. Try another search ✨"
    )