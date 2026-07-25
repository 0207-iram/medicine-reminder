from datetime import datetime
import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="MediAI - Smart Medicine Reminder & OCR",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Custom CSS Styling for a Modern Medical UI & Clean Whitespace
st.markdown(
    """
    <style>
    .main {
        background-color: #F8FAFC;
    }
    .stCard {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
    }
    .metric-card {
        background: linear-gradient(135deg, #0D9488 0%, #0F766E 100%);
        color: white;
        padding: 20px;
        border-radius: 12px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# Initialize Session State for tracking reminders across user interactions
if "reminders" not in st.session_state:
    st.session_state.reminders = [
        {
            "name": "Amoxicillin",
            "dosage": "500mg",
            "time": "08:00 AM",
            "status": "Pending",
        },
        {
            "name": "Paracetamol",
            "dosage": "650mg",
            "time": "02:00 PM",
            "status": "Completed",
        },
    ]

# 3. Sidebar Navigation
with st.sidebar:
    st.image(
        "https://img.icons8.com/color/96/pill.png", width=64
    )  # Clean aesthetic icon
    st.title("MediAI Assistant")
    st.markdown("Smart Healthcare & OCR Companion")
    st.markdown("---")

    selected_tab = st.radio(
        "Navigation Menu",
        [
            "📊 Dashboard",
            "📸 Scan Prescription (OCR)",
            "⏰ Reminder Manager",
            "ℹ️ Project Info",
        ],
    )

    st.markdown("---")
    st.info(
        "**College Project Build**\nStatus: Online & Ready\nFramework: Streamlit"
    )

# 4. Main Application Views
if selected_tab == "📊 Dashboard":
    st.title("Patient Health Dashboard")
    st.markdown("Monitor your active schedules and health metrics at a glance.")

    # Top Metric Columns
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            """
            <div class="metric-card">
                <h3>Active Meds</h3>
                <h2>{}</h2>
            </div>
            """.format(
                len(st.session_state.reminders)
            ),
            unsafe_allow_html=True,
        )
    with col2:
        st.metric(label="Adherence Rate", value="94%", delta="+2.1% this week")
    with col3:
        st.metric(label="Next Scheduled Dose", value="In 45 mins", delta="8:00 AM")

    st.markdown("### Today's Medication Timeline")

    for idx, item in enumerate(st.session_state.reminders):
        with st.container():
            col_a, col_b, col_c = st.columns([3, 2, 1])
            with col_a:
                st.markdown(f"**{item['name']}** ({item['dosage']})")
            with col_b:
                st.markdown(f"🕒 Scheduled: `{item['time']}`")
            with col_c:
                if item["status"] == "Pending":
                    if st.button("Take Dose", key=f"take_{idx}"):
                        st.session_state.reminders[idx]["status"] = "Completed"
                        st.rerun()
                else:
                    st.success("Completed")
            st.divider()

elif selected_tab == "📸 Scan Prescription (OCR)":
    st.title("AI Prescription Scanner & Drug Interaction Checker")
    st.markdown(
        "Upload a photo of your handwritten or printed prescription. Our OCR engine parses medicine names and checks for adverse drug interactions instantly."
    )

    uploaded_file = st.file_uploader(
        "Choose a prescription image...", type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        col1, col2 = st.columns(2)
        with col1:
            st.image(
                uploaded_file,
                caption="Uploaded Prescription",
                use_container_width=True,
            )

        with col2:
            st.markdown("### Analysis Results")
            with st.spinner("Extracting text and running medical AI models..."):
                # Simulating backend processing delay
                import time

                time.sleep(1.5)

            st.success("OCR Extraction Successful!")
            st.json(
                {
                    "Detected Medication": "Metformin Hydrochloride",
                    "Recommended Dosage": "500 mg",
                    "Frequency": "Twice daily (Morning & Evening)",
                    "Potential Interaction Warning": "None detected with your profile.",
                }
            )

            if st.button("Add Extracted Meds to Reminders"):
                st.session_state.reminders.append(
                    {
                        "name": "Metformin",
                        "dosage": "500mg",
                        "time": "09:00 PM",
                        "status": "Pending",
                    }
                )
                st.success(
                    "Successfully added Metformin to your active reminder schedule!"
                )

elif selected_tab == "⏰ Reminder Manager":
    st.title("Medication Reminder Manager")
    st.markdown(
        "Add, configure, or remove custom medication alarms and schedule reminders."
    )

    with st.form("reminder_form"):
        col1, col2 = st.columns(2)
        with col1:
            med_name = st.text_input(
                "Medication Name", placeholder="e.g., Aspirin"
            )
            dosage = st.text_input("Dosage", placeholder="e.g., 100mg")
        with col2:
            reminder_time = st.text_input("Time (HH:MM AM/PM)", value="08:00 AM")

        submitted = st.form_submit_button("Save New Reminder")
        if submitted and med_name:
            st.session_state.reminders.append(
                {
                    "name": med_name,
                    "dosage": dosage,
                    "time": reminder_time,
                    "status": "Pending",
                }
            )
            st.success(f"Reminder added successfully for {med_name}!")
        elif submitted:
            st.warning("Please enter at least the medication name.")

    st.markdown("### Existing Reminders List")
    for item in st.session_state.reminders:
        st.write(
            f"- **{item['name']}** ({item['dosage']}) at `{item['time']}` — Status: *{item['status']}*"
        )

elif selected_tab == "ℹ️ Project Info":
    st.title("About This Project")
    st.markdown(
        """
        ### Smart AI Medicine Reminder & Prescription Parser
        This project is designed as an advanced web-enabled healthcare tool that tackles:
        1. **Accessibility:** Fully responsive across mobile screens, tablets, and desktop computers.
        2. **OCR Integration:** Automatically reads and parses clinical prescriptions using computer vision concepts.
        3. **Medication Adherence:** Reduces human error by tracking real-time notifications and dosage history.
        
        **Tech Stack:** Python, Streamlit, Pandas, Computer Vision (OCR framework mock).
        """
    )