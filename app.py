
import streamlit as st
import requests
import pandas as pd

# Your deployed Render backend URL
API_URL = "https://calender-vqo8.onrender.com"

st.set_page_config(
    page_title="Calendar Management",
    page_icon="📅",
    layout="wide"
)

st.title("📅 Calendar Management System")

menu = st.sidebar.selectbox(
    "Choose Operation",
    ["View Events", "Add Event", "Update Event", "Delete Event"]
)

# VIEW EVENTS
if menu == "View Events":
    st.header("All Events")

    if st.button("Refresh"):
        st.rerun()

    try:
        response = requests.get(f"{API_URL}/events", timeout=60)
        response.raise_for_status()
        events = response.json()

        if events:
            df = pd.DataFrame.from_dict(events, orient="index")
            df.index.name = "Event ID"
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No events available")

    except requests.RequestException as e:
        st.error(f"Connection error: {e}")


# ADD EVENT
elif menu == "Add Event":
    st.header("Add New Event")

    event_id = st.number_input("Event ID", min_value=1, step=1)
    title = st.text_input("Title")
    description = st.text_area("Description")
    event_date = st.date_input("Event Date")
    event_time = st.time_input("Event Time")
    location = st.text_input("Location")

    if st.button("Add Event"):
        params = {
            "title": title,
            "description": description,
            "event_date": str(event_date),
            "event_time": event_time.strftime("%I:%M %p"),
            "location": location
        }

        try:
            response = requests.post(
                f"{API_URL}/events/{event_id}",
                params=params,
                timeout=60
            )
            response.raise_for_status()
            st.success(response.json()["message"])
        except requests.RequestException as e:
            st.error(f"Error: {e}")


# UPDATE EVENT
elif menu == "Update Event":
    st.header("Update Event")

    event_id = st.number_input("Event ID", min_value=1, step=1)
    title = st.text_input("New Title")
    description = st.text_area("New Description")
    event_date = st.date_input("New Event Date")
    event_time = st.time_input("New Event Time")
    location = st.text_input("New Location")

    if st.button("Update Event"):
        params = {
            "title": title,
            "description": description,
            "event_date": str(event_date),
            "event_time": event_time.strftime("%I:%M %p"),
            "location": location
        }

        try:
            response = requests.put(
                f"{API_URL}/events/{event_id}",
                params=params,
                timeout=60
            )
            response.raise_for_status()
            st.success(response.json()["message"])
        except requests.RequestException as e:
            st.error(f"Error: {e}")


# DELETE EVENT
elif menu == "Delete Event":
    st.header("Delete Event")

    event_id = st.number_input("Event ID", min_value=1, step=1)

    if st.button("Delete Event"):
        try:
            response = requests.delete(
                f"{API_URL}/events/{event_id}",
                timeout=60
            )
            response.raise_for_status()
            st.success(response.json()["message"])
        except requests.RequestException as e:
            st.error(f"Error: {e}")
