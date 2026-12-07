''' # StreamDash — Interactive Data & Media Dashboard

**StreamDash** is a multi-module web application built with **Python** and **Streamlit** that combines interactive CSV data analytics, real-time media inspection, and stateful task management into a single unified interface.

## Key Features
* **Sales & Performance Data Explorer:** Upload custom CSV datasets or analyze built-in sample data with dynamic multi-select filtering, live KPI metric cards (Total Revenue, Units Sold, Average Order Value), automated bar chart visualizations, and one-click CSV report exports.
* **Image & Media Viewer:** Upload JPG/PNG files to inspect file metadata (filename and size in KB), apply custom captions, and dynamically resize previews using interactive sliders.
* **Stateful Task Tracker:** Built with `st.session_state` and `st.form` to add, persist, and delete daily workflow tasks across Streamlit script reruns without an external database.

## Tech Stack
* **Language:** Python 3.11
* **Framework:** Streamlit
* **Data Processing:** Pandas, NumPy

## How to Run Locally
```bash
git clone [https://github.com/1Shardulrawat/streamdash-analytics.git](https://github.com/1Shardulrawat/streamdash-analytics.git)
cd streamdash-analytics
pip install -r requirements.txt
streamlit run app.py  ''''


import streamlit as st
import pandas as pd
import numpy as np

# 1. Page Configuration
st.set_page_config(
    page_title="Interactive Data & Media Dashboard",
    page_icon="📊",
    layout="wide"
)

# Initialize Session State for Task Tracker
if "tasks" not in st.session_state:
    st.session_state.tasks = ["Setup Streamlit environment", "Build data dashboard"]

# 2. Sidebar Controls
st.sidebar.header("Navigation & Settings")
page = st.sidebar.radio(
    "Choose a Section:",
    ["📈 Data Explorer", "🖼️ Image & Media Viewer", "✅ Task Manager"]
)

st.sidebar.markdown("---")
st.sidebar.info("Built with Streamlit & Python")

# ==========================================
# SECTION 1: DATA EXPLORER & ANALYTICS
# ==========================================
if page == "📈 Data Explorer":
    st.title("📈 Sales & Performance Data Explorer")
    st.write("Upload your own CSV file or explore generated sample data.")

    uploaded_file = st.file_uploader("Upload a CSV file (Optional)", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("Custom CSV loaded successfully!")
    else:
        # Generate sample dataset
        np.random.seed(42)
        df = pd.DataFrame({
            "City": np.random.choice(["Varanasi", "Lucknow", "Noida", "Bengaluru"], 50),
            "Category": np.random.choice(["Electronics", "Networking", "Cloud Services"], 50),
            "Revenue": np.random.randint(5000, 50000, 50),
            "Units_Sold": np.random.randint(1, 25, 50)
        })

    # Key Metrics Row
    col1, col2, col3 = st.columns(3)
    if "Revenue" in df.columns and "Units_Sold" in df.columns:
        col1.metric("Total Revenue", f"₹{df['Revenue'].sum():,}")
        col2.metric("Total Units Sold", f"{df['Units_Sold'].sum():,}")
        col3.metric("Average Order Value", f"₹{df['Revenue'].mean():,.2f}")

    st.markdown("---")

    # Interactive Filter (if default columns exist)
    if "City" in df.columns:
        selected_cities = st.multiselect(
            "Filter by City:",
            options=df["City"].unique(),
            default=df["City"].unique()
        )
        filtered_df = df[df["City"].isin(selected_cities)]
    else:
        filtered_df = df

    # Data Table & Chart Side-by-Side
    left_col, right_col = st.columns([1.2, 1])
    with left_col:
        st.subheader("Filtered Dataset")
        st.dataframe(filtered_df, use_container_width=True)

    with right_col:
        st.subheader("Revenue Breakdown")
        if "City" in filtered_df.columns and "Revenue" in filtered_df.columns:
            chart_data = filtered_df.groupby("City")["Revenue"].sum()
            st.bar_chart(chart_data)

    # Download Filtered Data
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download Filtered CSV",
        data=csv_data,
        file_name="filtered_report.csv",
        mime="text/csv"
    )

# ==========================================
# SECTION 2: IMAGE & MEDIA VIEWER
# ==========================================
elif page == "🖼️ Image & Media Viewer":
    st.title("🖼️ Image Upload & Preview Studio")
    st.write("Upload any JPG or PNG image to inspect its details and preview it.")

    img_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    caption_text = st.text_input("Enter Image Caption:", value="Uploaded Preview")
    img_width = st.slider("Adjust Image Width (px):", min_value=200, max_value=900, value=500)

    if img_file is not None:
        st.image(img_file, caption=caption_text, width=img_width)
        st.write(f"**File Name:** `{img_file.name}` | **Size:** `{img_file.size / 1024:.1f} KB`")
    else:
        st.warning("Upload an image above to preview it here.")

# ==========================================
# SECTION 3: INTERACTIVE TASK MANAGER
# ==========================================
elif page == "✅ Task Manager":
    st.title("✅ Session State Task Tracker")
    st.write("Demonstrates how `st.session_state` preserves data across Streamlit reruns.")

    with st.form("task_form", clear_on_submit=True):
        new_task = st.text_input("Add a new task:")
        submitted = st.form_submit_button("Add Task")
        if submitted and new_task.strip():
            st.session_state.tasks.append(new_task.strip())
            st.toast("Task added!")

    st.subheader("Your Current Tasks:")
    for idx, task in enumerate(st.session_state.tasks):
        col_a, col_b = st.columns([4, 1])
        col_a.write(f"{idx + 1}. {task}")
        if col_b.button("Delete", key=f"del_{idx}"):
            st.session_state.tasks.pop(idx)
            st.rerun()
