import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Student Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FC;
}
h1, h2, h3 {
    color: #173B70;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E1E8F0;
}
[data-testid="stSidebar"] {
    background-color: #EAF1FA;
}
</style>
""", unsafe_allow_html=True)

# LOAD DATASET
@st.cache_data
def load_data():
    return pd.read_csv("data/students.csv")

df = load_data()

# DATA ANALYSIS
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)
df["Percentage"] = df["Average"]

def calculate_performance(value):
    if value >= 90:
        return "Excellent"
    elif value >= 75:
        return "Good"
    elif value >= 60:
        return "Average"
    else:
        return "Needs Improvement"

df["Performance"] = df["Percentage"].apply(
    calculate_performance
)

# SIDEBAR
st.sidebar.title("📊 Student Analytics")
st.sidebar.write("Dashboard Filters")

selected_performance = st.sidebar.multiselect(
    "Select Performance",
    options=df["Performance"].unique(),
    default=df["Performance"].unique()
)

filtered_df = df[
    df["Performance"].isin(selected_performance)
]

st.sidebar.divider()
st.sidebar.info("Student Performance Analytics System")

# HEADER
st.title("📊 Student Performance Analytics")
st.write("Academic Performance Overview and Student Insights")

st.divider()

# KPI CARDS
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Students", len(filtered_df))

with col2:
    avg = filtered_df["Percentage"].mean()
    st.metric(
        "Class Average",
        f"{avg:.2f}%" if not filtered_df.empty else "N/A"
    )

with col3:
    top = filtered_df["Percentage"].max()
    st.metric(
        "Top Percentage",
        f"{top:.2f}%" if not filtered_df.empty else "N/A"
    )

with col4:
    excellent = len(
        filtered_df[
            filtered_df["Performance"] == "Excellent"
        ]
    )
    st.metric("Excellent Students", excellent)

st.divider()

# SUBJECT-WISE CHART
left, right = st.columns(2)

with left:
    st.subheader("📚 Subject-wise Average")

    if not filtered_df.empty:
        subject_data = pd.DataFrame({
            "Subject": ["Math", "Science", "English"],
            "Average Marks": [
                filtered_df["Math"].mean(),
                filtered_df["Science"].mean(),
                filtered_df["English"].mean()
            ]
        })

        fig = px.bar(
            subject_data,
            x="Subject",
            y="Average Marks",
            color="Subject",
            text_auto=".2f",
            title="Average Marks by Subject"
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            yaxis_range=[0, 100]
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No students match this filter.")

# PERFORMANCE PIE CHART
with right:
    st.subheader("🏆 Performance Distribution")

    if not filtered_df.empty:
        performance_data = (
            filtered_df["Performance"]
            .value_counts()
            .reset_index()
        )

        performance_data.columns = [
            "Performance", "Students"
        ]

        fig2 = px.pie(
            performance_data,
            names="Performance",
            values="Students",
            hole=0.5,
            title="Performance Categories"
        )

        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No students match this filter.")

st.divider()

# STUDENT SEARCH
st.subheader("🔍 Search Student")

search_name = st.text_input(
    "Enter student name",
    placeholder="Example: Aarav"
)

if search_name:
    search_result = filtered_df[
        filtered_df["Name"].str.contains(
            search_name,
            case=False,
            na=False
        )
    ]

    if not search_result.empty:
        st.dataframe(
            search_result.round(2),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No matching student found.")

st.divider()

# TOP AND LOWEST PERFORMERS
st.subheader("🏆 Student Performance Highlights")

if not filtered_df.empty:

    top_student = filtered_df.loc[
        filtered_df["Percentage"].idxmax()
    ]

    lowest_student = filtered_df.loc[
        filtered_df["Percentage"].idxmin()
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.success("🥇 Top Performing Student")
        st.write("Name:", top_student["Name"])
        st.write(
            "Percentage:",
            f"{top_student['Percentage']:.2f}%"
        )

    with col2:
        st.warning("📉 Student Needing Attention")
        st.write("Name:", lowest_student["Name"])
        st.write(
            "Percentage:",
            f"{lowest_student['Percentage']:.2f}%"
        )
else:
    st.info("No student records available.")

st.divider()

# STUDENT RECORDS
st.subheader("👨‍🎓 Student Records")

display_columns = [
    "Student_ID",
    "Name",
    "Math",
    "Science",
    "English",
    "Average",
    "Percentage",
    "Performance"
]

st.dataframe(
    filtered_df[display_columns].round(2),
    use_container_width=True,
    hide_index=True
)

# DOWNLOAD REPORT
st.divider()
st.subheader("📥 Download Student Report")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=csv_data,
    file_name="student_performance_report.csv",
    mime="text/csv"
)

# FOOTER
st.divider()

st.caption(
    "Student Performance Analytics | "
    "Developed using Python, Pandas, Streamlit and Plotly"
)

st.success("Dashboard loaded successfully!")