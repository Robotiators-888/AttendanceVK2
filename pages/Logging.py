from calendar import weekday
import streamlit as st
from pages.utils.helpers import get_name, avoid_block_write, insert_to_csv, avoid_block_read
from pages.utils.CONFIG import LOGGED_IN_PATH, LOG_PATH
from datetime import datetime as dt

##set up var (Gerstner_pin) when Gerstner gets account
Gerstner_pin = 0 
Gerstner_loggedin = 0




if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = avoid_block_read(LOGGED_IN_PATH)
if "refresh" not in st.session_state:
    st.session_state["refresh"] = True

st.title("Punch In and Punch Out")
with st.form("log_form", clear_on_submit=True):
    pin_inp = st.text_input("Enter your PIN:", type="password")
    submitted = st.form_submit_button("Submit")

    if submitted:
        
        if not get_name(pin_inp)[0]:
            st.write("Invalid PIN.")
        else:
            pin_log = pin_inp

            if dt.utcnow().day != st.session_state["logged_in"][Gerstner_pin].day and Gerstner_loggedin == 1:
                    
                    if st.session_state["logged_in"][pin_log].weekday == 0:
                        Gerstner_hours = 16 - st.session_state["logged_in"][pin_log].hour
                    if st.session_state["logged_in"][pin_log].weekday == 1:
                        Gerstner_hours = 16.5 - st.session_state["logged_in"][pin_log].hour
                    if st.session_state["logged_in"][pin_log].weekday == 3:
                        Gerstner_hours = 19.5 - st.session_state["logged_in"][pin_log].hour
                    if st.session_state["logged_in"][pin_log].weekday == 4:
                        Gerstner_hours = 16.5 - st.session_state["logged_in"][pin_log].hour
                    if st.session_state["logged_in"][pin_log].weekday == 5:
                        Gerstner_hours = 16 - st.session_state["logged_in"][pin_log].hour
                    insert_to_csv(get_name(Gerstner_pin), (Gerstner_hours)) 
                    Gerstner_loggedin = 0
                    
            # Raw log used for debug data
            with open(LOG_PATH, "a") as f:
                f.write(f"\nLogged {get_name(pin_log)} at {dt.utcnow()}")

            if pin_log in st.session_state["logged_in"]:
                if dt.utcnow().day != st.session_state["logged_in"][pin_log].day and pin_log != Gerstner_pin:
                    
                    if st.session_state["logged_in"][pin_log].weekday == 0:
                        total_hours = 16 - st.session_state["logged_in"][pin_log].hour
                    if st.session_state["logged_in"][pin_log].weekday == 1:
                        total_hours = 16.5 - st.session_state["logged_in"][pin_log].hour
                    if st.session_state["logged_in"][pin_log].weekday == 3:
                        total_hours = 19.5 - st.session_state["logged_in"][pin_log].hour
                    if st.session_state["logged_in"][pin_log].weekday == 4:
                        total_hours = 16.5 - st.session_state["logged_in"][pin_log].hour
                    if st.session_state["logged_in"][pin_log].weekday == 5:
                        total_hours = 16 - st.session_state["logged_in"][pin_log].hour
                    message = f"You forgot to log out, you worked for {total_hours} hours"
                    st.write(message)
                    ##Monday == 0, Sunday == 6
                else:
                    total_hours = (dt.utcnow() - st.session_state["logged_in"][pin_log]).seconds / 3600
                    message = f"Logged out {get_name(pin_log)} at {dt.now()} for {total_hours} hours"
                    st.write(message)
                c
                insert_to_csv(get_name(pin_log), total_hours)
            else:
                st.session_state["logged_in"][pin_log] = dt.utcnow()
                message = f"Logged in {get_name(pin_log)} at {dt.now()}"
                st.write(message)
                if Gerstner_loggedin == 0:
                    if weekday == 0:
                        clockouttime = 16
                    if weekday == 1:
                        clockouttime = 16.5
                    if weekday == 3:
                        clockouttime = 19.5
                    if weekday == 4:
                        clockouttime = 16.5
                    if weekday == 5:
                        clockouttime = 16

                    st.session_state["logged_in"][Gerstner_pin] = dt.utcnow()
                    Hassomeonelogged = 1
                    Time_of_firstlog = dt.now()
                    Gerstner_loggedin=1
                    

            avoid_block_write(LOGGED_IN_PATH, st.session_state["logged_in"])
            st.session_state["refresh"] = True
