import streamlit as st
import requests
import time

# --- Configuration ---
API_BASE_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Agno AI Travel",
    page_icon="✈️",
    layout="centered", # Centered is generally better for chat UIs than wide
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>

.stApp {
    background-image:
    linear-gradient(
    rgba(0,0,0,0.45),
    rgba(0,0,0,0.45)),
    url("https://images.unsplash.com/photo-1507525428034-b723cf961d3e");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

.main {
    color: white;
}

.glass {
    background: rgba(255,255,255,0.12);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 24px;
    padding: 20px;
}

.travel-title {
    text-align:center;
    color:white;
    font-size:3rem;
    font-weight:700;
}

.travel-subtitle {
    text-align:center;
    color:#e5e5e5;
    font-size:1.1rem;
}

.chat-container {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(14px);
    border-radius: 25px;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)
# --- Session State Initialization ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Authentication Views ---
def auth_page():

    st.markdown(
    """
    <div style='height:100px'></div>

    <h1 class='travel-title'>
    ✈️ Agno Travel Concierge
    </h1>

    <p class='travel-subtitle'>
    Your AI-powered luxury trip planner
    </p>

    """,
    unsafe_allow_html=True
    )

    col1,col2,col3 = st.columns([1,1.3,1])

    with col2:

        with st.container(border=True):

            tab1,tab2 = st.tabs(["Login","Register"])

            with tab1:

                login_user = st.text_input(
                "Username",
                key="login_user"
            )

            login_pass = st.text_input(
                "Password",
                type="password",
                key="login_pass"
            )

            if st.button(
                "Start Exploring",
                use_container_width=True,
                type="primary",
                key="login_button"
            ):

                if login_user:

                    st.session_state.logged_in = True
                    st.session_state.username = login_user
                    st.rerun()

            with tab2:

                reg_user = st.text_input(
                    "New Username",
                    key="register_user"
                )

                reg_pass = st.text_input(
                    "Password",
                    type="password",
                    key="register_pass"
                )

                if st.button(
                    "Create Travel Account",
                    use_container_width=True
                ):

                    response = requests.post(
                        f"{API_BASE_URL}/register",
                        json={
                            "username":reg_user,
                            "password":reg_pass
                        }
                    )

                    if response.status_code == 200:
                        st.success("Welcome aboard ✈️")
# --- Main Chat View ---
def chat_page():
    # Clean Sidebar Configuration
    with st.sidebar:

        st.markdown("""
    <style>

    .sidebar-card {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 18px;
        padding: 16px;
        margin-bottom: 16px;
        backdrop-filter: blur(10px);
    }

    .profile-name {
        color: white;
        font-size: 22px;
        font-weight: 600;
    }

    .profile-role {
        color: #bdbdbd;
        font-size: 14px;
    }

    .metric-card {
        background: rgba(255,255,255,0.05);
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 10px;
    }

    .metric-title {
        color: #bdbdbd;
        font-size: 14px;
    }

    .metric-value {
        color: white;
        font-size: 28px;
        font-weight: bold;
    }

    .agent-card {
        background: rgba(255,255,255,0.04);
        border-radius: 16px;
        padding: 14px;
        margin-bottom: 12px;
        border: 1px solid rgba(255,255,255,0.05);
    }

    .agent-title {
        color: white;
        font-weight: 600;
        font-size: 16px;
    }

    .agent-desc {
        color: #bdbdbd;
        font-size: 13px;
    }

    .online {
        color: #58ff72;
        font-size: 13px;
        margin-top: 6px;
    }

    </style>
    """, unsafe_allow_html=True)
        
        st.markdown(
        f"""
        <div class="sidebar-card">
            <div class="profile-name">👤 {st.session_state.username}</div>
            <div class="profile-role">Travel Explorer ✈️</div>
        </div>
        """,
        unsafe_allow_html=True
    )
        st.markdown("### Dashboard")

        st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">Trips Planned</div>
            <div class="metric-value">12</div>
        </div>
        """,
        unsafe_allow_html=True
    )
        st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">Destinations</div>
            <div class="metric-value">8</div>
        </div>
        """,
        unsafe_allow_html=True
    )
        st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">AI Agents</div>
            <div class="metric-value">2</div>
        </div>
        """,
        unsafe_allow_html=True
    )
        st.divider()

        st.markdown("### AI Agents")

        st.markdown(
        """
        <div class="agent-card">
            <div class="agent-title">🎫 Travel Agent</div>
            <div class="agent-desc">
            Flights, trains, buses & ticket information
            </div>
            <div class="online">● Online</div>
        </div>
        """,
        unsafe_allow_html=True
    )
        st.markdown(
        """
        <div class="agent-card">
            <div class="agent-title">🗺️ Destination Agent</div>
            <div class="agent-desc">
            Famous places, local insights & trends
            </div>
            <div class="online">● Online</div>
        </div>
        """,
        unsafe_allow_html=True
    )
        st.markdown(
        """
        <div class="agent-card">
            <div class="agent-title">🌤️ Local Insight Engine</div>
            <div class="agent-desc">
            Weather, events and live updates
            </div>
            <div class="online">● Online</div>
        </div>
        """,
        unsafe_allow_html=True
    )

        st.divider()

        st.markdown("### Recent Searches")

        st.info("🏝 Bali Trip Plan")
        st.info("🗼 Paris Attractions")
        st.info("🏔 Switzerland Itinerary")

        st.divider()

        if st.button("🚪 Logout", use_container_width=True):
           
           st.session_state.logged_in = False
           st.session_state.username = ""
           st.session_state.messages = []
           st.rerun()
        

    
        
    # Main Chat Area
    st.markdown("""
    <h1 style='color:white;text-align:center'>
    🌍 Plan Your Next Adventure
    </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align:center;color:white;font-size:18px;margin-bottom:25px;'>
    Flights • Hotels • Attractions • Local Trends
    </div>
    """, unsafe_allow_html=True)
    
    # Empty State Configuration
    if not st.session_state.messages:

        c1,c2,c3 = st.columns(3)

        with c1:
            st.image(
        "https://images.unsplash.com/photo-1516483638261-f4dbaf036963"
        )
            st.caption("🏖 Bali Escape")

        with c2:
            st.image(
        "https://images.unsplash.com/photo-1527631746610-bca00a040d60"
        )
            st.caption("🗼 Paris Adventure")

        with c3:
            st.image(
        "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee"
        )
            st.caption("🏔 Swiss Alps")

        st.info(
        "Ask me to plan flights, hotels, itineraries and local experiences."
        )
        
    # Render History
    for msg in st.session_state.messages:
        avatar = "👤" if msg["role"] == "user" else "✈️"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

    # Chat Input & Processing
    if prompt := st.chat_input("Where are we going?"):
        
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="✈️"):
            with st.spinner("Agents are researching..."):
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/{st.session_state.username}/chat",
                        json={"message": prompt}
                    )
                    
                    if response.status_code == 200:
                        ai_response = response.json().get("response", "No response received.")
                        st.markdown(ai_response)
                        st.session_state.messages.append({"role": "assistant", "content": ai_response})
                    elif response.status_code == 404:
                        st.error("Session invalid. Please log out.")
                    else:
                        st.error(f"Error: {response.text}")
                except requests.exceptions.ConnectionError:
                    st.error("Cannot connect to backend.")

# --- App Routing ---
if not st.session_state.logged_in:
    auth_page()
else:
    chat_page()
    st.image