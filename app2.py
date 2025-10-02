import streamlit as st

st.title(" Flood Activity Predictor GROUP1")

# Define min and max values for each factor
rain_min, rain_max = 120, 320
river_min, river_max = 2.5, 6.3
soil_min, soil_max = 30, 68
temp_min, temp_max = 22, 32
hum_min, hum_max = 40, 95  # adjust based on your dataset

# Form for user input
with st.form(key='flood_form'):
    st.write("Enter environmental data:")
    
    rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=120.0)
    river_level = st.number_input("River Level (m)", min_value=0.0, max_value=10.0, value=2.5)
    soil_moisture = st.number_input("Soil Moisture (%)", min_value=0.0, max_value=100.0, value=30.0)
    temperature = st.number_input("Temperature (°C)", min_value=-10.0, max_value=50.0, value=22.0)
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=40.0)
    
    submit_button = st.form_submit_button(label='Calculate Flood Activity')

if submit_button:
    # Calculate normalized factors
    rain_factor = (rainfall - rain_min) / (rain_max - rain_min)
    river_factor = (river_level - river_min) / (river_max - river_min)
    soil_factor = (soil_moisture - soil_min) / (soil_max - soil_min)
    temp_factor = (temperature - temp_min) / (temp_max - temp_min)
    hum_factor = (humidity - hum_min) / (hum_max - hum_min)
    
    # Average flood activity percentage
    flood_activity = (rain_factor + river_factor + soil_factor + temp_factor + hum_factor) / 5 * 100
    
    # Display results
    st.write(f"Flood Activity Percentage: {flood_activity:.2f}%")
    
    if flood_activity >= 80:
        st.warning(" Flood is active 80%!")
    elif flood_activity >= 50:
        st.warning(" Flood is active 50%!")
    else:
        st.success(" No flood detected.")
