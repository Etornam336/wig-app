import streamlit as st
import csv
st.title("Wig Booking & Installation App")
st.header("Book Your Appointment")
name = st.text_input("your name")
phone =st.text_input("your phone number")
wig_type = st.selectbox("Select Wig Type",["Straight Wig", "Curly Wig", "Body Wave", "Jerry Curl"])
service = st.selectbox("Select Service",["Install Only", "Buying only", "Buying+Install"])
date = st.date_input("Choose Appointment Date") 
if st.button("Book Now"):
    if name=="":
        st.warning("please enter your name!")
    else:
        with open("bookings.csv","a",newline="") as file: 
            writer=csv.writer(file) 
            writer.writerow([name,wig_type,service,date]) 
            st.success(f"Thank you {name}! Your appointment for {wig_type} on {date} is confirmed")
            st.info("new booking received!")
    st.subheader("admin panel-booking records")
    try:
        with open("bookings.csv","r") as file:
            bookings=file.readlines()
            st.metric("total bookings",len(bookings))
            st.text("".join(bookings))
    except FileNotFoundError:
        st.write("no bookings yet")