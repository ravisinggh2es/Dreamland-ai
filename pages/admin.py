import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Dreamland Admin Dashboard",
    page_icon="🔐",
    layout="wide"
 )
#Background style
st.markdown("""
<style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1506744038136-46273834b3fb?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8dHJhdmVsJTIwcGF0aHxlbnwwfHwwfHx8MA%3D%3D&auto=format&fit=crop&w=800&q=60");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
</style>
""", unsafe_allow_html=True)
            

# ---------------- LOGIN SESSION ----------------
if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

# ---------------- LOGIN SCREEN ----------------
if not st.session_state.admin_logged_in:

    st.title("🔐 Admin Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == "admin" and password == "admin123":
            st.session_state.admin_logged_in = True
            st.rerun()

        else:
            st.error("Invalid Username or Password")

# ---------------- DASHBOARD ----------------
else:

    st.title("🔐 Dreamland Admin Dashboard")
    st.divider()

    # Lead Counts
    holiday_count = 0
    flight_count = 0
    hotel_count = 0
    complaint_count = 0

    if os.path.exists("customer_leads.csv"):
        holiday_count = len(pd.read_csv("customer_leads.csv"))

    if os.path.exists("flight_leads.csv"):
        flight_count = len(pd.read_csv("flight_leads.csv"))

    if os.path.exists("hotel_leads.csv"):
        hotel_count = len(pd.read_csv("hotel_leads.csv"))

    if os.path.exists("complaint_leads.csv"):
        complaint_count = len(pd.read_csv("complaint_leads.csv"))

    # Dashboard Cards
    total_leads = holiday_count + flight_count + hotel_count
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("📈 Total Leads", total_leads)
    col2.metric("🏖 Holiday Leads", holiday_count)
    col3.metric("✈ Flight Leads", flight_count)
    col4.metric("🏨 Hotel Leads", hotel_count)
    col5.metric("🎧 Complaints", complaint_count)

    st.divider()

    # Analytics Chart
   

    # Tabs
    tab1, tab2 = st.tabs([
        "📋 Customer Leads",
        "🎧 Complaints"
    ])

    # Customer Leads
    with tab1:

        st.subheader("Customer Leads")

        if os.path.exists("customer_leads.csv"):

            df = pd.read_csv("customer_leads.csv")
            st.subheader("Update Complaint Status")

selected_token = st.selectbox(
    "Select Complaint",
    df["Token"]
)

new_status = st.selectbox(
    "Update Status",
    ["Pending", "In Progress", "Resolved", "Closed"]
)

if st.button("Update Status"):

    df.loc[
        df["Token"] == selected_token,
        "Status"
    ] = new_status

    df.to_csv("complaint_leads.csv", index=False)

    st.success("Status Updated Successfully")


# Remove duplicate leads
df = df.drop_duplicates(
    subset=["Mobile", "Name", "Service"],
    keep="last"
)

# Lead counts
total_leads = len(df)
holiday_leads = len(df[df["Service"] == "Holiday Package"])
flight_leads = len(df[df["Service"] == "Flight Booking"])
hotel_leads = len(df[df["Service"] == "Hotel Booking"])
complaint_leads = len(df[df["Service"] == "Complaint"])

# Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Leads", total_leads)
col2.metric("Holiday Leads", holiday_leads)
col3.metric("Flight Leads", flight_leads)
col4.metric("Hotel Leads", hotel_leads)

st.divider()

# Analytics Chart
services_counts = df["Service"].value_counts()

fig, ax = plt.subplots(figsize=(5, 3))

services_counts.plot(
    kind="bar",
    ax=ax,
    color=["#4CAF50", "#2196F3", "#FFC107", "#F44336"]
)

ax.set_title("Lead Distribution by Service")
ax.set_xlabel("Service")
ax.set_ylabel("Leads")

plt.xticks(rotation=20)
plt.tight_layout()

st.pyplot(fig)

st.divider()

# Search
search = st.text_input("🔍 Search Mobile Number")

filtered_df = df

if search:
    filtered_df = df[
        df["Mobile"].astype(str).str.contains(search, case=False)
    ]

# Display Leads
services = filtered_df["Service"].dropna().unique()

for service in services:
    st.subheader(f"📌 {service} Leads")

    service_df = filtered_df[
        filtered_df["Service"] == service
    ]

    st.dataframe(service_df, use_container_width=True)

# Update Lead Status
st.subheader("📝 Update Lead Status")

selected_row = st.selectbox(
    "Select Lead",
    filtered_df.index
)

new_status = st.selectbox(
    "Status",
    [
        "New",
        "Contacted",
        "Follow Up",
        "Converted",
        "Closed"
    ]
)

if st.button("Update Lead Status"):

    filtered_df.loc[selected_row, "Status"] = new_status

    # Update original dataframe
    df.loc[selected_row, "Status"] = new_status

    df.to_csv(
        "customer_leads.csv",
        index=False
    )

    st.success("Lead Status Updated Successfully")
    st.rerun()

# Download Button
st.download_button(
    "📥 Download Leads",
    data=df.to_csv(index=False),
    file_name="customer_leads.csv",
    mime="text/csv"
)

if df.empty:
    st.warning("No Leads Found")

   # Complaints
    with tab2:

       st.subheader("🎧 Complaint Records")

       if os.path.exists("complaint_leads.csv"):

           df = pd.read_csv("complaint_leads.csv")
           df=df.drop_duplicates(subset=["Mobile","Name","Service"], keep="last")
           total_complaints = len(df)
           complaint_services = df["Service"].dropna().unique()
           complaint_counts = {service: len(df[df["Service"] == service]) for service in complaint_services}

           col1, col2, col3, col4 = st.columns(4)
           col1.metric("Total Complaints", total_complaints)
           col2.metric("Complaint Services", len(complaint_services))
           col3.metric("Most Common Service", max(complaint_counts, key=complaint_counts.get) if complaint_counts else "N/A")
           col4.metric("Most Common Complaints", max(complaint_counts.values()) if complaint_counts else "N/A")    
           services = df["Service"].dropna().unique()
           for service in services:
               st.subheader(f"📌 {service} Complaints")
               service_df = df[df["Service"] == service]
               st.dataframe(service_df, use_container_width=True)

           st.subheader("🎫 Update Complaint Status")

           selected_complaint = st.selectbox(
              "Select Complaint",
              df.index,
              key="complaint_select"
             )

           complaint_status = st.selectbox(
              "Complaint Status",
               [
                "Open",
                "In Progress",
                "Resolved",
                "Closed"
              ],
               key="complaint_status"
             )

           if st.button(
              "Update Complaint Status",
              key="update_complaint"
             ):
               df.loc[selected_complaint, "Status"] = complaint_status

               df.to_csv(
                "complaint_leads.csv",
                index=False
                )

               st.success("Complaint Status Updated Successfully")
               st.rerun()

               st.download_button(
                  "📥 Download Complaints",
                df.to_csv(index=False),
                 "complaint_leads.csv",
                 "text/csv"
                  )

       else:
         st.warning("No Complaints Found")