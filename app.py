import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("🚁 Drone Flight Data Dashboard")

# Generate data
np.random.seed(42)
data_size = 100

time = np.arange(data_size)
altitude = np.random.randint(100, 500, data_size)
speed = np.random.randint(10, 50, data_size)
battery = np.linspace(100, 20, data_size) + np.random.randn(data_size) * 2

df = pd.DataFrame({
    'Time': time,
    'Altitude': altitude,
    'Speed': speed,
    'Battery': battery
})

st.subheader("📊 Raw Data")
st.write(df)

# Metrics
st.subheader("📈 Key Metrics")
st.write("Average Altitude:", round(df['Altitude'].mean(), 2))
st.write("Average Speed:", round(df['Speed'].mean(), 2))
st.write("Battery Drop:", round(df['Battery'].iloc[0] - df['Battery'].iloc[-1], 2))

# Altitude graph
st.subheader("Altitude vs Time")
fig1 = plt.figure()
plt.plot(df['Time'], df['Altitude'])
plt.xlabel("Time")
plt.ylabel("Altitude")
st.pyplot(fig1)

# Speed graph
st.subheader("Speed vs Time")
fig2 = plt.figure()
plt.plot(df['Time'], df['Speed'])
plt.xlabel("Time")
plt.ylabel("Speed")
st.pyplot(fig2)

# Battery graph
st.subheader("Battery vs Time")
fig3 = plt.figure()
plt.plot(df['Time'], df['Battery'])
plt.xlabel("Time")
plt.ylabel("Battery (%)")
st.pyplot(fig3)