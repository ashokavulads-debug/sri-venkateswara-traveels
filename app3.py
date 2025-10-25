import streamlit as st
import os
import urllib.parse
from datetime import date

# -------------------- PAGE SETUP --------------------
st.set_page_config(page_title="🚗 శ్రీ వెంకటేశ్వర ట్రాన్స్పోర్ట్ & ట్రావెల్స్", layout="wide")
st.title("🚐 శ్రీ వెంకటేశ్వర ట్రాన్స్పోర్ట్ & ట్రావెల్స్ — Online Vehicle Booking")

st.markdown("""
Welcome to **శ్రీ వెంకటేశ్వర ట్రాన్స్పోర్ట్ & ట్రావెల్స్**, Chandarlapadu, Andhra Pradesh 🚗  
We provide safe and reliable vehicles for local and long-distance trips.  
View our vehicles below and **book online easily**!
""")

# -------------------- OWNER DETAILS --------------------
owner_name = "Pothuraju Veerababu"
owner_phone = "919701978085"   # include 91 for India code
owner_email = "poturajuveerababu@gmail.com"
owner_address = "Chandarlapadu, NTR District, Andhra Pradesh, India"

st.sidebar.header("🧑‍💼 Owner Information")
st.sidebar.write(f"**Name:** {owner_name}")
st.sidebar.write(f"**Phone:** +{owner_phone}")
st.sidebar.write(f"**Email:** {owner_email}")
st.sidebar.write(f"**Address:** {owner_address}")

# -------------------- VEHICLES --------------------
folder = os.path.dirname(__file__)
vehicles = [
    ("Swift Car", "vehicle1.jpg"),
    ("Force Toofan", "vehicle2.jpg"),
    ("Ashok Leyland Bus", "vehicle3.jpg"),
    ("Tata INTRA", "vehicle4.jpg"),
    ("Tavera", "vehicle5.jpg"),
    ("CIAZ", "vehicle6.jpg"),
]

st.markdown("## 🚗 Our Vehicle Gallery")

# -------------------- DISPLAY VEHICLES (IMAGES ONLY) --------------------
for name, img_file in vehicles:
    st.markdown(f"### 🚘 {name}")
    img_path = os.path.join(folder, img_file)
    if os.path.exists(img_path):
        st.image(img_path, caption=name, use_container_width=True)
    else:
        st.warning(f"❌ {name} image not found")

st.divider()

# -------------------- SINGLE BOOKING FORM --------------------
st.markdown("## 📝 Vehicle Booking Form")

# Initialize session state for form fields
if "form_submitted" not in st.session_state:
    st.session_state.form_submitted = False

def clear_form():
    """Reset all form fields."""
    st.session_state.user_name = ""
    st.session_state.user_phone = ""
    st.session_state.destination = ""
    st.session_state.selected_vehicle = vehicles[0][0]
    st.session_state.form_submitted = False

# Create the form
with st.form(key="booking_form", clear_on_submit=True):
    user_name = st.text_input("Your Name", key="user_name")
    user_phone = st.text_input("Your Phone", key="user_phone")
    travel_date = st.date_input("Select Travel Date", value=date.today())
    destination = st.text_input("Destination", key="destination")
    selected_vehicle = st.selectbox("Select Vehicle", [v[0] for v in vehicles], key="selected_vehicle")

    submit = st.form_submit_button("📞 Send Booking via WhatsApp")

    if submit:
        if user_name and user_phone and destination:
            msg = (
                f"Hello {owner_name},\n"
                f"I would like to book *{selected_vehicle}* from Srivekatewaara Travels.\n\n"
                f"👤 Name: {user_name}\n"
                f"📱 Phone: {user_phone}\n"
                f"📅 Date: {travel_date}\n"
                f"📍 Destination: {destination}\n\n"
                f"Please confirm availability. Thank you!"
            )
            whatsapp_url = f"https://wa.me/{owner_phone}?text={urllib.parse.quote(msg)}"
            st.markdown(f"[✅ Open WhatsApp and Send Booking]({whatsapp_url})", unsafe_allow_html=True)
            st.success("✅ Booking details sent successfully! You can book another vehicle now.")
            clear_form()
        else:
            st.error("⚠️ Please fill all details before booking.")

st.divider()

# -------------------- GOOGLE MAP --------------------
st.markdown("## 📍 Our Location")
st.markdown("""
<iframe 
src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3826.455307454222!2d80.4265!3d16.7471!2m3!1f0!2f0!3f0!
3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3a35d37f8a71b011%3A0x3f86f0b5ab2b4053!2sChandarlapadu%2C%20Andhra%20Pradesh!
5e0!3m2!1sen!2sin!4v1696000000000!5m2!1sen!2sin" 
width="100%" height="400" style="border:0;" allowfullscreen="" loading="lazy">
</iframe>
""", unsafe_allow_html=True)

st.success("✅ App ready — Select a vehicle, fill the form & send booking directly on WhatsApp!")
