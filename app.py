
import streamlit as st
import fitz

# Page configuration
st.set_page_config(
    page_title="StudyPilot AI",
    page_icon="📚",
    layout="wide"
)

# Website heading
st.title("📚 StudyPilot AI")
st.subheader("Your Personal AI Learning Assistant")

st.write(
    "Upload your study materials and make learning easier."
)

st.divider()

# PDF upload section
st.header("📄 Upload Your Study Material")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"],
    key="study_pdf_uploader"
)

# Process uploaded PDF
if uploaded_file is not None:

    try:
        pdf_document = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        extracted_text = ""

        for page in pdf_document:
            extracted_text += page.get_text()

        st.success("PDF uploaded successfully!")

        st.write(f"Total pages: {len(pdf_document)}")

        if extracted_text.strip():

            st.subheader("Extracted Document Text")

            st.text_area(
                "Your PDF Content",
                extracted_text,
                height=350
            )

        else:
            st.warning(
                "No readable text found. "
                "This may be a scanned PDF."
            )

        pdf_document.close()

    except Exception as error:
        st.error(f"Error reading PDF: {error}")
