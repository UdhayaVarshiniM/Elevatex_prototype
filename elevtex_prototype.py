import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import random
import base64

# ----- PAGE CONFIG -----
st.set_page_config(
    page_title="ElevateX AI Dashboard",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----- CUSTOM STYLING -----
st.markdown("""
<style>
    .main-title {
        font-size: 3rem;
        color: #1a73e8;
        text-align: center;
        margin-bottom: 0;
        background: linear-gradient(45deg, #1a73e8, #34a853);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .status-normal {
        background: linear-gradient(135deg, #34a853, #2ecc71);
        color: white;
        padding: 10px;
        border-radius: 10px;
        text-align: center;
    }
    .status-warning {
        background: linear-gradient(135deg, #f39c12, #e67e22);
        color: white;
        padding: 10px;
        border-radius: 10px;
        text-align: center;
    }
    .status-critical {
        background: linear-gradient(135deg, #e74c3c, #c0392b);
        color: white;
        padding: 10px;
        border-radius: 10px;
        text-align: center;
    }
    .ar-image {
        border: 3px solid #1a73e8;
        border-radius: 10px;
        padding: 10px;
        background: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

# ----- CREATE BASE64 IMAGES TO AVOID EXTERNAL URL ISSUES -----
def get_base64_image():
    """Create a simple base64 encoded placeholder image"""
    # Simple SVG as base64 for logo
    logo_svg = """
    <svg width="200" height="60" xmlns="http://www.w3.org/2000/svg">
        <rect width="200" height="60" fill="#1a73e8" rx="10"/>
        <text x="100" y="35" font-family="Arial" font-size="20" fill="white" text-anchor="middle">ELEVATEX</text>
    </svg>
    """
    logo_b64 = base64.b64encode(logo_svg.encode()).decode()
    logo_url = f"data:image/svg+xml;base64,{logo_b64}"
    
    # AR image as base64
    ar_svg = """
    <svg width="400" height="250" xmlns="http://www.w3.org/2000/svg">
        <rect width="400" height="250" fill="#2c3e50" rx="10"/>
        <rect x="50" y="30" width="300" height="150" fill="#34495e" stroke="#1a73e8" stroke-width="3"/>
        <circle cx="200" y="100" r="30" fill="#1a73e8" opacity="0.7"/>
        <text x="200" y="180" font-family="Arial" font-size="16" fill="white" text-anchor="middle">AR TRAINING MODULE</text>
        <text x="200" y="200" font-family="Arial" font-size="12" fill="#ecf0f1" text-anchor="middle">Motor Repair Simulation</text>
        <polygon points="190,120 210,120 200,140" fill="#e74c3c"/>
    </svg>
    """
    ar_b64 = base64.b64encode(ar_svg.encode()).decode()
    ar_url = f"data:image/svg+xml;base64,{ar_b64}"
    
    return logo_url, ar_url

# Get base64 images
logo_url, ar_url = get_base64_image()

# ----- HEADER -----
st.markdown('<h1 class="main-title">🏢 ElevateX - AI Elevator Maintenance Platform</h1>', unsafe_allow_html=True)
st.markdown("### Predictive Maintenance • AR Training • Real-Time Monitoring")

# ----- SIDEBAR -----
with st.sidebar:
    # Fixed logo using base64
    st.markdown(f'<img src="{logo_url}" width="100%">', unsafe_allow_html=True)
    st.markdown("---")
    
    st.subheader("🔧 Control Panel")
    
    building = st.selectbox(
        "🏢 Select Building",
        ["Tech Park Tower", "Business Center", "Residential Complex", "Shopping Mall"]
    )
    
    elevator_list = {
        "Tech Park Tower": ["ELV-TPT-01", "ELV-TPT-02", "ELV-TPT-03"],
        "Business Center": ["ELV-BC-01", "ELV-BC-02"],
        "Residential Complex": ["ELV-RC-01", "ELV-RC-02", "ELV-RC-03", "ELV-RC-04"],
        "Shopping Mall": ["ELV-SM-01", "ELV-SM-02", "ELV-SM-03"]
    }
    
    elevator = st.selectbox("🛗 Select Elevator", elevator_list[building])
    
    st.markdown("---")
    st.subheader("🚨 Alert Settings")
    alert_level = st.slider("Alert Sensitivity", 1, 10, 7)
    
    st.markdown("---")
    st.subheader("🛠 AR Training")
    
    # AR Training buttons with proper handling
    if st.button("🎯 Launch Motor Repair Sim", use_container_width=True):
        st.session_state.ar_visible = True
        st.success("🚀 AR Motor Repair Simulation Loading...")
    
    if st.button("🛡 Safety Training", use_container_width=True):
        st.session_state.ar_visible = True  
        st.success("🛡 Safety Procedures AR Starting...")
    
    if st.button("🔧 Door Mechanism Training", use_container_width=True):
        st.session_state.ar_visible = True
        st.success("🔧 Door Mechanism AR Training Loading...")

# ----- DATA GENERATION FUNCTIONS -----
def generate_elevator_network():
    """Generate data for all elevators in network"""
    elevators = []
    status_options = ["Operational", "Maintenance", "Warning", "Critical"]
    
    for i in range(8):
        status = random.choice(status_options)
        if status == "Operational":
            temp = random.randint(20, 45)
            vibration = round(random.uniform(0.1, 0.3), 3)
        elif status == "Warning":
            temp = random.randint(46, 65)
            vibration = round(random.uniform(0.4, 0.6), 3)
        else:
            temp = random.randint(66, 85)
            vibration = round(random.uniform(0.7, 0.9), 3)
            
        elevators.append({
            "ID": f"ELV-{i+1:03d}",
            "Building": random.choice(["Tech Park", "Business Ctr", "Residential", "Mall"]),
            "Status": status,
            "Temperature": temp,
            "Vibration": vibration,
            "Last Maintenance": (datetime.now() - timedelta(days=random.randint(1, 90))).strftime("%Y-%m-%d"),
            "Uptime": f"{random.randint(95, 100)}%"
        })
    
    return pd.DataFrame(elevators)

def generate_sensor_timeline():
    """Generate timeline data for sensor readings"""
    dates = [datetime.now() - timedelta(hours=x) for x in range(24, 0, -1)]
    data = []
    
    base_temp = 30
    base_vib = 0.2
    
    for date in dates:
        # Simulate some anomalies
        if date.hour in [8, 9, 17, 18]:  # Rush hours
            temp = base_temp + random.randint(5, 15)
            vibration = base_vib + random.uniform(0.1, 0.3)
        else:
            temp = base_temp + random.randint(-2, 5)
            vibration = base_vib + random.uniform(-0.05, 0.1)
            
        data.append({
            "timestamp": date,
            "temperature": max(20, min(85, temp)),
            "vibration": max(0.1, min(1.0, vibration)),
            "power_consumption": random.randint(10, 25),
            "door_operations": random.randint(5, 50)
        })
    
    return pd.DataFrame(data)

def predict_maintenance_needs(elevator_data):
    """Predict maintenance needs based on sensor data"""
    risk_score = (elevator_data["Temperature"] / 85 * 0.6 + 
                 elevator_data["Vibration"] / 1.0 * 0.4)
    
    if risk_score > 0.7:
        return "CRITICAL", "Immediate maintenance required", risk_score
    elif risk_score > 0.4:
        return "WARNING", "Schedule maintenance soon", risk_score
    else:
        return "NORMAL", "Operational - routine check", risk_score

# Initialize session state for AR visibility
if 'ar_visible' not in st.session_state:
    st.session_state.ar_visible = False

# ----- DASHBOARD LAYOUT -----

# Row 1: Key Metrics
st.markdown("## 📊 Real-Time System Overview")

col1, col2, col3, col4 = st.columns(4)

# Generate sample current data
current_temp = random.randint(35, 75)
current_vib = round(random.uniform(0.2, 0.8), 3)
status, recommendation, risk_score = predict_maintenance_needs({
    "Temperature": current_temp, 
    "Vibration": current_vib
})

with col1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric(
        label="🔧 System Health", 
        value=f"{risk_score:.1%} Risk",
        delta=f"{status}"
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric(
        label="🌡 Current Temperature", 
        value=f"{current_temp}°C",
        delta="High" if current_temp > 60 else "Normal"
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric(
        label="📈 Vibration Level", 
        value=f"{current_vib}",
        delta="High" if current_vib > 0.6 else "Normal"
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric(
        label="⏱ Days Since Maintenance", 
        value=random.randint(1, 90),
        delta=f"{random.randint(-10, 15)} days"
    )
    st.markdown('</div>', unsafe_allow_html=True)

# Row 2: Alert and Network Status
st.markdown("## 🚨 Alerts & Network Status")

alert_col, network_col = st.columns([1, 2])

with alert_col:
    st.subheader("Active Alerts")
    
    if status == "CRITICAL":
        st.markdown('<div class="status-critical">', unsafe_allow_html=True)
        st.write("🚨 CRITICAL ALERT")
        st.write(f"Elevator {elevator} requires immediate attention")
        st.write(f"Risk Score: {risk_score:.1%}")
        st.write("Recommended: Emergency shutdown & maintenance")
        st.markdown('</div>', unsafe_allow_html=True)
    elif status == "WARNING":
        st.markdown('<div class="status-warning">', unsafe_allow_html=True)
        st.write("⚠ WARNING ALERT")
        st.write(f"Elevator {elevator} showing degradation")
        st.write(f"Risk Score: {risk_score:.1%}")
        st.write("Recommended: Schedule maintenance within 7 days")
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-normal">', unsafe_allow_html=True)
        st.write("✅ ALL SYSTEMS NORMAL")
        st.write(f"Elevator {elevator} operating within parameters")
        st.write(f"Risk Score: {risk_score:.1%}")
        st.write("Next routine check: 30 days")
        st.markdown('</div>', unsafe_allow_html=True)

with network_col:
    st.subheader("Elevator Network Status")
    network_df = generate_elevator_network()
    
    # Create status count visualization
    status_counts = network_df['Status'].value_counts()
    fig = px.pie(values=status_counts.values, names=status_counts.index,
                 title="Elevator Status Distribution",
                 color=status_counts.index,
                 color_discrete_map={'Operational':'green', 'Warning':'orange', 'Critical':'red', 'Maintenance':'blue'})
    st.plotly_chart(fig, use_container_width=True)

# Row 3: Advanced Analytics
st.markdown("## 📈 Advanced Analytics & Predictions")

tab1, tab2, tab3, tab4 = st.tabs(["Sensor Trends", "Predictive Analysis", "Maintenance Schedule", "AR Training"])

with tab1:
    st.subheader("📊 Real-time Sensor Monitoring")
    
    timeline_data = generate_sensor_timeline()
    
    # Create subplots
    fig = go.Figure()
    
    # Temperature trace
    fig.add_trace(go.Scatter(
        x=timeline_data['timestamp'],
        y=timeline_data['temperature'],
        name='Temperature (°C)',
        line=dict(color='red', width=3),
        yaxis='y1'
    ))
    
    # Vibration trace
    fig.add_trace(go.Scatter(
        x=timeline_data['timestamp'],
        y=timeline_data['vibration'],
        name='Vibration Level',
        line=dict(color='blue', width=3),
        yaxis='y2'
    ))
    
    fig.update_layout(
        title="24-Hour Sensor Trends",
        xaxis=dict(title="Time"),
        yaxis=dict(title="Temperature (°C)", side='left'),
        yaxis2=dict(title="Vibration Level", side='right', overlaying='y'),
        hovermode='x unified'
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("🤖 AI-Powered Predictive Analysis")
    
    # Create fault prediction visualization
    days = list(range(30))
    fault_probability = [min(1.0, 0.1 + (day/30)*0.8 + random.uniform(-0.1, 0.1)) for day in days]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=days,
        y=fault_probability,
        name='Fault Probability',
        line=dict(color='orange', width=3),
        fill='tozeroy'
    ))
    
    fig.add_hline(y=0.7, line_dash="dash", line_color="red", annotation_text="Critical Threshold")
    fig.add_hline(y=0.4, line_dash="dash", line_color="yellow", annotation_text="Warning Threshold")
    
    fig.update_layout(
        title="30-Day Fault Probability Forecast",
        xaxis_title="Days from Now",
        yaxis_title="Fault Probability",
        yaxis=dict(range=[0, 1])
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Maintenance recommendations
    st.subheader("🔧 Recommended Actions")
    
    if risk_score > 0.7:
        st.error("""
        *CRITICAL MAINTENANCE REQUIRED:*
        - Immediate elevator shutdown recommended
        - Inspect motor and bearing systems
        - Check vibration dampeners
        - Verify temperature control systems
        """)
    elif risk_score > 0.4:
        st.warning("""
        *PREVENTIVE MAINTENANCE RECOMMENDED:*
        - Schedule maintenance within 7 days
        - Monitor temperature trends
        - Check lubrication systems
        - Review vibration patterns
        """)
    else:
        st.success("""
        *SYSTEMS OPERATIONAL:*
        - Continue routine monitoring
        - Next scheduled maintenance in 30 days
        - All parameters within normal range
        """)

with tab3:
    st.subheader("📅 Maintenance Scheduling & History")
    
    # Create maintenance schedule
    maintenance_data = {
        'Date': [(datetime.now() + timedelta(days=x)).strftime("%Y-%m-%d") for x in [0, 7, 14, 30, 45]],
        'Elevator': [elevator, "ELV-TPT-02", "ELV-RC-01", "ELV-BC-01", "ELV-SM-02"],
        'Type': ['Emergency', 'Routine', 'Routine', 'Inspection', 'Component Replacement'],
        'Technician': ['John D.', 'Sarah M.', 'Mike C.', 'John D.', 'Tech Team A'],
        'Duration': ['4 hours', '2 hours', '2 hours', '1 hour', '6 hours'],
        'Status': ['Scheduled', 'Scheduled', 'Scheduled', 'Pending', 'Pending']
    }
    
    maintenance_df = pd.DataFrame(maintenance_data)
    st.dataframe(maintenance_df, use_container_width=True)
    
    # Maintenance statistics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Completed This Month", "12", "3")
    with col2:
        st.metric("Scheduled Next Month", "8", "-2")
    with col3:
        st.metric("Emergency Calls", "2", "1")

with tab4:
    st.subheader("🎯 AR Training & Simulation Module")
    
    st.markdown("""
    ### Immersive Training Solutions
    Our AR module provides technicians with realistic, hands-on training without physical equipment.
    """)
    
    training_col1, training_col2 = st.columns(2)
    
    with training_col1:
        st.info("""
        *🛠 Available AR Simulations:*
        - Motor System Repair
        - Door Mechanism Maintenance
        - Control Panel Troubleshooting
        - Emergency Brake Systems
        - Cable & Pulley Systems
        - Safety Protocol Training
        """)
        
        # AR Launch Section
        st.markdown("---")
        st.subheader("🚀 Launch AR Training")
        
        ar_col1, ar_col2 = st.columns(2)
        
        with ar_col1:
            if st.button("🎯 Motor Repair AR", use_container_width=True):
                st.session_state.ar_visible = True
                st.session_state.ar_type = "Motor Repair"
                
        with ar_col2:
            if st.button("🛡 Safety AR", use_container_width=True):
                st.session_state.ar_visible = True
                st.session_state.ar_type = "Safety Training"
    
    with training_col2:
        st.info("""
        *📊 Training Progress:*
        - Basic Maintenance: ✅ Completed
        - Advanced Repair: 🔄 In Progress
        - Emergency Procedures: ⏳ Not Started
        - Safety Protocols: ✅ Completed
        
        *🎓 Skill Level: Intermediate*
        *⏱ Total Training Time: 15.5 hours*
        """)
        
        # Training progress visualization
        progress_data = {
            'Module': ['Basic', 'Safety', 'Advanced', 'Emergency'],
            'Completion': [100, 100, 65, 0]
        }
        progress_df = pd.DataFrame(progress_data)
        
        fig = px.bar(progress_df, x='Module', y='Completion', 
                     title="Training Module Completion",
                     color='Completion',
                     color_continuous_scale='Viridis')
        st.plotly_chart(fig, use_container_width=True)
    
    # AR Image Display Section
    st.markdown("---")
    st.subheader("📱 AR Simulation Preview")
    
    if st.session_state.ar_visible:
        st.success(f"✅ {getattr(st.session_state, 'ar_type', 'AR')} Simulation Active!")
        
        # Display AR image
        st.markdown(f'<div class="ar-image"><img src="{ar_url}" width="100%"></div>', unsafe_allow_html=True)
        
        st.markdown("""
        *AR Simulation Controls:*
        - 👆 Tap on components to inspect
        - 🔧 Use virtual tools from toolbar
        - 📱 Move around for different angles
        - 💡 Follow highlighted instructions
        """)
        
        # Simulation controls
        sim_col1, sim_col2, sim_col3 = st.columns(3)
        with sim_col1:
            if st.button("⏸ Pause Simulation"):
                st.info("Simulation Paused")
        with sim_col2:
            if st.button("🔄 Reset Simulation"):
                st.info("Simulation Reset")
        with sim_col3:
            if st.button("❌ Close AR"):
                st.session_state.ar_visible = False
                st.rerun()
    else:
        st.warning("👆 Click any AR training button above to launch the simulation")
        st.markdown(f'<div class="ar-image"><img src="{ar_url}" width="100%"></div>', unsafe_allow_html=True)

# ----- FOOTER -----
st.markdown("---")
st.markdown("""
### 🚀 ElevateX - Transforming Elevator Maintenance
*AI-Powered Predictive Analytics • AR-Enhanced Training • Real-Time Monitoring*

Built with: React • Python • TensorFlow • Unity 3D • Firebase
""")

# Auto-refresh
if st.button("🔄 Refresh Dashboard", use_container_width=True):
    st.rerun()

# Auto-refresh every 15 seconds
time.sleep(15)
st.rerun()
