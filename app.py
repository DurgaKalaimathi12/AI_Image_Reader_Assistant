import streamlit as st
import base64
from main import extract_text
from main import ask_gemini

st.success ("Application started successfully")
with open("background.png", "rb") as image_file:
    encoded_image = base64.b64encode(image_file.read()).decode()

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{encoded_image}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    h1 {{
        color: white !important;
        text-align: center;
        font-size: 38px;
    }}
    h2 {{
            color: white !important;
            text-align: center;
            font-size: 20px;
        }}
    p {{
            color: white !important;
            text-align: center;
            font-size: 10px;
        }}
    .stButton button p {{
            color: black !important
    }}
    .stFileUploader button p {{
            color: black !important
    }}
    .stToast p {{
            color: black !important
    }}
    .stMarkdown h1,
    .stMarkdown h2,
    .stMarkdown h3,
    .stMarkdown h4 {{
        color: white !important;
    }}

    .stMarkdown p {{
        color: white !important;
    }}

    .stMarkdown li {{
    color: white !important;
    }}

    .stMarkdown strong {{
    color: white !important;
    }}

    .stMarkdown code {{
    color: #d8b4fe !important;
    }}

    .stSubheader p {{
        color: white !important;
    }}
    
    </style>
    """,
    unsafe_allow_html=True
)

st.title ("AI Image Reader and Debugging Assistant")
st.write ("Upload a error screenshot and ask AI to explain it")

uploaded_image = st.file_uploader (
    "Upload a screenshot",
    type = ["png", "jpg", "jpeg"]
)
question = st.text_input ("Ask your question")

if st.button("Submit"):
    st.toast("Image uploaded successfully!")
    if uploaded_image is not None:
        image_path = "images/" + uploaded_image.name
        with open(image_path, "wb") as file:
            file.write(uploaded_image.getbuffer())
        # st.write("Your question: ", question)
        extracted_text = extract_text(image_path)
        ai_response= ask_gemini (extracted_text, question)

        # st.subheader ("AI Assistant Response")
        # st.write (ai_response.text)
        with st.container (border = True):
            st.subheader ("AI Analysis")
            st.markdown (ai_response.text)
    else:
        st.warning ("Please upload an image first")