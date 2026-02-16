import random
import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_geolocation import streamlit_geolocation
import requests

location = streamlit_geolocation()

st.write(' ⬆️Click it--> If you get error (to get you live location)')
st.markdown("---")



# Custom CSS
st.markdown("""
    <style>
        .main {
            background-color: #0e1117;
        }
        h1, h2, h3 {
            color: #00d4ff
            font-family: 'Orbitron', sans-serif;
        }
        .stMetric {
            background-color: #1a1c24;
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #333;
        }
        .stDataFrame {
            border: 1px solid #00d4ff;
            border-radius: 10px;
        }
    </style>
    """, unsafe_allow_html=True)




# It generate mock data for test
@st.cache_data
def pod_data():
    pods = []
    statuses = ["Operational", "Maintenance", "Docked"]
    for i in range(1, 11):
        status = random.choice(statuses)
        speed = random.randint(800, 1300) if status == "Operational" else 0
        battery = random.randint(20, 100)
        temp = random.randint(25, 65)
        
        pods.append({
            "Pod ID": f"AVISHKAR-{i:02d}",
            "Status": status,
            "Speed (km/h)": speed,
            "Battery (%)": battery,
            "Temperature (°C)": temp,
            "Last Maintenance": f"{random.randint(1,30)} days ago"
        })
    return pd.DataFrame(pods)


#  Weather data
def weather(lat, lon):
    api_key = "be71e184ca94e7bc6f609fbbd902ab5b" # <--- PUT YOUR KEY HERE
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}"
    response = requests.get(url)
    return response.json()
lat = location.get('latitude')
lon = location.get('longitude')
weather = weather(lat,lon)
condition = weather['weather'][0]['main']
temp = int(weather['main']['temp'] - 273)


# Generating ramdom tips
def get_energy_tip():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts")
        if response.status_code == 200:
            data = response.json()
            random_post = random.choice(data)
            return f"💡 **Energy Tip:** Optimization Strategy #{random_post['id']}: {random_post['title'].capitalize()}."
    except:
        return "💡 **Energy Tip:** Regenerative braking efficiency is at 94%."



# Data Refresh
if st.sidebar.button("🔄 Refresh Data"):
    st.cache_data.clear()

# Filter Controls
st.sidebar.header("Filter Fleet")
status_filter = st.sidebar.multiselect(
    "Select Status:",
    options=["Operational", "Docked", "Maintenance"],
    default=["Operational", "Docked", "Maintenance"]
)

# Pod data load
df_1 = pod_data()
df = df_1[df_1["Status"].isin(status_filter)]
if len(df) ==0 :
    df = pd.DataFrame([{
            "Pod ID": "NO POD",
            "Status": "NO POD",
            "Speed (km/h)": 0,
            "Battery (%)": 0,
            "Temperature (°C)": 0,
            "Last Maintenance": 0
        },{
            "Pod ID": "NO POD",
            "Status": "NO POD",
            "Speed (km/h)": 0,
            "Battery (%)": 0,
            "Temperature (°C)": 0,
            "Last Maintenance": 0
        }])




# header section
col1, col2 = st.columns([3, 1])
with col1:
    st.title("AVISHKAR HYPERLOOP")
    st.markdown("*Real-time Telemetry & Command Center [2035 Edition]*")
with col2:
    st.image("https://cfi.iitm.ac.in/assets/Avishkar-37399435.png", width=150)

st.markdown("---")

# Safety Logic
safe_speed = 1200
alert_color = "green"
alert_msg = "✅ Weather Conditions Optimal. Max Speed Authorized."

if condition in ["Rain", "Thunderstorm", "Snow"]:
    safe_speed = 700
    alert_color = "red"
    alert_msg = f"⚠️ WARNING: {condition} detected. MAX SPEED LIMITED TO {safe_speed} km/h."
elif condition == "Clouds":
    safe_speed = 1000
    alert_color = "orange"
    alert_msg = f"⚠️ CAUTION: Low visibility. Limit speed to {safe_speed} km/h."

# Display Weather Alert
st.info(f"📍 **Route Weather ({weather['name']}):** {temp}°C | {condition}")
if alert_color == "red":
    st.error(alert_msg)
elif alert_color == "orange":
    st.warning(alert_msg)
else:
    st.success(alert_msg)



#Current status of Operational pods
df_Operational = df[df['Status']=='Operational']
st.header("📡 Current Status")
c_1,c_2,c_3,c_4 = st.columns(4)
c_1.metric('Active Pods', len(df_Operational))
if len(df_Operational) != 0:
    c_2.metric('Avg Speed', f'{int(df_Operational['Speed (km/h)'].mean())} Km/h')
c_3.metric('Avg Battery', f'{int(df['Battery (%)'].mean())}%')
c_4.metric('System Load','Normal') # In fucture we can make it function according to system load

# table
st.dataframe(df,hide_index=True)



# compare different Pods
st.markdown("---")
col_charts, col_compare = st.columns([2, 1])

with col_charts:
    fig=px.bar(
        df,
        x = 'Pod ID',
        y = 'Speed (km/h)',
        title='Speed & Energy Efficiency Analysis'
    )
    st.plotly_chart(fig, use_container_width=True)

with col_compare:
    st.subheader("🔍 Compare Pods")
    pod_1 = st.selectbox('Select Pod 1', df["Pod ID"].tolist(), index =0)
    pod_2 = st.selectbox('Select Pod 2', df["Pod ID"].tolist(), index =1)
    col_1, col_2 = st.columns(2)
    with col_1:
        p1_data =df[df['Pod ID'] == pod_1].iloc[0]
        st.write(f"**{pod_1}**")
        st.write(f"🔋 {p1_data['Battery (%)']}%")
        st.write(f"🚀 {p1_data['Speed (km/h)']} km/h")
    with col_2:
        p2_data =df[df['Pod ID'] == pod_2].iloc[0]
        st.write(f"**{pod_2}**")
        st.write(f"🔋 {p2_data['Battery (%)']}%")
        st.write(f"🚀 {p2_data['Speed (km/h)']} km/h")
    sd = p1_data['Speed (km/h)']-p2_data['Speed (km/h)']
    if sd > 0 :
        st.write(f"{pod_1} is faster by {sd} km/h")
    elif sd==0 :
        st.write(f"Both PODS have same Speed")
    else :
        st.write(f"{pod_2} is faster by {sd} km/h")



st.markdown("---")
st.subheader("⚡ Energy Optimization Module")

# Fetch Energy Tip
if st.button("Generate New Energy Insight"):
    st.session_state['tip'] = get_energy_tip()

if 'tip' not in st.session_state:
    st.session_state['tip'] = get_energy_tip()

st.success(st.session_state['tip'])

# Random Maintenance Predictor
st.sidebar.markdown("---")
st.sidebar.subheader("🛠 Maintenance Predictor")
if st.sidebar.button("Run Diagnostics"):
    risk_pod = random.choice(df["Pod ID"].tolist())
    st.sidebar.error(f"ALERT: {risk_pod} showing vibration anomalies. Schedule maintenance immediately.")