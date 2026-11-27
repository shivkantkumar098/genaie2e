from datetime import date

import streamlit as st
from streamlit_calendar import calendar

st.title("Event Calendar")

if "calendar_events" not in st.session_state:
    st.session_state.calendar_events = []

with st.form("add_event_form"):
    event_title = st.text_input("Event name")
    event_date = st.date_input("Event date", value=date.today())
    submitted = st.form_submit_button("Add event")

if submitted:
    if event_title.strip():
        st.session_state.calendar_events.append(
            {"title": event_title.strip(), "start": event_date.isoformat()}
        )
    else:
        st.error("Enter an event name before adding it.")

calendar_options = {
    "headerToolbar": {
        "left": "today prev,next",
        "center": "title",
        "right": "dayGridMonth,dayGridWeek,dayGridDay",
    },
    "initialView": "dayGridMonth",
    "selectable": True,
}

calendar_output = calendar(
    events=st.session_state.calendar_events,
    options=calendar_options,
    key="calendar",
)

if calendar_output:
    st.write("Calendar interaction:")
    st.json(calendar_output)
