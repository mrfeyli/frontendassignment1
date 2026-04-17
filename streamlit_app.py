import streamlit as st
import requests

st.title("🛰️ EuroSAT Satellite Classifier")
st.write("Ladda upp en satellitbild (64x64) för att se markanvändning.")

# ÄNDRA DENNA till din AWS EC2 Publika IP eller domän
API_URL = "http://DIN-AWS-IP:8000/predict"

uploaded_file = st.file_uploader("Välj en bild...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    st.image(uploaded_file, caption='Uppladdad bild', use_column_width=True)
    
    if st.button('Analysera'):
        files = {"file": uploaded_file.getvalue()}
        response = requests.post(API_URL, files=files)
        
        if response.status_code == 200:
            result = response.json()
            st.success(f"Resultat: {result['prediction']}")
            st.info(f"Sannolikhet: {result['probability']:.2%}")
        else:
            st.error("Kunde inte nå backend-servern.")
