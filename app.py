import streamlit as st

# --- PAGE SETUP ---
st.set_page_config(page_title="Hope Connect Kids", page_icon="💛", layout="wide")
st.image("logo.png", width=250)
# --- COLORS: Blue + Orange + White (Hope Connect Kids) ---
st.markdown("""
<style>
.main { background-color: white; }
h1, h2, h3 { color: #0B3D91; }
.stButton>button { background-color: #FF7A00; color: white; font-weight: bold; border-radius: 10px; width: 100%; }
.child-card { background: #F2F6FF; padding: 20px; border-radius: 15px; border-left: 5px solid #FF7A00; }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.title("💛 Hope Connect Kids")
st.subheader("Connecting Hope. Restoring Dignity.")
st.write("WASH • Nutrition • Health • Education | Uganda")
st.divider()

# --- CHILDREN DATA ---
children = [
    {
        "name": "Moses",
        "age": 7,
        "class": "Primary 2",
        "dream": "Wants to be a Teacher",
        "story": "Moses is a bright and disciplined boy. He loves learning and never misses class when he has support.",
        "fees": 350000, "uniform": 150000, "books": 90000, "food": 210000, "total": 800000,
        "emoji": "👦🏾"
    },
    {
        "name": "Elizabeth",
        "age": 4,
        "class": "Middle Class",
        "dream": "Wants to be a Nurse",
        "story": "Elizabeth is a sweet and cheerful little girl. She loves singing and drawing at school.",
        "fees": 300000, "uniform": 120000, "books": 60000, "food": 210000, "total": 690000,
        "emoji": "👧🏾"
    },
    {
        "name": "Angela",
        "age": 10,
        "class": "Primary 5",
        "dream": "Wants to be a Doctor",
        "story": "Angela is hardworking and kind. She helps her friends with homework and dreams big.",
        "fees": 350000, "uniform": 150000, "books": 90000, "food": 210000, "total": 800000,
        "emoji": "👧🏾"
    },
    {
        "name": "Gracious",
        "age": 10,
        "class": "Primary 5",
        "dream": "Wants to be a Teacher",
        "story": "Gracious is confident and focused. She loves English and reading story books.",
        "fees": 350000, "uniform": 150000, "books": 90000, "food": 210000, "total": 800000,
        "emoji": "👧🏾"
    },
]

# --- TABS LIKE AN APP ---
tab1, tab2, tab3 = st.tabs(["🏠 Sponsor a Child", "💰 How to Pay", "📢 Updates"])

with tab1:
    st.header("Meet Our Hope Connect Kids")
    st.write("Choose a child to sponsor. You will receive a photo, receipt, and school report.")
    
    cols = st.columns(2)
    for i, child in enumerate(children):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="child-card">
                <h2>{child['emoji']} {child['name']}, {child['age']} years</h2>
                <p><b>Class:</b> {child['class']}</p>
                <p><b>Dream:</b> {child['dream']}</p>
                <p>{child['story']}</p>
                <p><b>School Fees:</b> {child['fees']:,} UGX<br>
                <b>Uniform:</b> {child['uniform']:,} UGX<br>
                <b>Books:</b> {child['books']:,} UGX<br>
                <b>Food (3 months):</b> {child['food']:,} UGX</p>
                <h3>Total: {child['total']:,} UGX / Term</h3>
            </div>
            """, unsafe_allow_html=True)
            
            # Sponsor Form
            with st.expander(f"Sponsor {child['name']}"):
                sponsor_name = st.text_input(f"Your Name", key=f"name_{child['name']}")
                sponsor_phone = st.text_input(f"Your WhatsApp", key=f"phone_{child['name']}")
                option = st.selectbox("Choose Package", 
                    [f"Full Term - {child['total']:,} UGX", 
                     f"School Package - {child['fees']+child['uniform']+child['books']:,} UGX",
                     "Food Only (3 months) - 210,000 UGX",
                     "One Month Food - 70,000 UGX"], key=f"opt_{child['name']}")
                if st.button(f"I Want To Sponsor {child['name']}", key=f"btn_{child['name']}"):
                    st.success(f"Thank you {sponsor_name}! Please pay via MoMo and send screenshot to WhatsApp.")
                    st.info(f"WhatsApp: +256755453313 — Mention: hopeconnectkids + {child['name']}")

with tab2:
    st.header("How to Pay - Mobile Money")
    st.write("**Names for Payment:** Tino Mary")
    st.write("**Reason / Reference:** `hopeconnectkids`")
    st.write("---")
    st.subheader("MTN MoMo")
    st.code("+256755453313", language="text")
    st.subheader("Airtel Money")
    st.code("+256789876277", language="text")
    st.write("---")
    st.warning("After paying, please send screenshot on WhatsApp to +256755453313 with child's name.")
    st.link_button("📲 Send Screenshot on WhatsApp", "https://wa.me/256755453313?text=Hello%20Hope%20Connect%20Kids,%20I%20have%20paid%20for%20hopeconnectkids")

with tab3:
    st.header("Sponsor Updates")
    st.write("Every sponsor receives: Photo in uniform, Fees receipt, Report card, Monthly food photo.")
    st.info("Updates for Moses, Elizabeth, Angela & Gracious will appear here after first sponsorship.")
    st.write("**Our Promise:** No cash to guardians. Fees paid directly to school. Food delivered to home.")

# --- FOOTER ---
st.divider()
st.write("**Hope Connect Kids** | Contact: +256755453313 / +256789876277")
st.write("Vision: A world where every child grows up healthy, nourished, educated, and connected.")
