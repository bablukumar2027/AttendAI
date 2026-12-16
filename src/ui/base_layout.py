
import streamlit as st


def style_background_home():

    st.markdown("""
        <style>

            .stApp {
                background: #5865F2 !important;
            }

            .stApp div[data-testid="stColumn"] {
                background-color: #E0E3FF !important;
                padding: 2.5rem !important;
                border-radius: 2rem !important;
            }

        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():

    st.markdown("""
        <style>

            .stApp {
                background: #E0E3FF !important;
                color: #1F2937 !important;
            }

        </style>
    """, unsafe_allow_html=True)


def style_base_layout():

    st.markdown("""
        <style>

            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');


            /* Hide Streamlit top bar */

            #MainMenu, footer, header {
                visibility: hidden;
            }


            /* Main Layout */

            .block-container {
                padding-top: 1.5rem !important;
            }


            /* Global Text Color */

            .stApp {
                color: #1F2937 !important;
            }

            [data-testid="stMarkdownContainer"] {
                color: #1F2937 !important;
            }


            /* Headings */

           h1 {
    font-family: 'Poppins', sans-serif !important;
    font-size: 3.2rem !important;
    font-weight: 800 !important;
    line-height: 1.2 !important;
    letter-spacing: -1.8px !important;
    margin-bottom: 0.5rem !important;
    color: #111827 !important;
}

h2 {
    font-family: 'Poppins', sans-serif !important;
    font-size: 2.1rem !important;
    font-weight: 700 !important;
    line-height: 1.3 !important;
    letter-spacing: -0.8px !important;
    margin-bottom: 0.5rem !important;
    color: #1F2937 !important;
}

            h3, h4, h5, h6 {
                font-family: 'Outfit', sans-serif !important;
                color: #1F2937 !important;
            }


            /* Paragraphs */

           

               p, label {
                            font-family: 'Outfit', sans-serif !important;
                            font-weight: 500 !important;
                            color: var(--text-color) !important;
                            text-shadow: 0px 1px 3px rgba(128, 128, 128, 0.25) !important;
                        }

                    /* White Background */
                    .light-theme p,
                    .light-theme label {
                        color: white !important;
                        text-shadow: none !important;
                    }

                    /* Black Background */
                    .dark-theme p,
                    .dark-theme label {
                        color: white !important;
                        text-shadow: 0px 1px 4px rgba(128, 128, 128, 0.7) !important;
                    }



            /* Buttons - Primary */

            button {
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }


            /* Secondary Buttons */

            button[kind="secondary"] {
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }


            /* Tertiary Buttons */

            button[kind="tertiary"] {
                border-radius: 1.5rem !important;
                background-color: #FFCCCB!important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }


            /* Button Hover Effect */

            button:hover {
                transform: scale(1.05);
            }


            /* Input Fields */

            input, textarea {
                color: #1F2937 !important;
                background-color: #FFFFFF !important;
            }


            /* Select Box */

            [data-testid="stSelectbox"] {
                color: #1F2937 !important;
            }


        </style>
    """, unsafe_allow_html=True)
