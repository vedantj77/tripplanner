import streamlit as st
import re
import sys
import traceback
from datetime import datetime

# Try to import LLM modules with error handling
try:
    from llm import generate_itinerary_llm
    LLM_AVAILABLE = True
except ImportError as e:
    st.warning(f"LLM module import warning: {e}")
    LLM_AVAILABLE = False
    generate_itinerary_llm = None
except Exception as e:
    st.warning(f"LLM loading issue: {e}")
    LLM_AVAILABLE = False
    generate_itinerary_llm = None

try:
    from workflow import app as workflow_app
    WORKFLOW_AVAILABLE = True
except:
    WORKFLOW_AVAILABLE = False
    workflow_app = None

try:
    from helper_func import clean_weather
    HELPER_AVAILABLE = True
except:
    HELPER_AVAILABLE = False
    clean_weather = None

try:
    from predefined_itineraries import ITINERARIES
    PREDEFINED_AVAILABLE = True
except:
    PREDEFINED_AVAILABLE = False
    ITINERARIES = {}

import pandas as pd
import requests

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="🌍 Travel Planner AI | Smart Itinerary Generator",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===============================
# DARK THEME CSS
# ===============================
st.markdown("""
<style>
    /* Dark theme base */
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background-color: #0E1117;
    }
    
    /* Header with gradient - Dark theme version */
    .gradient-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
        text-align: center;
    }
    
    /* Card styling - Dark theme */
    .stCard {
        background: #1E1E1E;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        margin-bottom: 1rem;
        border: 1px solid #333333;
    }
    
    /* Sidebar styling - Dark theme */
    section[data-testid="stSidebar"] {
        background-color: #1E1E1E;
    }
    
    section[data-testid="stSidebar"] .stCard {
        background: #262626;
    }
    
    /* Button styling - Dark theme */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 500;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.4);
    }
    
    /* Form styling - Dark theme */
    .stForm {
        background: #1E1E1E;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
        border: 1px solid #333333;
    }
    
    /* Weather card */
    .weather-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    /* Day card - Dark theme */
    .day-card {
        background: #262626;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 4px solid #4CAF50;
        color: #E0E0E0;
    }
    
    /* Metric cards - Dark theme */
    .metric-card {
        background: #1E1E1E;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.2);
        border: 1px solid #333333;
        color: #FAFAFA;
    }
    
    /* Tab styling - Dark theme */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background-color: #262626;
        padding: 0.5rem;
        border-radius: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #1E1E1E;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 500;
        color: #E0E0E0;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #667eea !important;
        color: white !important;
    }
    
    /* Divider styling */
    hr {
        margin: 2rem 0;
        border: none;
        height: 1px;
        background: linear-gradient(to right, transparent, #667eea, transparent);
    }
    
    /* Text input styling for dark theme */
    .stTextInput > div > div > input {
        background-color: #262626;
        color: #FAFAFA;
        border: 1px solid #444444;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
    }
    
    /* Selectbox styling for dark theme */
    .stSelectbox > div > div {
        background-color: #262626;
        color: #FAFAFA;
        border: 1px solid #444444;
    }
    
    /* Number input styling for dark theme */
    .stNumberInput > div > div > input {
        background-color: #262626;
        color: #FAFAFA;
        border: 1px solid #444444;
    }
    
    /* Multiselect styling for dark theme */
    .stMultiSelect > div > div {
        background-color: #262626;
        color: #FAFAFA;
        border: 1px solid #444444;
    }
    
    /* Slider styling for dark theme */
    .stSlider > div > div > div {
        background-color: #262626;
    }
    
    /* Checkbox styling for dark theme */
    .stCheckbox > label {
        color: #E0E0E0;
    }
    
    /* Dataframe styling for dark theme */
    .stDataFrame {
        background-color: #1E1E1E;
    }
    
    /* Metric value styling */
    [data-testid="stMetricValue"] {
        color: #FAFAFA !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #B0B0B0 !important;
    }
    
    /* Expander styling for dark theme */
    .streamlit-expanderHeader {
        background-color: #262626;
        color: #E0E0E0;
        border: 1px solid #333333;
    }
    
    .streamlit-expanderContent {
        background-color: #1E1E1E;
        color: #E0E0E0;
    }
    
    /* Status styling for dark theme */
    [data-testid="stStatus"] {
        background-color: #262626;
        border: 1px solid #333333;
    }
    
    /* Text color for all text elements */
    p, h1, h2, h3, h4, h5, h6, span, div, label {
        color: #FAFAFA !important;
    }
    
    /* Caption text color */
    .stCaption {
        color: #B0B0B0 !important;
    }
    
    /* Help text color */
    [data-testid="stHelp"] {
        color: #888888 !important;
    }
</style>
""", unsafe_allow_html=True)

# ===============================
# SIDEBAR - FIXED WITH UNIQUE KEYS
# ===============================
with st.sidebar:
    # Using columns to create card-like appearance
    col1, col2, col3 = st.columns([1, 6, 1])
    with col2:
        st.markdown("### ⚙️ Settings")
    
    st.markdown("---")
    
    # Display preferences
    st.markdown("#### 📊 Display Options")
    col1, col2 = st.columns(2)
    with col1:
        show_weather = st.checkbox("Weather", value=True, help="Show weather forecast", key="sidebar_weather")
    with col2:
        show_stats = st.checkbox("Statistics", value=True, help="Show trip statistics", key="sidebar_stats")
    
    detailed_view = st.checkbox("Detailed View", value=True, help="Show detailed itinerary", key="sidebar_detailed")
    
    st.markdown("---")
    
    # System status
    st.markdown("#### 🖥 System Status")
    status_col1, status_col2 = st.columns(2)
    with status_col1:
        if LLM_AVAILABLE:
            st.success("🤖 LLM Ready")
        else:
            st.warning("⚠️ LLM Offline")
    with status_col2:
        if PREDEFINED_AVAILABLE:
            st.success(f"📋 {len(ITINERARIES)} Itineraries")
        else:
            st.warning("⚠️ No Predefined")
    
    st.markdown("---")
    
    # Quick actions
    st.markdown("#### ⚡ Quick Actions")
    action_col1, action_col2 = st.columns(2)
    with action_col1:
        if st.button("🔄 Reset", width='stretch', help="Clear all inputs", key="sidebar_reset"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    with action_col2:
        if st.button("💾 Save", width='stretch', help="Save itinerary", key="sidebar_save"):
            st.success("Saved! (Demo)")
    
    st.markdown("---")
    
    # About section
    st.markdown("#### ℹ️ About")
    st.caption("AI-powered travel planner that creates personalized itineraries based on your preferences.")

# ===============================
# MAIN HEADER
# ===============================
# Create gradient header using columns
header_col1, header_col2, header_col3 = st.columns([1, 3, 1])
with header_col2:
    st.markdown("""
    <div class="gradient-header">
        <h1 style="margin: 0; font-size: 2.5rem;">🌍 AI Travel Planner</h1>
        <p style="margin: 0; opacity: 0.9; font-size: 1.1rem;">Plan your perfect trip with intelligent itinerary generation</p>
    </div>
    """, unsafe_allow_html=True)

# ===============================
# QUICK PICKS - UPDATED WITH ALL DESTINATIONS
# ===============================
st.markdown("### 🚀 Quick Picks")
st.caption("Click on a destination to auto-fill the form")

# Updated popular destinations to match your predefined itineraries
popular_dests = {
    "Goa": {"emoji": "🏖️", "color": "#FF6B6B", "key": "goa"},
    "Kerala": {"emoji": "🛶", "color": "#4ECDC4", "key": "kerala"},
    "Kashmir": {"emoji": "🏔️", "color": "#45B7D1", "key": "kashmir"},
    "Himachal Pradesh": {"emoji": "⛰️", "color": "#96CEB4", "key": "himachal pradesh"},
    "Uttarakhand": {"emoji": "🏞️", "color": "#FECA57", "key": "uttarakhand"},
    "Meghalaya": {"emoji": "🌧️", "color": "#FF9FF3", "key": "meghalaya"},
    "Paris": {"emoji": "🗼", "color": "#54A0FF", "key": "paris"},
    "Tokyo": {"emoji": "🗾", "color": "#5F27CD", "key": "tokyo"},
    "Bali": {"emoji": "🌴", "color": "#FF6B6B", "key": "bali"},
    "Switzerland": {"emoji": "🏔️", "color": "#4ECDC4", "key": "switzerland"},
    "Rome": {"emoji": "🏛️", "color": "#45B7D1", "key": "rome"}
}

# Create 4 columns for quick picks
cols = st.columns(4)
for idx, (dest, info) in enumerate(popular_dests.items()):
    with cols[idx % 4]:
        # Custom button styling
        button_style = f"""
        <style>
            div[data-testid="column"]:nth-of-type({(idx % 4) + 1}) button {{
                background: {info['color']} !important;
                color: white !important;
            }}
        </style>
        """
        st.markdown(button_style, unsafe_allow_html=True)
        
        if st.button(
            f"{info['emoji']} {dest}",
            key=f"quick_{dest}",
            width='stretch',
            help=f"Plan a trip to {dest}"
        ):
            st.session_state.destination_input = dest
            st.session_state.quick_pick = dest
            st.rerun()

st.markdown("---")

# ===============================
# FALLBACK ITINERARY GENERATOR
# ===============================
def generate_fallback_itinerary(destination: str, days: int, budget: int, interests: list) -> str:
    """Generate a simple itinerary when LLM is not available"""
    
    interest_str = ", ".join(interests) if interests else "general exploration"
    
    itinerary = f"""
## 🗺️ {days}-Day Trip to {destination}

**Budget:** ₹{budget:,}  
**Interests:** {interest_str}

### Day 1: Arrival & Exploration
- **Morning:** Arrive in {destination}, check into accommodation
- **Afternoon:** Explore the local area, visit main attractions
- **Evening:** Enjoy local cuisine, relax and acclimatize

"""
    
    if days > 1:
        itinerary += """
### Day 2: Main Attractions
- **Morning:** Visit top-rated landmarks and historical sites
- **Afternoon:** Try local food specialties
- **Evening:** Cultural experiences or entertainment

"""
    
    if days > 2:
        itinerary += """
### Day 3: Nature & Adventure
- **Morning:** Outdoor activities based on your interests
- **Afternoon:** Shopping for souvenirs and local products
- **Evening:** Farewell dinner with local specialties

"""
    
    if days > 3:
        for day in range(4, days + 1):
            itinerary += f"""
### Day {day}: Extended Exploration
- **Morning:** Optional day trip or deeper exploration
- **Afternoon:** Relaxation or additional activities
- **Evening:** Enjoy local nightlife or cultural shows

"""
    
    itinerary += f"""
## 💰 Budget Breakdown (Estimated)
- Accommodation: ₹{budget * 0.4:,.0f} (40%)
- Food & Dining: ₹{budget * 0.25:,.0f} (25%)
- Transportation: ₹{budget * 0.2:,.0f} (20%)
- Activities: ₹{budget * 0.1:,.0f} (10%)
- Shopping/Misc: ₹{budget * 0.05:,.0f} (5%)

## 📝 Tips for Your Trip
1. Check local weather forecast before packing
2. Book accommodations in advance for better rates
3. Try local transportation for authentic experience
4. Keep emergency contacts and documents handy
5. Respect local customs and traditions

*Note: This is a template itinerary. For personalized recommendations, try when LLM service is available.*
"""
    
    return itinerary

# ===============================
# MAIN FORM - FIXED LABELS
# ===============================
st.markdown("### ✨ Plan Your Trip")

# Create form with card-like appearance
form_container = st.container()
with form_container:
    # Add visual container for form
    st.markdown('<div class="stForm">', unsafe_allow_html=True)
    
    with st.form("travel_form", border=False):
        # Two-column layout
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📍 Destination Details")
            
            # Destination input with icon
            destination = st.text_input(
                "**Destination**",
                value=st.session_state.get("destination_input", ""),
                placeholder="Enter city or country...",
                help="Where do you want to go?"
            )
            
            # Trip duration with visual slider - FIXED LABEL
            st.markdown("**Trip Duration**")
            trip_days = st.select_slider(
                "Select number of days",
                options=[3, 5, 7],
                value=3,
                label_visibility="collapsed"
            )
            st.caption(f"Selected: **{trip_days} day{'s' if trip_days > 1 else ''}**")
        
        with col2:
            st.markdown("#### 💰 Budget & Interests")
            
            # Budget slider with currency - FIXED LABEL
            st.markdown("**Budget**")
            budget = st.select_slider(
                "Select budget range",
                options=[5000, 10000, 25000, 50000, 100000, 200000, 500000],
                value=50000,
                label_visibility="collapsed",
                format_func=lambda x: f"₹{x:,}"
            )
            st.caption(f"Budget: **₹{budget:,}**")
            
            # Interests with emojis
            interests = st.multiselect(
                "**Your Interests**",
                ["🍕 Food & Dining", "🎨 Art & Culture", "🏛️ History", 
                 "🌿 Nature & Parks", "🛍️ Shopping", "🏄 Adventure", 
                 "🏖️ Beach", "📸 Photography", "🎭 Entertainment"],
                default=["🍕 Food & Dining", "🏛️ History"],
                placeholder="Select your interests..."
            )
        
        # Submit button centered
        _, center_col, _ = st.columns([1, 2, 1])
        with center_col:
            submitted = st.form_submit_button(
                "**🚀 Generate Smart Itinerary**",
                type="primary",
                use_container_width=True
            )
    
    st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# HELPER FUNCTIONS
# ===============================
def clean_llm_output(text: str) -> str:
    """Clean LLM output"""
    if not text:
        return ""
    
    text = re.sub(r"!\[.*?\]\(.*?\)", "", text)
    
    stop_phrases = (
        "help:", "if you need", "let me know", "clarification",
        "i can help", "feel free", "screenshot", "image:", "imgur"
    )
    
    lines = text.splitlines()
    cleaned_lines = []
    
    for line in lines:
        line_lower = line.lower()
        if any(p in line_lower for p in stop_phrases):
            break
        if line.strip() and not line_lower.startswith("note:"):
            cleaned_lines.append(line.strip())
    
    return "\n".join(cleaned_lines)

def get_weather_forecast(city: str):
    """Get weather forecast"""
    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_resp = requests.get(
            geo_url,
            params={"name": city, "count": 5},
            timeout=5
        )
        geo_data = geo_resp.json()
        
        if "results" not in geo_data:
            return None, None
        
        results = sorted(
            geo_data["results"],
            key=lambda x: x.get("population", 0),
            reverse=True
        )
        
        lat = results[0]["latitude"]
        lon = results[0]["longitude"]
        country = results[0].get("country", "")
        
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_resp = requests.get(
            weather_url,
            params={
                "latitude": lat,
                "longitude": lon,
                "daily": "temperature_2m_min,temperature_2m_max",
                "timezone": "auto"
            },
            timeout=5
        )
        
        daily = weather_resp.json().get("daily", {})
        if not daily:
            return None, None
        
        df = pd.DataFrame({
            "Date": daily["time"],
            "Min (°C)": daily["temperature_2m_min"],
            "Max (°C)": daily["temperature_2m_max"]
        })
        
        return df, country
        
    except Exception as e:
        print("Weather error:", e)
        return None, None

# ===============================
# OUTPUT SECTION
# ===============================
if submitted:
    if not destination.strip():
        st.error("❌ Please enter a destination")
        st.stop()
    
    # Create tabs
    tab1, tab2, tab3 = st.tabs(["📋 Itinerary", "🌤️ Weather", "📊 Statistics"])
    
    with st.spinner("🤔 Planning your perfect trip..."):
        # Clean destination key for lookup
        dest_key = destination.strip().lower()
        
        # Special handling for multi-word destinations
        dest_key_mapping = {
            "himachal": "himachal pradesh",
            "himachal pradesh": "himachal pradesh",
            "uttarakhand": "uttarakhand",
            "goa": "goa",
            "kerala": "kerala",
            "meghalaya": "meghalaya",
            "kashmir": "kashmir",
            "tokyo": "tokyo",
            "bali": "bali",
            "paris": "paris",
            "switzerland": "switzerland",
            "rome": "rome"
        }
        
        # Check if destination is in our predefined list
        matched_key = None
        for key in dest_key_mapping:
            if key in dest_key:
                matched_key = dest_key_mapping[key]
                break
        
        # Tab 1: Itinerary
        with tab1:
            try:
                # Check if we have a predefined itinerary
                if PREDEFINED_AVAILABLE and matched_key and matched_key in ITINERARIES and trip_days in ITINERARIES[matched_key]:
                    st.success(f"✅ Using curated itinerary for {destination}")
                    
                    # Get the itinerary
                    itinerary = ITINERARIES[matched_key][trip_days]
                    
                    # Get destination info if available
                    if "best_time" in ITINERARIES[matched_key]:
                        with st.expander("📌 **Destination Information**", expanded=True):
                            col1, col2 = st.columns(2)
                            with col1:
                                st.markdown(f"**Best Time to Visit:**\n{ITINERARIES[matched_key]['best_time']}")
                            with col2:
                                st.markdown(f"**Things to Carry:**\n{ITINERARIES[matched_key]['things_to_carry']}")
                    
                elif LLM_AVAILABLE and generate_itinerary_llm:
                    with st.status("🤖 Generating AI itinerary...", expanded=True) as status:
                        st.write("Analyzing your preferences...")
                        st.write("Researching destinations...")
                        itinerary = generate_itinerary_llm(
                            destination=destination,
                            days=trip_days,
                            budget=budget,
                            interests=[i.split(" ")[-1] for i in interests]
                        )
                        status.update(label="✅ Itinerary generated!", state="complete")
                
                else:
                    st.info("⚠️ Using fallback itinerary (LLM service offline)")
                    itinerary = generate_fallback_itinerary(
                        destination=destination,
                        days=trip_days,
                        budget=budget,
                        interests=[i.split(" ")[-1] for i in interests]
                    )
                
                # Display itinerary in card format
                st.markdown(f"### 📅 {trip_days}-Day Itinerary for {destination}")
                
                # Stats row
                stats_col1, stats_col2, stats_col3 = st.columns(3)
                with stats_col1:
                    st.metric("Total Budget", f"₹{budget:,}")
                with stats_col2:
                    st.metric("Per Day", f"₹{budget//trip_days:,}")
                with stats_col3:
                    st.metric("Trip Duration", f"{trip_days} day{'s' if trip_days > 1 else ''}")
                
                # Display itinerary
                st.markdown(itinerary)
                
            except Exception as e:
                st.error(f"Error generating itinerary: {str(e)}")
                st.info("Using fallback itinerary due to error")
                itinerary = generate_fallback_itinerary(
                    destination=destination,
                    days=trip_days,
                    budget=budget,
                    interests=[i.split(" ")[-1] for i in interests]
                )
                st.markdown(itinerary)
            
            # Export options - FIXED WITH UNIQUE KEYS
            st.markdown("---")
            st.markdown("#### 📁 Export Options")
            export_col1, export_col2, export_col3 = st.columns(3)
            with export_col1:
                if st.button("📄 Save as PDF", width='stretch', key="export_pdf"):
                    st.info("Feature coming soon!")
            with export_col2:
                if st.button("📱 Mobile View", width='stretch', key="export_mobile"):
                    st.info("Feature coming soon!")
            with export_col3:
                if st.button("📋 Copy Text", width='stretch', key="export_copy"):
                    st.success("Copied to clipboard!")
        
        # Tab 2: Weather
        with tab2:
            if show_weather:
                try:
                    weather_df, country = get_weather_forecast(destination)
                    
                    if weather_df is not None:
                        st.markdown(f"""
                        <div class="weather-card">
                            <h3 style="margin: 0;">🌤️ Weather Forecast for {destination}</h3>
                            <p style="margin: 0; opacity: 0.9;">{country} | Next 7 days</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Display as a nice table
                        st.dataframe(
                            weather_df,
                            column_config={
                                "Date": st.column_config.DateColumn("📅 Date"),
                                "Min (°C)": st.column_config.NumberColumn("❄️ Min", format="%.1f°C"),
                                "Max (°C)": st.column_config.NumberColumn("🔥 Max", format="%.1f°C")
                            },
                            width='stretch',
                            hide_index=True
                        )
                        
                        # Simple chart
                        if len(weather_df) > 0:
                            st.line_chart(weather_df.set_index("Date"))
                    else:
                        st.info("🌡️ Weather data not available for this location")
                except Exception as e:
                    st.warning(f"Could not fetch weather data: {str(e)}")
        
        # Tab 3: Statistics
        with tab3:
            if show_stats:
                st.markdown("### 📊 Trip Statistics")
                
                # Budget breakdown
                st.markdown("#### 💰 Budget Breakdown")
                categories = ["Accommodation", "Food", "Transport", "Activities", "Miscellaneous"]
                percentages = [40, 25, 20, 10, 5]
                amounts = [budget * p/100 for p in percentages]
                
                # Display as columns
                cols = st.columns(5)
                for idx, (cat, pct, amt) in enumerate(zip(categories, percentages, amounts)):
                    with cols[idx]:
                        st.markdown(f"""
                        <div class="metric-card">
                            <h4 style="margin: 0; color: #667eea;">{cat}</h4>
                            <p style="font-size: 1.5rem; margin: 0.5rem 0; font-weight: bold;">₹{amt:,.0f}</p>
                            <p style="margin: 0; color: #B0B0B0;">{pct}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                
                # More stats
                st.markdown("---")
                st.markdown("#### 📈 Trip Overview")
                
                overview_col1, overview_col2, overview_col3 = st.columns(3)
                with overview_col1:
                    st.metric("Total Budget", f"₹{budget:,}")
                with overview_col2:
                    st.metric("Daily Budget", f"₹{budget//trip_days:,}")
                with overview_col3:
                    st.metric("Total Days", f"{trip_days}")
                
                # Interests visualization
                st.markdown("---")
                st.markdown("#### 🎯 Your Interests")
                for interest in interests:
                    st.markdown(f"<div style='color: #E0E0E0;'>• {interest}</div>", unsafe_allow_html=True)

# ===============================
# FOOTER
# ===============================
st.markdown("---")
footer_col1, footer_col2, footer_col3 = st.columns([1, 2, 1])
with footer_col2:
    st.markdown("""
    <div style="text-align: center; color: #888888; padding: 2rem;">
        <p style="margin: 0; color: #B0B0B0;"><strong>🌍 Travel Planner AI</strong></p>
        <p style="margin: 0; font-size: 0.9rem; color: #888888;">Powered by LangGraph & Streamlit</p>
        <p style="margin: 0; font-size: 0.8rem; color: #666666;">Generate personalized travel itineraries with AI intelligence</p>
    </div>
    """, unsafe_allow_html=True)