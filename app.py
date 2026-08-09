import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Student Performance EDA",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.title("📊 Student Performance EDA Dashboard")
st.write(
    "Explore student performance using study hours, attendance, "
    "and marks."
)

# -----------------------------
# Load dataset
# -----------------------------
df = pd.read_csv("data/students.csv")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Filters")

gender_options = ["All"] + sorted(df["Gender"].unique().tolist())

selected_gender = st.sidebar.selectbox(
    "Select Gender",
    gender_options
)

if selected_gender != "All":
    filtered_df = df[df["Gender"] == selected_gender]
else:
    filtered_df = df

# -----------------------------
# Key Metrics
# -----------------------------
st.subheader("📌 Key Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Students",
        len(filtered_df)
    )

with col2:
    st.metric(
        "Average Marks",
        round(filtered_df["Marks"].mean(), 2)
    )

with col3:
    st.metric(
        "Average Attendance",
        f"{filtered_df['Attendance'].mean():.2f}%"
    )

with col4:
    st.metric(
        "Average Study Hours",
        round(filtered_df["StudyHours"].mean(), 2)
    )

# -----------------------------
# Study Hours vs Marks
# -----------------------------
st.subheader("📈 Study Hours vs Marks")

fig1, ax1 = plt.subplots()

ax1.scatter(
    filtered_df["StudyHours"],
    filtered_df["Marks"]
)

ax1.set_xlabel("Study Hours")
ax1.set_ylabel("Marks")
ax1.set_title("Study Hours vs Marks")

st.pyplot(fig1)

# -----------------------------
# Attendance vs Marks
# -----------------------------
st.subheader("📈 Attendance vs Marks")

fig2, ax2 = plt.subplots()

ax2.scatter(
    filtered_df["Attendance"],
    filtered_df["Marks"]
)

ax2.set_xlabel("Attendance (%)")
ax2.set_ylabel("Marks")
ax2.set_title("Attendance vs Marks")

st.pyplot(fig2)

# -----------------------------
# Marks by Gender
# -----------------------------
st.subheader("📊 Average Marks by Gender")

gender_marks = filtered_df.groupby("Gender")["Marks"].mean()

st.bar_chart(gender_marks)

# -----------------------------
# Student Data
# -----------------------------
st.subheader("📋 Student Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# -----------------------------
# Correlations
# -----------------------------
st.subheader("🔎 Correlation Analysis")

study_corr = filtered_df["StudyHours"].corr(
    filtered_df["Marks"]
)

attendance_corr = filtered_df["Attendance"].corr(
    filtered_df["Marks"]
)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Study Hours ↔ Marks",
        round(study_corr, 2)
    )

with col2:
    st.metric(
        "Attendance ↔ Marks",
        round(attendance_corr, 2)
    )

# -----------------------------
# Findings
# -----------------------------
st.subheader("💡 Key Findings")

if study_corr > 0.7:
    st.success(
        "Study hours have a strong positive relationship with marks."
    )
elif study_corr > 0.3:
    st.info(
        "Study hours have a moderate positive relationship with marks."
    )
else:
    st.warning(
        "Study hours have a weak relationship with marks."
    )

if attendance_corr > 0.7:
    st.success(
        "Attendance has a strong positive relationship with marks."
    )
elif attendance_corr > 0.3:
    st.info(
        "Attendance has a moderate positive relationship with marks."
    )
else:
    st.warning(
        "Attendance has a weak relationship with marks."
    )

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "Student Performance EDA | Built with Python, Pandas, "
    "Matplotlib and Streamlit"
)