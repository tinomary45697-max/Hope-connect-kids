import streamlit as st

st.set_page_config(page_title="Hope Connect Kids", page_icon="💛", layout="wide")

st.markdown("""
<style>
h1, h2, h3 { color: #0B3D91; }
.stButton>button { background-color: #FF7A00; color: white; font-weight: bold; border-radius: 10px; width: 100%; }
</style>
""", unsafe_allow_html=True)

st.title("💛 Hope Connect Kids")
st.subheader("Connecting Hope. Restoring Dignity.")
st.write("WASH • Nutrition • Health • Education | Mbale, Uganda")
st.divider()

children = [
    {"name": "Moses", "age": 7, "class": "Primary 2", "dream": "Wants to be a Teacher", "story": "Moses is a bright and disciplined boy. He loves learning.", "total": 800000, "emoji": "👦🏾"},
    {"name": "Elizabeth", "age": 4, "class": "Middle Class", "dream": "Wants to be a Nurse", "story": "Elizabeth is a sweet and cheerful little girl. She loves singing.", "total": 690000, "emoji": "👧🏾"},
    {"name": "Angela", "age": 10, "class": "Primary 5", "dream": "Wants to be a Doctor", "story": "Angela is hardworking and kind. She helps friends.", "total": 800000, "emoji": "👧🏾"},
    {"name": "Gracious", "age": 10, "class": "Primary 5", "dream": "Wants to be a Teacher", "story": "Gracious is confident and focused. She loves English.", "total": 800000, "emoji": "👧🏾"},
]

tab1, tab2 = st.tabs(["🏠 Sponsor a Child", "💰 How to Pay"])

with tab1:
    st.header("Meet Our Hope Connect Kids")
    cols = st.columns(2)
    for i, child in enumerate(children):
        with cols[i % 2]:
            st.subheader(f"{child['emoji']} {child['name']}, {child['age']} years")
            st.write(f"**Class:** {child['class']}")
            st.write(f"**Dream:** {child['dream']}")
            st.write(child['story'])
            st.write(f"**Total: {child['total']:,} UGX / Term**")
            with st.expander(f"Sponsor {child['name']}"):
                st.write("Pay via MoMo, then send screenshot on WhatsApp.")
                st.write(f"Choose: Full Term {child['total']:,} UGX OR Food 210,000 UGX OR 1 Month Food 70,000 UGX")

with tab2:
    st.header("How to Pay - Mobile Money")
    st.write("**Names:** Tino Mary")
    st.write("**Reason:** hopeconnectkids")
    st.subheader("MTN MoMo")
    st.code("+256755453313")
    st.subheader("Airtel Money")
    st.code("+256789876277")
    st.link_button("📲 Send Screenshot on WhatsApp", "https://wa.me/256755453313?text=Hello%20Hope%20Connect%20Kids,%20I%20have%20paid%20for%20hopeconnectkids")

st.divider()
st.write("**Hope Connect Kids — Mbale** | +256755453313 / +256789876277")
