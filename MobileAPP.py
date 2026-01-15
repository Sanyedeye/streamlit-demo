import streamlit as st
import pandas as pd
import numpy as np
import time

# --- 1. 全局配置 ---
st.set_page_config(
    page_title="Siemens MyMobile", 
    page_icon="📱", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- 2. 强制深色模式 CSS (Dark Theme) ---
st.markdown("""
    <style>
    /* 强制背景为深色 */
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    
    /* 隐藏默认头部 */
    header {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* 按钮美化：西门子 Petrol 色 (#009999) */
    div.stButton > button {
        background-color: #009999 !important;
        color: white !important;
        border: none !important;
        border-radius: 4px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1rem !important;
    }
    div.stButton > button:hover {
        background-color: #00DBDB !important; /* 悬停变亮一点 */
        color: black !important;
    }

    /* 进度条颜色 */
    .stProgress > div > div > div > div {
        background-color: #009999;
    }
    
    /* 关键数字颜色：青色高亮 */
    [data-testid="stMetricValue"] {
        color: #009999 !important;
    }
    
    /* 调整 Tab 的样式 */
    button[data-baseweb="tab"] {
        color: #FAFAFA;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background-color: #262730;
        border-bottom-color: #009999;
    }
    
    /* 容器背景深灰 */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #262730;
        border: 1px solid #414141;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. 模拟数据 ---
def get_user_profile():
    return {
        "name": "Max Mustermann",
        "role": "Field Service Engineer", 
        "department": "Smart Infrastructure",
        "device_model": "iPad Pro 5G",
        "eid": "890490320050088826xxx", 
        "provider": "Vodafone", 
        "monthly_cost": "€5.50"
    }

def get_usage_data():
    return pd.DataFrame({
        'Month': ['Sep', 'Oct', 'Nov'],
        'Usage': [48.5, 52.1, 49.8],
        'Limit': [10, 10, 10]
    })

# --- 4. 页面组件渲染 ---

def render_header(user):
    # 还原你喜欢的那个大标题风格
    st.markdown("""
    <h1 style='font-size: 48px; margin-bottom: 0px;'>
        Siemens MyMobile
    </h1>
    """, unsafe_allow_html=True)
    
    # 用户信息行
    st.markdown(f"""
    <div style='font-size: 18px; color: #E0E0E0; margin-bottom: 5px;'>
        Welcome, <b>{user['name']}</b> | {user['phone_number'] if 'phone_number' in user else '+49 170 1234567'} | Provider: <b>{user['provider']}</b>
    </div>
    """, unsafe_allow_html=True)
    
    # 专业 Slogan
    st.markdown("""
    <div style='font-size: 14px; color: #009999; font-style: italic; margin-bottom: 20px;'>
        Global Mobile Services | Intelligent Optimization & eSIM Management
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()

def render_dashboard(user, df):
    # 使用原生容器
    try:
        container = st.container(border=True)
    except:
        container = st.container()
        
    with container:
        st.subheader("📊 Data Usage Status")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            # 红色警告
            st.metric("Used this Month", "49.8 GB", delta="Over Limit", delta_color="inverse")
            st.progress(1.0)
            st.error("⚠️ Speed Throttled (Limit: 10GB)")
        with c2:
            st.metric("Billing Cycle", "2 Days Left")
            st.info("Resets Dec 1st")
        with c3:
            st.metric("Current Plan", "Basic (10GB)")
            st.caption(f"Cost: {user['monthly_cost']}")
    
    st.write("") 
    
    try:
        container_chart = st.container(border=True)
    except:
        container_chart = st.container()
        
    with container_chart:
        st.subheader("📉 History (3 Months)")
        chart_data = df.set_index('Month')
        # 深色背景下，红色柱子非常显眼
        st.bar_chart(chart_data[['Usage', 'Limit']], color=["#FF4B4B", "#444444"])

def render_upgrade(user):
    try:
        container = st.container(border=True)
    except:
        container = st.container()
        
    with container:
        c1, c2 = st.columns([2, 1])
        
        with c1:
            st.subheader("💡 Intelligent Recommendation")
            st.markdown("""
            **Critical Issue Detected:**
            You are consistently using **5x more data** than your plan allows. 
            This is causing speed throttling which impacts your field apps.
            
            **We recommend:**
            ### ✨ XL Option (80 GB)
            """)
            
        with c2:
            st.markdown("### Proposal")
            st.metric("New Price", "€60.00", "+€25.00")
            st.write("")
            if st.button("🚀 Upgrade Now"):
                with st.spinner("Processing ticket..."):
                    time.sleep(1.5)
                st.success("Ticket #CHG001 Created!")
                st.balloons()

def render_esim(user):
    try:
        container = st.container(border=True)
    except:
        container = st.container()

    with container:
        st.subheader("📲 Activate eSIM")
        
        c1, c2 = st.columns([1, 2])
        
        with c1:
            st.markdown("<div style='font-size: 80px; text-align: center;'>📶</div>", unsafe_allow_html=True)
            
        with c2:
            st.markdown(f"**Device:** {user['device_model']}")
            st.markdown(f"**Provider:** {user['provider']} Global")
            st.success("✅ Connected to Intune MDM")
            
            st.write("Push eSIM profile directly to this device without QR code.")
            
            if st.button("☁️ Push Profile"):
                status = st.status("Provisioning...", expanded=True)
                status.write("🔐 Authenticating...")
                time.sleep(1)
                status.write(f"🆔 Found EID: {user['eid']}")
                time.sleep(1)
                status.update(label="✅ Success! Profile Sent.", state="complete", expanded=False)
                st.success("Done! Check your device settings.")

# --- 5. 主程序 ---
def main():
    user = get_user_profile()
    df = get_usage_data()
    
    render_header(user)
    
    tab1, tab2, tab3 = st.tabs(["Data Usage", "Tariff Check", "eSIM Setup"])
    
    with tab1:
        render_dashboard(user, df)
    with tab2:
        render_upgrade(user)
    with tab3:
        render_esim(user)

if __name__ == "__main__":
    main()