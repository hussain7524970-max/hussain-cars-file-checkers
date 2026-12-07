import streamlit as st
import webbrowser

st.set_page_config(page_title="Hussain Cars File Checkers", page_icon="🚗")

# --- HEADER ---
st.title("🚗 Hussain Cars File Checkers")
st.write("**Multan Ka Bharosa - Asli File, Asli Record**")
st.write("---")
st.write("**Owner:** Wasim Abbas")
st.write("**Contact / WhatsApp:** 03004501601")
st.write("**Address:** Multan")

# WhatsApp Button
st.link_button("📱 WhatsApp Par Rabta Karain - Wasim Abbas", "https://wa.me/923004501601")

st.write("---")

# --- PAGE 1 ---
st.header("PAGE 1 - Live Excise Check")
st.write("Hum jhoota record nahi dikhatay. Asli record sirf sarkari website par milta hai.")

gari_no = st.text_input("Gari Ka Number Likhen - Jaise LEA-123")
reg_date = st.date_input("Registration Date (Smart Card se dekh kar likhain)")

if st.button("ASLI EXCISE WEBSITE KHOLO - LIVE CHECK KARO"):
    if gari_no:
        st.success(f"Ab Excise ki website par {gari_no} likhain aur check karain.")
        st.link_button("Excise Website Kholo", "https://mtmis.excise.punjab.gov.pk/")
    else:
        st.warning("Pehle Gari ka Number likhain.")