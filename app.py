import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================================
# 1. PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Employee Analytics",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================
# 2. CUSTOM UI DESIGN
# =========================================

st.markdown("""
<style>
    .stApp {
        background: #f4f7fc;
    }

    [data-testid="stSidebar"] {
        background: #14213d;
    }

    [data-testid="stSidebar"] * {
        color: #ffffff;
    }

    .main-title {
        font-size: 34px;
        font-weight: 800;
        color: #172554;
        margin-bottom: 2px;
    }

    .sub-title {
        color: #64748b;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .welcome-card {
        background: linear-gradient(120deg, #1d4ed8, #6d28d9);
        padding: 25px;
        border-radius: 18px;
        color: white;
        margin-bottom: 22px;
    }

    .welcome-card h2 {
        color: white;
        margin: 0;
    }

    .welcome-card p {
        color: #e0e7ff;
        margin-bottom: 0;
    }

    div[data-testid="stMetric"] {
        background: white;
        padding: 20px 18px;
        border-radius: 15px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 12px rgba(15,23,42,0.05);
    }

    div[data-testid="stMetricLabel"] {
        color: #64748b;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #172554;
    }

    .section-heading {
        color: #172554;
        font-size: 23px;
        font-weight: 750;
        margin-top: 10px;
        margin-bottom: 15px;
    }

    .employee-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #e2e8f0;
        margin-bottom: 10px;
    }

    .employee-name {
        font-size: 20px;
        font-weight: bold;
        color: #172554;
    }

    .salary-value {
        font-size: 27px;
        font-weight: 800;
        color: #15803d;
    }

    .small-label {
        color: #64748b;
        font-size: 13px;
    }

    div[data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
    }

    .footer {
        text-align: center;
        color: #64748b;
        padding: 20px;
    }
</style>
""", unsafe_allow_html=True)

# =========================================
# 3. LOAD DATA
# =========================================

file_path = Path(__file__).parent / "employees.csv"

st.sidebar.markdown("# 👥 EmployeeHub")
st.sidebar.caption("EMPLOYEE ANALYTICS PLATFORM")
st.sidebar.divider()

try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    st.error("employees.csv nahi mili. Ise main.py ke same folder mein rakho.")
    st.stop()
except Exception as e:
    st.error(f"CSV read karne mein problem: {e}")
    st.stop()

# =========================================
# 4. VALIDATE AND CLEAN DATA
# =========================================

required_columns = [
    "Employee_ID", "Name", "Age", "Gender",
    "Department", "Salary", "Experience"
]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    st.error(f"CSV mein required columns missing hain: {missing}")
    st.stop()

df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Experience"] = pd.to_numeric(df["Experience"], errors="coerce")

df["Name"] = df["Name"].fillna("Unknown").astype(str)
df["Department"] = df["Department"].fillna("Unknown").astype(str)
df["Gender"] = df["Gender"].fillna("Unknown").astype(str)

df = df.dropna(subset=["Salary"])

if df.empty:
    st.error("CSV mein valid salary data nahi hai.")
    st.stop()

# =========================================
# 5. SIDEBAR FILTERS
# =========================================

st.sidebar.markdown("### 🔍 Find Employees")

search = st.sidebar.text_input(
    "Search by name or ID",
    placeholder="e.g. Aarav or 101"
)

departments = sorted(df["Department"].unique())

selected_departments = st.sidebar.multiselect(
    "🏢 Department",
    departments,
    default=departments
)

genders = sorted(df["Gender"].unique())

selected_genders = st.sidebar.multiselect(
    "👤 Gender",
    genders,
    default=genders
)

min_salary = int(df["Salary"].min())
max_salary = int(df["Salary"].max())

if min_salary < max_salary:
    salary_range = st.sidebar.slider(
        "💰 Salary range (₹)",
        min_value=min_salary,
        max_value=max_salary,
        value=(min_salary, max_salary),
        step=1000 if max_salary - min_salary >= 1000 else 1
    )
else:
    salary_range = (min_salary, max_salary)
    st.sidebar.caption(f"Salary: ₹{min_salary:,}")

st.sidebar.divider()
st.sidebar.caption("EmployeeHub • Analytics Dashboard")

# =========================================
# 6. FILTER DATA
# =========================================

filtered_df = df[
    df["Department"].isin(selected_departments)
    & df["Gender"].isin(selected_genders)
    & df["Salary"].between(salary_range[0], salary_range[1])
].copy()

if search.strip():
    query = search.strip()

    matches_name = filtered_df["Name"].str.contains(
        query, case=False, na=False, regex=False
    )

    matches_id = filtered_df["Employee_ID"].astype(str).str.contains(
        query, case=False, na=False, regex=False
    )

    filtered_df = filtered_df[matches_name | matches_id]

# =========================================
# 7. HEADER
# =========================================

st.markdown(
    '<div class="main-title">📊 Employee Analytics Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Your workforce, salary and department insights at a glance.</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="welcome-card">
    <h2>Welcome to EmployeeHub 👋</h2>
    <p>Explore your employee data, compare salaries and discover workforce trends.</p>
</div>
""", unsafe_allow_html=True)

# =========================================
# 8. SUMMARY CARDS
# =========================================

st.markdown('<div class="section-heading">📌 Key Performance Indicators</div>',
            unsafe_allow_html=True)

total = len(filtered_df)
avg_salary = filtered_df["Salary"].mean() if total else 0
max_salary = filtered_df["Salary"].max() if total else 0
min_salary_value = filtered_df["Salary"].min() if total else 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("👥 Total Employees", f"{total}", "Filtered records")
c2.metric("💰 Average Salary", f"₹{avg_salary:,.0f}")
c3.metric("📈 Highest Salary", f"₹{max_salary:,.0f}")
c4.metric("📉 Lowest Salary", f"₹{min_salary_value:,.0f}")

st.write("")

# =========================================
# 9. SALARY LEADERBOARD
# =========================================

st.markdown('<div class="section-heading">🏆 Salary Leaderboard</div>',
            unsafe_allow_html=True)

if total:
    highest = filtered_df[filtered_df["Salary"] == max_salary]
    lowest = filtered_df[filtered_df["Salary"] == min_salary_value]

    left, right = st.columns(2)

    with left:
        st.markdown("#### 🥇 Highest Paid")

        for _, emp in highest.iterrows():
            st.markdown(f"""
            <div class="employee-card">
                <div class="employee-name">👤 {emp['Name']}</div>
                <div class="small-label">Employee ID: {emp['Employee_ID']}</div>
                <p>🏢 {emp['Department']}</p>
                <div class="salary-value">₹{emp['Salary']:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)

    with right:
        st.markdown("#### 💵 Lowest Paid")

        for _, emp in lowest.iterrows():
            st.markdown(f"""
            <div class="employee-card">
                <div class="employee-name">👤 {emp['Name']}</div>
                <div class="small-label">Employee ID: {emp['Employee_ID']}</div>
                <p>🏢 {emp['Department']}</p>
                <div class="salary-value">₹{emp['Salary']:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)
else:
    st.info("No employees match your current filters.")

st.divider()

# =========================================
# 10. INTERACTIVE CHARTS
# =========================================

st.markdown('<div class="section-heading">📈 Workforce Insights</div>',
            unsafe_allow_html=True)

if total:
    left_chart, right_chart = st.columns(2)

    department_count = (
        filtered_df.groupby("Department")
        .size()
        .reset_index(name="Employees")
    )

    with left_chart:
        fig_bar = px.bar(
            department_count,
            x="Department",
            y="Employees",
            color="Department",
            text="Employees",
            title="Employees by Department",
            template="plotly_white"
        )

        fig_bar.update_layout(
            showlegend=False,
            margin=dict(l=15, r=15, t=60, b=15)
        )

        st.plotly_chart(fig_bar, use_container_width=True)

    with right_chart:
        fig_pie = px.pie(
            department_count,
            names="Department",
            values="Employees",
            hole=0.55,
            title="Department Distribution",
            template="plotly_white"
        )

        fig_pie.update_layout(margin=dict(l=15, r=15, t=60, b=15))
        st.plotly_chart(fig_pie, use_container_width=True)

    salary_by_department = (
        filtered_df.groupby("Department", as_index=False)["Salary"]
        .mean()
    )

    salary_by_department["Salary"] = salary_by_department["Salary"].round(2)

    fig_salary = px.bar(
        salary_by_department,
        x="Department",
        y="Salary",
        color="Department",
        text="Salary",
        title="Average Salary by Department",
        template="plotly_white"
    )

    fig_salary.update_traces(texttemplate="₹%{text:,.0f}")

    fig_salary.update_layout(
        showlegend=False,
        yaxis_title="Average Salary (₹)",
        margin=dict(l=15, r=15, t=60, b=15)
    )

    st.plotly_chart(fig_salary, use_container_width=True)
else:
    st.info("Charts dikhane ke liye matching employee records select karo.")

st.divider()

# =========================================
# 11. EMPLOYEE TABLE
# =========================================

st.markdown('<div class="section-heading">📋 Employee Directory</div>',
            unsafe_allow_html=True)

t1, t2 = st.columns([3, 1])

with t1:
    st.caption(f"Showing {total} employee record(s)")

with t2:
    sort_option = st.selectbox(
        "Sort records by",
        [
            "Employee ID",
            "Name",
            "Salary: High to Low",
            "Salary: Low to High"
        ]
    )

table_df = filtered_df.copy()

if sort_option == "Employee ID":
    table_df = table_df.sort_values("Employee_ID")
elif sort_option == "Name":
    table_df = table_df.sort_values("Name")
elif sort_option == "Salary: High to Low":
    table_df = table_df.sort_values("Salary", ascending=False)
else:
    table_df = table_df.sort_values("Salary", ascending=True)

st.dataframe(
    table_df,
    use_container_width=True,
    hide_index=True,
    height=380
)

st.download_button(
    "⬇️ Download Employee Data CSV",
    data=table_df.to_csv(index=False).encode("utf-8-sig"),
    file_name="employee_analysis.csv",
    mime="text/csv",
    disabled=table_df.empty
)

# =========================================
# 12. FOOTER
# =========================================

st.markdown("""
<div class="footer">
    <b>EmployeeHub</b> • Employee Data Analysis Dashboard<br>
    Built with Python, Streamlit, Pandas and Plotly
</div>
""", unsafe_allow_html=True)
