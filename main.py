#  import streamlit as st
#  import pandas as pd
#  import plotly.express as px
#  from pathlib import Path
#
# # ==========================================
# # 1. PAGE CONFIGURATION
# # ==========================================
#
# st.set_page_config(
#     page_title="Employee Data Analysis",
#     page_icon="👨‍💼",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )
#
# # ==========================================
# # 2. CUSTOM CSS
# # ==========================================
#
# st.markdown("""
# <style>
#     .stApp {
#         background-color: #f4f7fb;
#     }
#
#     .main-title {
#         font-size: 36px;
#         font-weight: bold;
#         color: #17365d;
#     }
#
#     .subtitle {
#         color: #64748b;
#         font-size: 16px;
#     }
#
#     div[data-testid="stMetric"] {
#         background: white;
#         padding: 18px;
#         border-radius: 12px;
#         border: 1px solid #e2e8f0;
#         box-shadow: 0 2px 8px rgba(0,0,0,0.04);
#     }
#
#     .section-title {
#         color: #17365d;
#         font-size: 23px;
#         font-weight: bold;
#     }
# </style>
# """, unsafe_allow_html=True)
#
# # ==========================================
# # 3. LOAD CSV DATA
# # ==========================================
#
# file_path = Path(__file__).parent / "employees.csv"
#
# st.markdown(
#     '<div class="main-title">👨‍💼 Employee Data Analysis Dashboard</div>',
#     unsafe_allow_html=True
# )
#
#
#
#
#
# st.markdown(
#     '<div class="subtitle">Analyze employee records, salaries and departments in one place.</div>',
#     unsafe_allow_html=True
# )
#
# st.write("")
#
# try:
#     df = pd.read_csv(file_path)
#
# except FileNotFoundError:
#     st.error("employees.csv file nahi mili. CSV file ko main.py ke same folder mein rakho.")
#     st.stop()
#
# except Exception as e:
#     st.error(f"CSV file read nahi ho paayi: {e}")
#     st.stop()
#
# # ==========================================
# # 4. DATA CLEANING
# # ==========================================
#
# required_columns = [
#     "Employee_ID",
#     "Name",
#     "Age",
#     "Gender",
#     "Department",
#     "Salary",
#     "Experience"
# ]
#
# missing_columns = [
#     col for col in required_columns if col not in df.columns
# ]
#
# if missing_columns:
#     st.error(f"CSV mein ye columns missing hain: {missing_columns}")
#     st.stop()
#
# df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
# df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
# df["Experience"] = pd.to_numeric(
#     df["Experience"], errors="coerce"
# )
#
# df["Name"] = df["Name"].fillna("Unknown").astype(str)
# df["Department"] = df["Department"].fillna("Unknown").astype(str)
# df["Gender"] = df["Gender"].fillna("Unknown").astype(str)
#
# df = df.dropna(subset=["Salary"])
#
# if df.empty:
#     st.error("CSV mein valid salary records nahi hain.")
#     st.stop()
#
# # ==========================================
# # 5. SIDEBAR FILTERS
# # ==========================================
#
# st.sidebar.title("🔎 Search & Filters")
# st.sidebar.write("Employee data ko apni choice ke according filter karo.")
#
# search_text = st.sidebar.text_input(
#     "Search Employee",
#     placeholder="Name ya Employee ID likho..."
# )
#
# departments = sorted(df["Department"].unique().tolist())
#
# selected_departments = st.sidebar.multiselect(
#     "Select Department",
#     options=departments,
#     default=departments
# )
#
# genders = sorted(df["Gender"].unique().tolist())
#
# selected_genders = st.sidebar.multiselect(
#     "Select Gender",
#     options=genders,
#     default=genders
# )
#
# min_salary = int(df["Salary"].min())
# max_salary = int(df["Salary"].max())
#
# salary_range = st.sidebar.slider(
#     "Salary Range (₹)",
#     min_value=min_salary,
#     max_value=max_salary,
#     value=(min_salary, max_salary),
#     step=1000
# )
#
# # ==========================================
# # 6. APPLY FILTERS
# # ==========================================
#
# filtered_df = df.copy()
#
# filtered_df = filtered_df[
#     filtered_df["Department"].isin(selected_departments)
# ]
#
# filtered_df = filtered_df[
#     filtered_df["Gender"].isin(selected_genders)
# ]
#
# filtered_df = filtered_df[
#     filtered_df["Salary"].between(
#         salary_range[0], salary_range[1]
#     )
# ]
#
# if search_text.strip():
#     search_text = search_text.strip()
#
#     name_match = filtered_df["Name"].str.contains(
#         search_text, case=False, na=False, regex=False
#     )
#
#     id_match = filtered_df["Employee_ID"].astype(str).str.contains(
#         search_text, case=False, na=False, regex=False
#     )
#
#     filtered_df = filtered_df[name_match | id_match]
#
# # ==========================================
# # 7. SUMMARY STATISTICS
# # ==========================================
#
# st.markdown("### 📊 Employee Summary")
#
# total_employees = len(filtered_df)
#
# average_salary = (
#     filtered_df["Salary"].mean()
#     if total_employees > 0 else 0
# )
#
# highest_salary = (
#     filtered_df["Salary"].max()
#     if total_employees > 0 else 0
# )
#
# lowest_salary = (
#     filtered_df["Salary"].min()
#     if total_employees > 0 else 0
# )
#
# col1, col2, col3, col4 = st.columns(4)
#
# col1.metric(
#     "👥 Total Employees",
#     f"{total_employees}"
# )
#
# col2.metric(
#     "💰 Average Salary",
#     f"₹{average_salary:,.0f}"
# )
#
# col3.metric(
#     "📈 Highest Salary",
#     f"₹{highest_salary:,.0f}"
# )
#
# col4.metric(
#     "📉 Lowest Salary",
#     f"₹{lowest_salary:,.0f}"
# )
#
# st.caption(
#     "Summary statistics selected filters aur search ke according update hote hain."
# )
#
# st.divider()
#
# # ==========================================
# # 8. HIGHEST AND LOWEST PAID EMPLOYEES
# # ==========================================
#
# st.markdown("### 🏆 Salary Analysis")
#
# if total_employees > 0:
#
#     max_salary = filtered_df["Salary"].max()
#     min_salary = filtered_df["Salary"].min()
#
#     highest_paid = filtered_df[
#         filtered_df["Salary"] == max_salary
#     ]
#
#     lowest_paid = filtered_df[
#         filtered_df["Salary"] == min_salary
#     ]
#
#     left, right = st.columns(2)
#
#     with left:
#         st.success("💎 Highest-Paid Employee(s)")
#
#         for _, employee in highest_paid.iterrows():
#             st.write(f"**Name:** {employee['Name']}")
#             st.write(f"**Employee ID:** {employee['Employee_ID']}")
#             st.write(f"**Department:** {employee['Department']}")
#             st.write(f"**Salary:** ₹{employee['Salary']:,.0f}")
#             st.write("---")
#
#     with right:
#         st.info("💵 Lowest-Paid Employee(s)")
#
#         for _, employee in lowest_paid.iterrows():
#             st.write(f"**Name:** {employee['Name']}")
#             st.write(f"**Employee ID:** {employee['Employee_ID']}")
#             st.write(f"**Department:** {employee['Department']}")
#             st.write(f"**Salary:** ₹{employee['Salary']:,.0f}")
#             st.write("---")
#
# else:
#     st.warning("Selected filters ke liye koi employee nahi mila.")
#
# st.divider()
#
# # ==========================================
# # 9. DEPARTMENT-WISE EMPLOYEE CHART
# # ==========================================
#
# st.markdown("### 🏢 Department Analysis")
#
# if total_employees > 0:
#
#     department_counts = (
#         filtered_df["Department"]
#         .value_counts()
#         .rename_axis("Department")
#         .reset_index(name="Employees")
#     )
#
#     department_salary = (
#         filtered_df.groupby("Department", as_index=False)["Salary"]
#         .mean()
#     )
#
#     department_salary["Salary"] = department_salary["Salary"].round(2)
#
#     chart1, chart2 = st.columns(2)
#
#     with chart1:
#         st.markdown("#### Employees per Department")
#
#         fig_bar = px.bar(
#             department_counts,
#             x="Department",
#             y="Employees",
#             color="Department",
#             text="Employees",
#             title="Department-wise Employee Count"
#         )
#
#         fig_bar.update_layout(
#             showlegend=False,
#             xaxis_title="Department",
#             yaxis_title="Number of Employees",
#             plot_bgcolor="white",
#             paper_bgcolor="white"
#         )
#
#         st.plotly_chart(fig_bar, use_container_width=True)
#
#     with chart2:
#         st.markdown("#### Department Distribution")
#
#         fig_pie = px.pie(
#             department_counts,
#             names="Department",
#             values="Employees",
#             hole=0.45,
#             title="Employee Percentage by Department"
#         )
#
#         st.plotly_chart(fig_pie, use_container_width=True)
#
#     st.markdown("#### Average Salary by Department")
#
#     fig_salary = px.bar(
#         department_salary,
#         x="Department",
#         y="Salary",
#         color="Department",
#         text="Salary",
#         title="Average Department Salary"
#     )
#
#     fig_salary.update_traces(texttemplate="₹%{text:,.0f}")
#
#     fig_salary.update_layout(
#         showlegend=False,
#         xaxis_title="Department",
#         yaxis_title="Average Salary (₹)",
#         plot_bgcolor="white",
#         paper_bgcolor="white"
#     )
#
#     st.plotly_chart(fig_salary, use_container_width=True)
#
# else:
#     st.info("Charts dikhane ke liye employee records available nahi hain.")
#
# st.divider()
#
# # ==========================================
# # 10. EMPLOYEE DATA TABLE
# # ==========================================
#
# st.markdown("### 📋 Employee Records")
#
# st.write(f"Showing **{total_employees}** employee record(s).")
#
# if total_employees > 0:
#
#     display_df = filtered_df.copy()
#
#     display_df["Salary"] = display_df["Salary"].map(
#         lambda x: f"₹{x:,.0f}"
#     )
#
#     st.dataframe(
#         display_df,
#         use_container_width=True,
#         hide_index=True
#     )
#
#     # Download filtered data in CSV format
#     csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")
#
#     st.download_button(
#         label="⬇️ Download Filtered Data (CSV)",
#         data=csv_data,
#         file_name="filtered_employees.csv",
#         mime="text/csv"
#     )
#
# else:
#     st.warning("Koi matching employee record nahi mila.")
#
# # ==========================================
# # 11. FOOTER
# # ==========================================
#
# st.divider()
#
# st.caption(
#     "Employee Data Analysis Dashboard | Built with Python, "
#     "Pandas, Streamlit and Plotly"
# )
#
#
#
#
#
#
#
#
#
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD CSV DATA
# ==========================================

file_path = Path(__file__).parent / "employees.csv"

try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print("ERROR: employees.csv file nahi mili.")
    print("employees.csv ko main.py ke same folder mein rakho.")
    raise SystemExit(1)
except Exception as e:
    print(f"ERROR: CSV file read nahi ho paayi: {e}")
    raise SystemExit(1)

# Column names ke aage/peeche spaces remove karo
df.columns = df.columns.astype(str).str.strip()

# ==========================================
# 2. CHECK REQUIRED COLUMNS
# ==========================================

required_columns = [
    "Employee_ID",
    "Name",
    "Age",
    "Gender",
    "Department",
    "Salary",
    "Experience",
]

missing_columns = [col for col in required_columns if col not in df.columns]

if missing_columns:
    print(f"ERROR: CSV mein ye columns missing hain: {missing_columns}")
    print(f"CSV mein available columns: {df.columns.tolist()}")
    raise SystemExit(1)

# ==========================================
# 3. DATA CLEANING
# ==========================================

df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Experience"] = pd.to_numeric(df["Experience"], errors="coerce")

df["Name"] = df["Name"].fillna("Unknown").astype(str)
df["Department"] = df["Department"].fillna("Unknown").astype(str)
df["Gender"] = df["Gender"].fillna("Unknown").astype(str)

# Salary missing ya invalid ho to un records ko remove karo
df = df.dropna(subset=["Salary"])

if df.empty:
    print("ERROR: CSV mein valid salary records nahi hain.")
    raise SystemExit(1)

# ==========================================
# 4. EMPLOYEE SUMMARY
# ==========================================

print("\n" + "=" * 50)
print("EMPLOYEE DATA ANALYSIS REPORT")
print("=" * 50)

print(f"Total employees: {len(df)}")
print(f"Average salary: Rs. {df['Salary'].mean():,.2f}")
print(f"Highest salary: Rs. {df['Salary'].max():,.2f}")
print(f"Lowest salary: Rs. {df['Salary'].min():,.2f}")

# ==========================================
# 5. HIGHEST AND LOWEST PAID EMPLOYEES
# ==========================================

highest_salary = df["Salary"].max()
lowest_salary = df["Salary"].min()

print("\n--- Highest-Paid Employee(s) ---")
print(
    df.loc[df["Salary"] == highest_salary,
           ["Employee_ID", "Name", "Department", "Salary"]].to_string(index=False)
)

print("\n--- Lowest-Paid Employee(s) ---")
print(
    df.loc[df["Salary"] == lowest_salary,
           ["Employee_ID", "Name", "Department", "Salary"]].to_string(index=False)
)

# ==========================================
# 6. DEPARTMENT ANALYSIS











































