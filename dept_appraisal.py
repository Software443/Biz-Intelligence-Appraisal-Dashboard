import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =============================
# Load Data
# =============================
file_path = r"C:\Users\Hp\Documents\streamlit_appraisa_data.xlsx"
staff_df = pd.read_excel(file_path, sheet_name="Sheet1")
perf_df = pd.read_excel(file_path, sheet_name="Sheet2")

# =============================
# Page Config
# =============================
st.set_page_config(page_title="NASIDA Departmental Appraisal Dashboard", layout="wide")

# =============================
# Custom CSS for Sidebar KPI Cards
# =============================
st.markdown("""
    <style>
    .kpi-card {
        background-color: #1E1E1E;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 15px;
        color: white;
        font-weight: bold;
        box-shadow: 0px 2px 5px rgba(0,0,0,0.3);
    }
    .kpi-card h3 {
        font-size: 18px;
        margin-bottom: 5px;
        color: #00FFAA;
    }
    .kpi-value {
        font-size: 28px;
        color: #FFD700;
    }
    </style>
""", unsafe_allow_html=True)

# =============================
# Sidebar with Vertical KPI Cards
# =============================
with st.sidebar:
    # Filters
    year_filter = st.selectbox("📅 Select Year", sorted(perf_df["Year"].unique()))
    quarter_filter = st.selectbox("🗓 Select Quarter", sorted(perf_df["Quarter"].unique()))

    # Filter data
    perf_filtered = perf_df[(perf_df["Year"] == year_filter) & (perf_df["Quarter"] == quarter_filter)]

    # KPI Cards
    completed_activities = perf_filtered["Completed Act"].sum()
    target_activities = perf_filtered["Target Act"].sum()

    st.markdown(f"""
        <div class="kpi-card">
            <h3>Total Completed Activities</h3>
            <div class="kpi-value">{completed_activities}</div>
        </div>
        <div class="kpi-card">
            <h3>Total Target Activities</h3>
            <div class="kpi-value">{target_activities}</div>
        </div>
    """, unsafe_allow_html=True)

# =============================
# Title
# =============================
st.markdown(
    f"<h2 style='text-align:center;'>NASIDA DEPARTMENTAL APPRAISAL DASHBOARD</h2>"
    "<p style='text-align:center; color:gray;'>How the various units in the agency performed</p>",
    unsafe_allow_html=True
)

# =============================
# KPI Row
# =============================
total_workforce = staff_df["Total Workforce"].sum()
attrition_count = staff_df[staff_df["Attrition"] != "Current Employees"]["Total Workforce"].sum()
attrition_rate = (attrition_count / total_workforce) * 100
active_workforce = total_workforce - attrition_count
departments_count = staff_df["Department"].nunique()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Workforce", total_workforce)
col2.metric("Attrition Rate", f"{attrition_rate:.0f}%", int(attrition_count))
col3.metric("Active Workforce", active_workforce)
col4.metric("Departments", departments_count)

# =============================
# Middle Row Charts
# =============================
target_completed = perf_filtered.groupby("Department")[["Target Act", "Completed Act"]].sum().reset_index()
fig_target = go.Figure()
fig_target.add_bar(x=target_completed["Department"], y=target_completed["Target Act"], name="Target Act")
fig_target.add_bar(x=target_completed["Department"], y=target_completed["Completed Act"], name="Completed Act")
fig_target.update_layout(barmode="group", title="Target Act vs Completed Act")

# Placeholder for Actualized vs Announced
fig_invest = go.Figure()
fig_invest.add_bar(x=target_completed["Department"], y=target_completed["Completed Act"], name="Actualized")
fig_invest.add_bar(x=target_completed["Department"], y=target_completed["Target Act"], name="Announced")
fig_invest.update_layout(barmode="group", title="Actualized vs Announced Investments by Dept")

# Gender Distribution
gender_dist = staff_df.groupby("Gender")["Name of Staff"].count().reset_index()
fig_gender = px.bar(gender_dist, x="Gender", y="Name of Staff", title="Employee Distribution by Gender")

col5, col6, col7 = st.columns(3)
col5.plotly_chart(fig_target, use_container_width=True)
col6.plotly_chart(fig_invest, use_container_width=True)
col7.plotly_chart(fig_gender, use_container_width=True)

# =============================
# Bottom Row Charts
# =============================
# Ongoing Activities
ongoing_df = perf_filtered.groupby("Department")["Ongoing Act"].sum().reset_index()
fig_ongoing = px.bar(ongoing_df, x="Department", y="Ongoing Act", title="Ongoing Activities by Department")

# Stalled Activities
stalled_df = perf_filtered.groupby("Department")["Stalled Act"].sum().reset_index()
fig_stalled = px.line(stalled_df, x="Department", y="Stalled Act", title="Stalled Activities by Department", markers=True)

# Performance Ranking (Percentage)
ranking_df = perf_filtered.groupby("Department")["Ranking"].mean().reset_index()
ranking_df["Ranking"] = ranking_df["Ranking"] * 100
fig_rank = px.bar(ranking_df, x="Department", y="Ranking", text=ranking_df["Ranking"].map(lambda x: f"{x:.0f}%"),
                  title="Performance Ranking by Department")
fig_rank.update_traces(textposition="outside")

# Employees by Category (Treemap)
category_df = staff_df.groupby("CATEGORY")["Name of Staff"].count().reset_index()
fig_category = px.treemap(category_df, path=["CATEGORY"], values="Name of Staff", title="Employees by Category")

col8, col9, col10, col11 = st.columns(4)
col8.plotly_chart(fig_ongoing, use_container_width=True)
col9.plotly_chart(fig_stalled, use_container_width=True)
col10.plotly_chart(fig_rank, use_container_width=True)
col11.plotly_chart(fig_category, use_container_width=True)

# footer
st.markdown(
    """<p style='text-align:center; color:gray;'>🖥️ <em> Departmental Appraisal Dashboard  
Developed during my tenure at NASIDA  
Powered by Gabriel Simeon (Data Analyst & Developer)</em>
<br>📧 Email:<em>gabrielsimeon443@gmail.com</em> 
</p>""",
    unsafe_allow_html=True
)
# =============================
# End of the Streamlit App
# =============================
# This is the end of the Streamlit app for the NASIDA Departmental Appraisal Dashboard.
# You can run this app using the command: streamlit run dept_appraisal.py

