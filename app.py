import streamlit as st
import os
from notes_generator import generate_notes
from pdf_builder import build_pdf
from notes_generator import generate_notes

st.set_page_config(page_title="AI Notes PDF Generator", layout="centered")

st.title("📘 Unlimited Notes → PDF Generator")

topic = st.text_input("Enter Topic")
level = st.selectbox("Select Level", ["School", "College", "Competitive"])
detail = st.selectbox("Detail Level", ["Short", "Medium", "Extreme"])

if st.button("Generate PDF Notes"):
    if topic.strip() == "":
        st.error("Please enter a topic ❌")
    else:
        st.info("Generating detailed notes... please wait ⏳")

        notes = generate_notes(topic, level, detail)

        os.makedirs("outputs", exist_ok=True)
        file_path = f"outputs/{topic.replace(' ', '_')}_notes.pdf"

        build_pdf(notes, file_path)

        st.success("PDF Generated Successfully 🎉")

        with open(file_path, "rb") as f:
            st.download_button(
                label="Download PDF",
                data=f,
                file_name=os.path.basename(file_path),
                mime="application/pdf"
            )
