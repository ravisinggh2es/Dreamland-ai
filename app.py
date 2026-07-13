import streamlit as st
import google.generativeai as genai
import pandas as pd
import os
import requests
from datetime import datetime

def save_lead():
    pass

def save_complaint():
    pass
def recommend_package(destination, budget):

    matches = []

    for pkg in packages:
        if (
            pkg["destination"].lower() == destination.lower()
            and pkg["price"] <= budget
        ):
            matches.append(pkg)

    return matches

packages = [
    {
        "destination": "Goa",
        "days": 4,
        "price": 28500,
        "package": "Goa Delight"
    },
    {
        "destination": "Manali",
        "days": 5,
        "price": 35000,
        "package": "Manali Adventure"
    },
    {
        "destination": "Dubai",
        "days": 6,
        "price": 85000,
        "package": "Dubai Explorer"
    }
]

st.set_page_config(
    page_title="Dreamland Travel AI",
    page_icon="🌍",
    layout="wide"
)

st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)
    





#---------------- TELEGRAM NOTIFICATION ----------------

def send_telegram(message):

    TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"  # Replace with your actual Telegram bot token
    CHAT_ID = "5777675913"

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": message
        }
    )

#WhatsApp Integration

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False
if "service" not in st.session_state:
    st.session_state.service = ""
    

lead = None

#title and description
if st.session_state.get("service") == "support_chat":
    pass

else:
    st.title("🌍 Dreamland Travel AI Assistant")
    st.markdown("### Your Smart Travel Planning Partner ✈️")
    st.write(
        "Book Holidays, Flights, Hotels, Raise Complaints, and Get AI Travel Guidance."
    )
    st.divider()

# Gemini API Key
genai.configure(api_key="YOUR_GEMINI_API_KEY")  # Replace with your actual Gemini API key

# Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")



# Sidebar
st.sidebar.header("Choose Service")

if "service" not in st.session_state:
    st.session_state.service = "None"

if st.sidebar.button("🎒 Holiday Package"):
    st.session_state.service = "holiday"

if st.sidebar.button("✈️ Flight Booking"):
    st.session_state.service = "flight"

if st.sidebar.button("🏨 Hotel Booking"):
    st.session_state.service = "hotel"

if st.sidebar.button("📞 Complaint Support"):
    st.session_state.service = "complaint"

if st.sidebar.button("🗺️ Travel Guide"):
    st.session_state.service = "guide"
if st.sidebar.button("🔐 Admin Login"):
    st.switch_page("pages/admin.py")

# HOLIDAY PACKAGE

if st.session_state.service == "holiday":

    st.sidebar.subheader("🎒 Holiday Package Details")

    with st.sidebar.form("holiday_form"):

        name = st.text_input(
            "Customer Name",
            value=st.session_state.get("holiday_name", "")
        )

        mobile = st.text_input(
            "Mobile Number",
            value=st.session_state.get("holiday_mobile", "")
        )

        destination = st.text_input(
            "Destination",
            value=st.session_state.get("holiday_destination", "")
        )

        budget = st.text_input(
            "Budget",
            value=st.session_state.get("holiday_budget", "")
        )
        destination = st.text_input(
          "Destination",
        value=st.session_state.get("holiday_destination", "")
)

        budget = st.number_input(
          "Budget",
          min_value=1000,
          step=1000,
        value=st.session_state.get("holiday_budget", "")
)

       # AI Recommendation
        if destination and budget:
          try:
            budget_num = int(budget)

            if destination.lower() == "goa" and budget_num >= 25000:
               st.success("🎯 Recommended: Goa Delight Package - ₹28,500")

            elif destination.lower() == "manali" and budget_num >= 35000:
               st.success("🎯 Recommended: Manali Adventure Package - ₹35,000")

            elif destination.lower() == "dubai" and budget_num >= 85000:
               st.success("🎯 Recommended: Dubai Explorer Package - ₹85,000")

            else:
               st.info("No matching package found in current database.")

          except:
             st.error("Invalid budget format. Please enter a valid number.")

        save_holiday = st.form_submit_button("Save Holiday Package")
       
    if save_holiday:

        st.session_state["holiday_name"] = name
        st.session_state["holiday_mobile"] = mobile
        st.session_state["holiday_destination"] = destination
        st.session_state["holiday_budget"] = budget

        lead = {
            "Name": name,
            "Mobile": mobile,
            "Destination": destination,
            "Budget": budget,
            "Service": "Holiday Package",
            "Status": "New"
        }

        file_name = "customer_leads.csv"

        if os.path.exists(file_name):
            df = pd.read_csv(file_name)
            df = pd.concat(
                [df, pd.DataFrame([lead])],
                ignore_index=True
            )
        else:
            df = pd.DataFrame([lead])

        df.to_csv(file_name, index=False)

        st.sidebar.success("Holiday Package Saved!")
        message = f"""
            New Holiday Lead

            Name: {name}
            Mobile: {mobile}
            Destination: {destination}
            Budget: {budget}""" 
        
        send_telegram(message) 
        
        
        
elif st.session_state.service == "flight":
 
    st.sidebar.subheader("✈️ Flight Booking Details") 

    with st.sidebar.form("flight_form"):

        name = st.text_input(
            "Customer Name",
            value=st.session_state.get("flight_name", "")
        )

        mobile = st.text_input(
            "Mobile Number",
            value=st.session_state.get("flight_mobile", "")
        )

        from_city = st.text_input(
            "From City",
            value=st.session_state.get("flight_from", "")
        )

        to_city = st.text_input(
            "To City",
            value=st.session_state.get("flight_to", "")
        )

        travel_date = st.date_input("Travel Date")

        passengers = st.number_input(
            "Passengers",
            min_value=1,
            value=1
        )

        save_flight = st.form_submit_button("Save Flight Booking")

        if save_flight:
           st.session_state["flight_name"] = name
           st.session_state["flight_mobile"] = mobile
           st.session_state["flight_from"] = from_city
           st.session_state["flight_to"] = to_city
           st.session_state["flight_travel_date"] = travel_date
           st.session_state["flight_passengers"] = passengers

           lead = {
              "Name": name,
              "Mobile": mobile,
              "From": from_city,
              "To": to_city,
              "Travel Date": str(travel_date),
              "Passengers": passengers,
              "Service": "Flight Booking",
              "Status": "New"
             }

           file_name = "flight_leads.csv"

           if os.path.exists(file_name):
             df = pd.read_csv(file_name)
             df = pd.concat([df, pd.DataFrame([lead])], ignore_index=True)
           else:
             df = pd.DataFrame([lead])

           df.to_csv(file_name, index=False)

           st.sidebar.success("Flight Booking Saved!")
           message = f"""
             New Flight Lead

             Name: {name}
             Mobile: {mobile}
             From: {from_city}
             To: {to_city}
             Travel Date: {travel_date}"""

           send_telegram(message)
          
    
elif st.session_state.service == "hotel":
    st.sidebar.subheader("🏨 Hotel Booking Details")

    with st.sidebar.form("hotel_form"):

        name = st.text_input("Customer Name")
        mobile = st.text_input("Mobile Number")
        city = st.text_input("City")

        checkin = st.date_input("Check-In Date")
        checkout = st.date_input("Check-Out Date")

        rooms = st.number_input(
            "Number of Rooms",
            min_value=1,
            value=1
        )

        save_hotel = st.form_submit_button("Save Hotel Booking")

    if save_hotel:

        lead = {
            "Name": name,
            "Mobile": mobile,
            "City": city,
            "Check-In": str(checkin),
            "Check-Out": str(checkout),
            "Rooms": rooms,
            "Service": "Hotel Booking",
            "Status": "New"
        }

        file_name = "hotel_leads.csv"

        if os.path.exists(file_name):
            df = pd.read_csv(file_name)
            df = pd.concat([df, pd.DataFrame([lead])], ignore_index=True)
        else:
            df = pd.DataFrame([lead])

        df.to_csv(file_name, index=False)

        st.sidebar.success("Hotel Booking Saved!")
        message = f"""
            New Hotel Lead

            Name: {name}
            Mobile: {mobile}
            City: {city}
            Check-In: {checkin}
            Check-Out: {checkout}
             Check-In: {checkin}"""

        send_telegram(message)
        

elif st.session_state.service == "complaint":


    st.sidebar.subheader("📞 Complaint Support")

    with st.sidebar.form("complaint_form"):

        name = st.text_input("Customer Name")
        mobile = st.text_input("Mobile Number")
        complaint = st.text_area("Enter Complaint")
          
        save_complaint = st.form_submit_button("Submit Complaint")
        
    if save_complaint:
        st.session_state["complaint_text"] = complaint 
        token = f"DLA{datetime.now().strftime('%Y%m%d%H%M%S')}"

        lead = {
            "Token": token,
            "Name": name,
            "Mobile": mobile,
            "Complaint": complaint,
            "Service": "Complaint Support",
            "Status": "Pending",
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M")
         }

        file_name = "complaint_leads.csv"

        if os.path.exists(file_name):
            df = pd.read_csv(file_name)
            df = pd.concat([df, pd.DataFrame([lead])], ignore_index=True)
        else:
            df = pd.DataFrame([lead])

        df.to_csv(file_name, index=False)

        st.sidebar.success(
            f"Complaint Submitted Successfully!\n\n"
            f"Token Number: {token}\n\n"
            f"Status: Pending"
          )
       
        message = f"""
         🚨 New Complaint

         🎫 Token: {token}
         👤 Name: {name}
         📱 Mobile: {mobile}

         📝 Complaint:
         {complaint}

         📌 Status: Pending
         """
        send_telegram(message)
         # open AI support chat with complaint details
        st.session_state["complaint_token"] = token
        st.session_state.service = "support_chat"
        st.session_state.complaint_text = complaint
        st.rerun()
        

elif st.session_state.service == "guide":


    st.sidebar.subheader("🗺️ AI Travel Guide")

    destination = st.sidebar.text_input(
        "Enter Destination"
    )

    if st.sidebar.button("Get Travel Guide"):

        prompt = f"""
        Act as a professional travel guide.

        Destination: {destination}

        Give:
        1. Best places to visit
        2. Best time to visit
        3. Local food
        4. Budget tips
        5. 3-day itinerary
        """

        response = model.generate_content(prompt)

        st.subheader(f"Travel Guide for {destination}")
        st.write(response.text)
        
#admin login        
elif st.session_state.service == "admin_login":

    st.title("🔐 Admin Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == "admin" and password == "dreamland123":

            st.success("Login Successful ✅")

            st.markdown(
              """
               <meta http-equiv="refresh"
               content="1; url=http://localhost:8502">
              """,
               unsafe_allow_html=True
              )
            massage = "admin has logged into the dreamland admin dashboard"
            send_telegram(massage)
            st.write("Welcome, Admin! You can now view customer leads and complaints.") 
           
        else:
            st.error("Invalid Username or Password")
if st.session_state.admin_logged_in:

    st.title("📊 Admin Dashboard")

    if os.path.exists("customer_leads.csv"):
        st.subheader("🎒 Holiday Leads")
        st.dataframe(pd.read_csv("customer_leads.csv"))

    if os.path.exists("flight_leads.csv"):
        st.subheader("✈️ Flight Leads")
        st.dataframe(pd.read_csv("flight_leads.csv"))

    if os.path.exists("hotel_leads.csv"):
        st.subheader("🏨 Hotel Leads")
        st.dataframe(pd.read_csv("hotel_leads.csv"))

    if st.button("Logout"):
        st.session_state.admin_logged_in = False
        st.rerun()   
        
#support chat       
elif st.session_state.service == "support_chat":

    st.subheader("🎧 Dreamland Support Center")

    st.success("✅ Complaint Registered")

    if "support_messages" not in st.session_state:
        st.session_state.support_messages = [
            {
                "role": "assistant",
                "content": "Hello! I am Dreamland AI Support. How can I help you today?"
            }
        ]

    for msg in st.session_state.support_messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_issue = st.chat_input("Describe your problem...")

    if user_issue:

        st.session_state.support_messages.append(
            {
                "role": "user",
                "content": user_issue
            }
        )

        with st.chat_message("user"):
            st.write(user_issue)

        prompt = f"""
        You are Dreamland Travel Customer Support.

        Customer Message:
        {user_issue}

        Help the customer professionally.
        Ask follow-up questions when needed.
        Provide solutions related to travel bookings, refunds, hotels, flights and complaints.

        """

        response = model.generate_content(prompt)

        ai_reply = response.text

        st.session_state.support_messages.append(
            {
                "role": "assistant",
                "content": ai_reply
            }
        )

        with st.chat_message("assistant"):
            st.write(ai_reply)

elif st.session_state.service == "track_complaint":

    st.title("🎫 Track Complaint")

    token_search = st.text_input("Enter Complaint Token")

    if st.button("Check Status"):

        if os.path.exists("complaint_leads.csv"):

            df = pd.read_csv("complaint_leads.csv")

            result = df[df["Token"] == token_search]

            if not result.empty:

                st.success(
                    f"Status: {result.iloc[0]['Status']}"
                )

                st.info(
                    f"Complaint: {result.iloc[0]['Complaint']}"
                )

            else:
                st.error("Token not found")
#chat input

if st.session_state.service != "support_chat":

   st.subheader("💬 Travel Assistant")

   if "messages" not in st.session_state:
    st.session_state.messages = []

   for msg in st.session_state.messages:
       with st.chat_message(msg["role"]):
        st.write(msg["content"])

   user_input = st.chat_input("Ask your travel question...")

   if user_input:

        st.session_state.messages.append(
          {"role": "user", "content": user_input}
      )

        with st.chat_message("user"):
           st.write(user_input)

        prompt = f"""
        You are Dreamland Travel AI Assistant.

        User Query:
          {user_input}

        Give a helpful travel response.
        """

        response = model.generate_content(prompt)
        PIXABAY_API_KEY = "YOUR_PIXABAY_API_KEY"  # Replace with your actual Pixabay API key

        st.session_state.messages.append(
            {"role": "assistant", "content": response.text}
              )
        #image search using pixabay api

        with st.chat_message("assistant"):
           st.write(response.text)

        url = f"https://pixabay.com/api/?key={PIXABAY_API_KEY}&q={user_input.replace(' ', '+')}&image_type=photo&per_page=3"

        response = requests.get(url)

        #st.write("Status Code:", response.status_code)
        #st.write(response.text)

        res = response.json()
        #st.write(res)
        if res.get("hits"):
          st.subheader("Destination Images")

        for img in res["hits"][:3]:
          #st.write(img["largeImageURL"])
          st.image(
            img["largeImageURL"],
            caption=user_input,
            width=300
          )
        else:
            st.warning("No image found")