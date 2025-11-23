import streamlit as st

# Movies with base ticket prices
movies = {
    "Inception 🎥": 250,
    "Interstellar 🌌": 300,
    "Avengers 🦸": 350,
    "The Dark Knight 🦇": 280,
    "Frozen ❄️": 200,
    "Titanic 🚢": 220,
    "Joker 🎭": 270,
    "Dune 🌌": 320
}

# Seat categories with multipliers
seat_types = {
    "Silver": 1.0,     # base price
    "Gold": 1.5,       # 50% more
    "Platinum": 2.0    # double price
}

st.title("🎟️ Movie Theater Ticket Booking")

# Customer details
customer_name = st.text_input("Enter Customer Name")
customer_phone = st.text_input("Enter Phone Number")

# Movie selection
movie = st.selectbox("Choose a movie", list(movies.keys()))

# Show timings
show_time = st.radio("Select show time", ["10:00 AM", "2:00 PM", "6:00 PM", "9:00 PM"])

# Seat type selection
seat_type = st.selectbox("Choose seat type", list(seat_types.keys()))

# Seat selection (example: 10 seats in row A)
seats = st.multiselect("Select seats", [f"A{i}" for i in range(1, 11)])

# Price calculation
base_price = movies[movie]
multiplier = seat_types[seat_type]
ticket_price = base_price * multiplier
total_price = len(seats) * ticket_price

# Booking confirmation
if st.button("Confirm Booking"):
    st.subheader("✅ Booking Confirmed")
    st.write(f"👤 Name: {customer_name}")
    st.write(f"📞 Phone: {customer_phone}")
    st.write(f"🎬 Movie: {movie}")
    st.write(f"🕒 Show Time: {show_time}")
    st.write(f"💺 Seat Type: {seat_type}")
    st.write(f"🎟️ Seats: {', '.join(seats)}")
    st.success(f"Total Amount: ₹{total_price}")