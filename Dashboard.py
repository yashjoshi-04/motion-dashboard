import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta
import warnings
import hashlib
import base64
import os
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Motion Ventures Portfolio Dashboard",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def load_logo():
    """Load Motion Ventures logo from local file if available"""
    logo_files = ['motion_vc_logo.png', 'motion_logo.png', 'motion_logo.svg', 'motion_ventures_logo.png', 'logo.png']
    
    for logo_file in logo_files:
        if os.path.exists(logo_file):
            try:
                with open(logo_file, "rb") as f:
                    logo_data = base64.b64encode(f.read()).decode()
                return f"data:image/png;base64,{logo_data}"
            except:
                continue
    
    # Return SVG fallback if no logo file found
    return """data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMTAwIDIwIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciPjxkZWZzPjxsaW5lYXJHcmFkaWVudCBpZD0ibG9nb0dyYWRpZW50IiB4MT0iMCUiIHkxPSIwJSIgeDI9IjEwMCUiIHkyPSIwJSI+PHN0b3Agb2Zmc2V0PSIwJSIgc3R5bGU9InN0b3AtY29sb3I6IzJkNmE1YTtzdG9wLW9wYWNpdHk6MSIgLz48c3RvcCBvZmZzZXQ9IjEwMCUiIHN0eWxlPSJzdG9wLWNvbG9yOiM0YThiN2E7c3RvcC1vcGFjaXR5OjEiIC8+PC9saW5lYXJHcmFkaWVudD48L2RlZnM+PHRleHQgeD0iMCIgeT0iMTUiIGZvbnQtZmFtaWx5PSJJbnRlciwgc2Fucy1zZXJpZiIgZm9udC1zaXplPSIxNCIgZm9udC13ZWlnaHQ9IjcwMCIgZmlsbD0idXJsKCNsb2dvR3JhZGllbnQpIj5tb3Rpb248L3RleHQ+PHBhdGggZD0iTTg1LDYgUTg4LDIgOTEsNiBROTQsMTAgOTcsNiIgc3Ryb2tlPSJ1cmwoI2xvZ29HcmFkaWVudCkiIHN0cm9rZS13aWR0aD0iMi41IiBmaWxsPSJub25lIi8+PHBhdGggZD0iTTg1LDE0IFE4OCwxMCA5MSwxNCBROTQsMTggOTcsMTQiIHN0cm9rZT0idXJsKCNsb2dvR3JhZGllbnQpIiBzdHJva2Utd2lkdGg9IjIuNSIgZmlsbD0ibm9uZSIvPjwvc3ZnPg=="""

# Authentication
def check_password():
    """Returns `True` if the user had the correct password."""
    
    def password_entered():
        """Checks whether a password entered by the user is correct."""
        if hashlib.sha256(st.session_state["password"].encode()).hexdigest() == "249e59e08bcf193668c99e98ada726eae35de7b0b45afe7f243d63367c95ca7e":
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if st.session_state.get("password_correct", False):
        return True

    # Motion Ventures Login Page with cream background
    st.markdown("""
    <style>
        .stApp {
            background: #f5f4f0 !important;
        }
        
        .motion-logo {
            text-align: center;
            margin-bottom: 2rem;
        }
        
        .motion-logo img {
            max-width: 250px;
            height: auto;
        }
        
        .login-subtitle {
            text-align: center;
            color: #1a4f5c !important;
            margin-bottom: 2rem;
            font-size: 1.2rem;
            font-weight: 500;
            font-family: 'Source Serif Pro', serif !important;
        }
        
        .stTextInput > div > div > input {
            background: rgba(255, 255, 255, 0.95) !important;
            border: 2px solid rgba(255, 255, 255, 0.3) !important;
            color: #2d6a5a !important;
            border-radius: 10px !important;
            padding: 12px 16px !important;
            font-size: 16px !important;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #2d6a5a !important;
            box-shadow: 0 0 0 3px rgba(45, 106, 90, 0.3) !important;
        }
        
        .stTextInput label {
            color: #1a4f5c !important;
            font-weight: 500 !important;
            font-family: 'Source Serif Pro', serif !important;
        }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    
    # Load and display logo inside the green container
    logo_src = load_logo()
    st.markdown(f"""
    <div class="motion-logo">
        <img src="{logo_src}" alt="Motion Ventures">
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<p class="login-subtitle">Portfolio Dashboard Access</p>', unsafe_allow_html=True)
    st.text_input("Enter Password", type="password", on_change=password_entered, key="password")
    
    if "password_correct" in st.session_state:
        st.error("Incorrect password. Please try again.")
    
    st.markdown('</div>', unsafe_allow_html=True)
    return False

# Motion Ventures Custom CSS - Cream Background
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Source+Serif+Pro:wght@400;600;700&display=swap');
    
    # /* Hide Streamlit elements */
    # MainMenu {visibility: hidden;}
    # footer {visibility: hidden;}
    # header {visibility: hidden;}
    
    /* Motion Ventures Colors - Updated to match logo */
    :root {
        --motion-cream: #f5f4f0;
        --motion-dark-teal: #0b2b28;
        --motion-teal: #0b2b28;
        --motion-light-teal: #4a8b7a;
        --motion-accent: #6db5a3;
        --motion-white: #ffffff;
        --motion-dark-text: #2d3748;
        --motion-success: #38a169;
        --motion-warning: #ed8936;
        --motion-error: #e53e3e;
    }
    
    /* Global app styling - CREAM BACKGROUND */
    .stApp {
        background: var(--motion-cream) !important;
        color: var(--motion-dark-teal) !important;
        font-family: 'Source Serif Pro', 'Inter', serif !important;
    }
    
    /* Fade-in animation */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .fade-in {
        animation: fadeInUp 0.6s ease-out;
    }
    
    /* Main content area - Clean styling */
    .main .block-container {
        background: transparent !important;
        padding: 1rem !important;
        margin-top: 0 !important;
        animation: fadeInUp 0.8s ease-out;
    }
    
    /* Logo container integrated in header */
    .motion-logo-main {
        margin-right: 1rem;
    }
    
    .motion-logo-main img {
        max-width: 250px;
        height: auto;
    }
    
    /* Header with Motion branding */
    .motion-header {
        display: flex;
        color: var(--motion-white) !important;
        align-items: center;
        justify-content: center;
        padding: 1.5rem;
        margin-bottom: 1rem;
        margin-top: 0;
        background: var(--motion-dark-teal) !important;;
        border-radius: 15px;
        animation: fadeInUp 0.6s ease-out;
        box-shadow: 0 4px 20px rgba(45, 106, 90, 0.2);
    }
    
    .motion-logo-main {
        margin-right: 1rem;
    }
    
    .motion-logo-main img {
        max-width: 250px;
        height: auto;
    }
    
    # .header-title {
    #     font-size: 1.8rem;
    #     font-weight: 600;
    #     color: var(--motion-white) !important;
    #     margin: 0;
    #     font-family: 'Source Serif Pro', serif !important;
    # }
    
    /* Horizontal filters */
    # .top-filters {
    #     background: var(--motion-white) !important;
    #     border-radius: 12px !important;
    #     padding: 1.5rem !important;
    #     margin-bottom: 1.5rem !important;
    #     border: 1px solid rgba(45, 106, 90, 0.1) !important;
    #     box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05) !important;
    #     animation: fadeInUp 0.7s ease-out;
    # }
    
    /* Filters toggle button */
    .stButton > button {
        background: var(--motion-white) !important;
        color: var(--motion-dark-text) !important;
        border: none !important;
        padding: 10px 20px !important;
        border-radius: 25px !important;
        font-weight: 500 !important;
        cursor: pointer !important;
        box-shadow: 0 4px 15px rgba(45, 106, 90, 0.2) !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        background: var(--motion-white) !important;
        transform: translateY(-2px) !important;
    }
    
    /* Section headers - Clean and professional */
    .section-divider {
        font-size: 1.6rem !important;
        font-weight: 700 !important;
        color: var(--motion-white) !important;
        text-align: center !important;
        margin: 2rem 0 1.5rem 0 !important;
        padding: 1rem 2rem !important;
        background: linear-gradient(90deg, var(--motion-teal) 0%, var(--motion-light-teal) 100%) !important;
        border-radius: 12px !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
        animation: fadeInUp 0.8s ease-out;
        box-shadow: 0 4px 20px rgba(45, 106, 90, 0.2);
        font-family: 'Source Serif Pro', serif !important;
    }
    
    .subsection-header {
        font-size: 1.3rem !important;
        font-weight: 600 !important;
        color: var(--motion-dark-text) !important;
        margin: 1.5rem 0 1rem 0 !important;
        border-bottom: 2px solid var(--motion-accent) !important;
        padding-bottom: 0.5rem !important;
        animation: fadeInUp 0.7s ease-out;
        font-family: 'Source Serif Pro', serif !important;
    }
    
    /* Metric cards - Clean white cards */
    .metric-card {
        background: var(--motion-white) !important;
        padding: 1.5rem !important;
        border-radius: 12px !important;
        border: 1px solid rgba(45, 106, 90, 0.1) !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08) !important;
        text-align: center !important;
        margin: 0.5rem 0 !important;
        transition: all 0.3s ease !important;
        animation: fadeInUp 0.9s ease-out;
    }
    
    .metric-card:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 30px rgba(45, 106, 90, 0.15) !important;
    }
    
    .metric-value {
        font-size: 2rem !important;
        font-weight: 700 !important;
        color: var(--motion-teal) !important;
        margin-bottom: 0.5rem !important;
        font-family: 'Source Serif Pro', serif !important;
    }
    
    .metric-label {
        font-size: 0.875rem !important;
        color: var(--motion-dark-text) !important;
        font-weight: 500 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    .metric-formula {
        font-size: 0.75rem !important;
        color: #718096 !important;
        font-style: italic !important;
        margin-top: 0.25rem !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    /* Chart containers - Clean white background */
    .plotly-graph-div {
        background: var(--motion-white) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(45, 106, 90, 0.1) !important;
        padding: 1rem !important;
        margin: 0.5rem 0 !important;
        box-shadow: 0 2px 15px rgba(0, 0, 0, 0.05) !important;
        animation: fadeInUp 1s ease-out;
    }
    
    /* Streamlit metric containers */
    div[data-testid="metric-container"] {
        background: var(--motion-white) !important;
        border: 1px solid rgba(45, 106, 90, 0.1) !important;
        padding: 1rem !important;
        border-radius: 12px !important;
        box-shadow: 0 2px 15px rgba(0, 0, 0, 0.05) !important;
        animation: fadeInUp 0.8s ease-out;
    }
    
    div[data-testid="metric-container"] label {
        color: var(--motion-dark-text) !important;
        font-weight: 500 !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    div[data-testid="metric-container"] div[data-testid="metric-value"] {
        color: var(--motion-teal) !important;
        font-weight: 700 !important;
        font-family: 'Source Serif Pro', serif !important;
    }
    
    /* Filter styling */
    .stSelectbox label, .stMultiSelect label {
        color: var(--motion-dark-text) !important;
        font-weight: 500 !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        background: var(--motion-white) !important;
        border: 1px solid rgba(45, 106, 90, 0.2) !important;
        border-radius: 8px !important;
        color: var(--motion-dark-text) !important;
    }
    
    /* Dropdown options styling - Dark teal background with white text */
    .stSelectbox div[data-baseweb="select"] > div,
    .stMultiSelect div[data-baseweb="select"] > div {
        background: var(--motion-white) !important;
        color: var(--motion-teal) !important;
    }
    
    /* Dropdown menu styling - Dark teal background */
    .stSelectbox div[role="listbox"],
    .stMultiSelect div[role="listbox"] {
        background: var(--motion-dark-teal) !important;
        border: 1px solid var(--motion-dark-teal) !important;
    }
    
    /* Dropdown option styling - Dark teal background with white text */
    .stSelectbox div[role="option"],
    .stMultiSelect div[role="option"] {
        background: var(--motion-dark-teal) !important;
        color: var(--motion-white) !important;
    }
    
    /* Dropdown option hover styling */
    .stSelectbox div[role="option"]:hover,
    .stMultiSelect div[role="option"]:hover {
        background: var(--motion-teal) !important;
        color: var(--motion-white) !important;
    }
    
    /* Remove any unwanted white containers */
    .stContainer, .element-container {
        background: transparent !important;
    }
    
    /* Fix filter dropdown text colors */
    .stSelectbox div[data-baseweb="select"] span,
    .stMultiSelect div[data-baseweb="select"] span,
    .stSelectbox option,
    .stMultiSelect option {
        color: var(--motion-teal) !important;
    }
    
    /* DataFrame styling */
    .stDataFrame {
        background: var(--motion-white) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(45, 106, 90, 0.1) !important;
        animation: fadeInUp 1.1s ease-out;
        box-shadow: 0 2px 15px rgba(0, 0, 0, 0.05) !important;
    }
    
    /* Status indicators */
    .status-healthy { 
        color: var(--motion-success) !important; 
        font-weight: 600 !important;
        background: rgba(56, 161, 105, 0.1) !important;
        padding: 0.25rem 0.5rem !important;
        border-radius: 6px !important;
    }
    .status-warning { 
        color: var(--motion-warning) !important; 
        font-weight: 600 !important;
        background: rgba(237, 137, 54, 0.1) !important;
        padding: 0.25rem 0.5rem !important;
        border-radius: 6px !important;
    }
    .status-critical { 
        color: var(--motion-error) !important; 
        font-weight: 600 !important;
        background: rgba(229, 62, 62, 0.1) !important;
        padding: 0.25rem 0.5rem !important;
        border-radius: 6px !important;
    }
    
    /* Fix any remaining white text */
    h1, h2, h3, h4, h5, h6, p, span, div {
        color: var(--motion-dark-text) !important;
    }
    
    /* Portfolio Dashboard title - WHITE COLOR (change this if needed) */
    # .header-title {
    #     color: #ffffff !important;
    # }
    
    /* Remove all unwanted white boxes and containers */
    .stApp > div:first-child,
    .stApp > div:first-child > div,
    .stApp > div:first-child > div > div,
    .main .block-container > div:first-child {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }
    
    /* Ensure no random white containers appear */
    .element-container:not(.metric-card):not(.plotly-graph-div):not(.top-filters):not([data-testid="metric-container"]) {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }
    
    /* Specific fixes for filter elements */
    .stSelectbox div[data-baseweb="select"] span,
    .stMultiSelect div[data-baseweb="select"] span {
        color: var(--motion-dark-text) !important;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and process portfolio data from Excel file"""
    try:
        portfolio_data = pd.read_excel('vc_portfolio_data.xlsx', sheet_name='Portfolio_Companies')
        fund_data = pd.read_excel('vc_portfolio_data.xlsx', sheet_name='Fund_Metrics')
        
        date_columns = ['Last_Updated', 'Investment_Date']
        for col in date_columns:
            if col in portfolio_data.columns:
                portfolio_data[col] = pd.to_datetime(portfolio_data[col])
        
        return portfolio_data, fund_data
    
    except FileNotFoundError:
        st.error("Excel file 'vc_portfolio_data.xlsx' not found!")
        return None, None
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None, None

def calculate_portfolio_health(df):
    """Calculate overall portfolio health metrics"""
    if df is None or df.empty:
        return {}
    
    total_companies = len(df)
    healthy_companies = len(df[df['Health_Status'] == 'Healthy'])
    warning_companies = len(df[df['Health_Status'] == 'Warning'])
    critical_companies = len(df[df['Health_Status'] == 'Critical'])
    
    total_investment = df['Total_Investment_M'].sum()
    current_valuation = df['Current_Valuation_M'].sum()
    
    return {
        'total_companies': total_companies,
        'healthy_companies': healthy_companies,
        'warning_companies': warning_companies,
        'critical_companies': critical_companies,
        'total_investment': total_investment,
        'current_valuation': current_valuation,
        'portfolio_multiple': current_valuation / total_investment if total_investment > 0 else 0
    }

def create_portfolio_overview_chart(df):
    """Create colorful portfolio overview pie chart"""
    if df is None or df.empty:
        return go.Figure()
    
    sector_values = df.groupby('Sector')['Current_Valuation_M'].sum().reset_index()
    
    # Vibrant, professional color palette
    colorful_palette = [
        '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', 
        '#FFEAA7', '#DDA0DD', '#98D8C8', '#F7DC6F',
        '#BB8FCE', '#85C1E9', '#82E0AA', '#F8C471'
    ]
    
    fig = px.pie(
        sector_values, 
        values='Current_Valuation_M', 
        names='Sector',
        title='Portfolio Distribution by Sector',
        color_discrete_sequence=colorful_palette
    )
    
    fig.update_traces(
        textposition='none',
        hovertemplate='<b>%{label}</b><br>Value: $%{value:.1f}M<br>Percentage: %{percent}<extra></extra>'
    )
    
    fig.update_layout(
        showlegend=True,
        height=400,
        font=dict(size=11, family='Source Serif Pro', color='#2d3748'),
        title_font_size=14,
        title_x=0.5,
        title_font_color='#2d3748',
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.02,
            font=dict(color='#2d3748', size=10)
        ),
        margin=dict(l=10, r=100, t=40, b=10),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def create_performance_metrics_chart(df):
    """Create colorful performance metrics chart"""
    if df is None or df.empty:
        return go.Figure()
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('ARR Growth Rate (%)', 'Monthly Burn Rate (M$)', 'Cash Runway (months)', 'Customer Growth (%)'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]],
        vertical_spacing=0.35,
        horizontal_spacing=0.22
    )
    
    # Shorten company names to prevent overlap
    companies = [name[:12] + '...' if len(name) > 12 else name for name in df['Company_Name'].tolist()]
    
    # Vibrant colors for each metric
    vibrant_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    
    # ARR Growth Rate
    fig.add_trace(
        go.Bar(
            x=companies, 
            y=df['ARR_Growth_Rate'], 
            name='ARR Growth', 
            marker_color=vibrant_colors[0],
            hovertemplate='<b>%{x}</b><br>ARR Growth: %{y}%<br><i>Formula: (Current ARR - Previous ARR) / Previous ARR × 100</i><extra></extra>'
        ),
        row=1, col=1
    )
    
    # Burn Rate
    fig.add_trace(
        go.Bar(
            x=companies, 
            y=df['Monthly_Burn_Rate_M'], 
            name='Burn Rate', 
            marker_color=vibrant_colors[1],
            hovertemplate='<b>%{x}</b><br>Monthly Burn: $%{y}M<br><i>Formula: Monthly Operating Expenses</i><extra></extra>'
        ),
        row=1, col=2
    )
    
    # Cash Runway
    fig.add_trace(
        go.Bar(
            x=companies, 
            y=df['Cash_Runway_Months'], 
            name='Cash Runway', 
            marker_color=vibrant_colors[2],
            hovertemplate='<b>%{x}</b><br>Runway: %{y} months<br><i>Formula: Cash on Hand / Monthly Burn Rate</i><extra></extra>'
        ),
        row=2, col=1
    )
    
    # Customer Growth
    fig.add_trace(
        go.Bar(
            x=companies, 
            y=df['Customer_Growth_Rate'], 
            name='Customer Growth', 
            marker_color=vibrant_colors[3],
            hovertemplate='<b>%{x}</b><br>Customer Growth: %{y}%<br><i>Formula: (New Customers - Lost Customers) / Previous Total × 100</i><extra></extra>'
        ),
        row=2, col=2
    )
    
    fig.update_layout(
        height=600,
        showlegend=False,
        title_text="Key Performance Metrics by Company",
        title_x=0.5,
        font=dict(family='Source Serif Pro', color='#2d3748', size=10),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        title_font_color='#2d3748',
        title_font_size=14
    )
    
    # Clean labels to prevent overlap
    fig.update_xaxes(tickangle=45, tickfont=dict(size=9, color='#2d3748'), title_font_color='#2d3748')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0,0,0,0.1)', tickfont=dict(color='#2d3748', size=9), title_font_color='#2d3748')
    
    return fig

def create_health_status_chart(df):
    """Create health status chart"""
    if df is None or df.empty:
        return go.Figure()
    
    health_counts = df['Health_Status'].value_counts()
    
    health_colors = {
        'Healthy': '#38a169',
        'Warning': '#ed8936',
        'Critical': '#e53e3e'
    }
    
    fig = px.bar(
        x=health_counts.index,
        y=health_counts.values,
        title='Portfolio Health Status',
        color=health_counts.index,
        color_discrete_map=health_colors
    )
    
    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Companies: %{y}<extra></extra>'
    )
    
    fig.update_layout(
        showlegend=False,
        height=400,
        xaxis_title="Health Status",
        yaxis_title="Number of Companies",
        font=dict(family='Source Serif Pro', color='#2d3748', size=11),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        title_x=0.5,
        title_font_color='#2d3748',
        title_font_size=14,
        xaxis=dict(tickfont=dict(color='#2d3748'), title_font_color='#2d3748'),
        yaxis=dict(tickfont=dict(color='#2d3748'), title_font_color='#2d3748')
    )
    
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0,0,0,0.1)')
    
    return fig

def create_fund_performance_chart(fund_data):
    """Create colorful fund performance chart"""
    if fund_data is None or fund_data.empty:
        return go.Figure()
    
    metrics = ['IRR_Percent', 'TVPI', 'DPI', 'RVPI']
    values = [fund_data[metric].iloc[0] for metric in metrics]
    labels = ['IRR (%)', 'TVPI', 'DPI', 'RVPI']
    
    formulas = [
        'Internal Rate of Return: Annualized return rate',
        'Total Value to Paid-in: (Distributions + Residual Value) / Paid-in Capital',
        'Distributions to Paid-in: Distributions / Paid-in Capital',
        'Residual Value to Paid-in: Residual Value / Paid-in Capital'
    ]
    
    # Vibrant fund colors
    fund_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    
    fig = go.Figure(data=[
        go.Bar(
            x=labels, 
            y=values, 
            marker_color=fund_colors,
            hovertemplate='<b>%{x}</b><br>Value: %{y}<br><i>%{customdata}</i><extra></extra>',
            customdata=formulas
        )
    ])
    
    fig.update_layout(
        title='Fund Performance Metrics',
        height=400,
        yaxis_title="Value",
        font=dict(family='Source Serif Pro', color='#2d3748', size=11),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        title_x=0.5,
        title_font_color='#2d3748',
        title_font_size=14,
        xaxis=dict(tickfont=dict(color='#2d3748'), title_font_color='#2d3748'),
        yaxis=dict(tickfont=dict(color='#2d3748'), title_font_color='#2d3748')
    )
    
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0,0,0,0.1)')
    
    return fig

def create_valuation_timeline(df):
    """Create colorful timeline chart"""
    if df is None or df.empty:
        return go.Figure()
    
    df_sorted = df.sort_values('Investment_Date')
    
    fig = go.Figure()
    
    # Investment amounts
    fig.add_trace(go.Scatter(
        x=df_sorted['Investment_Date'],
        y=df_sorted['Total_Investment_M'],
        mode='markers+lines',
        name='Investment Amount',
        line=dict(color='#FF6B6B', width=3),
        marker=dict(size=8, color='#FF6B6B'),
        hovertemplate='<b>Investment</b><br>Date: %{x}<br>Amount: $%{y}M<extra></extra>'
    ))
    
    # Current valuations
    fig.add_trace(go.Scatter(
        x=df_sorted['Investment_Date'],
        y=df_sorted['Current_Valuation_M'],
        mode='markers+lines',
        name='Current Valuation',
        line=dict(color='#4ECDC4', width=3),
        marker=dict(size=8, color='#4ECDC4'),
        hovertemplate='<b>Current Valuation</b><br>Date: %{x}<br>Value: $%{y}M<extra></extra>'
    ))
    
    fig.update_layout(
        title='Investment vs Current Valuation Timeline',
        xaxis_title='Investment Date',
        yaxis_title='Value (Millions USD)',
        height=400,
        hovermode='x unified',
        font=dict(family='Source Serif Pro', color='#2d3748', size=11),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        title_x=0.5,
        title_font_color='#2d3748',
        title_font_size=14,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color='#2d3748', size=10)
        ),
        xaxis=dict(tickfont=dict(color='#2d3748', size=10), title_font_color='#2d3748'),
        yaxis=dict(tickfont=dict(color='#2d3748', size=10), title_font_color='#2d3748')
    )
    
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0,0,0,0.1)')
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0,0,0,0.1)')
    
    return fig

def main():
    # Check authentication first
    if not check_password():
        return
    
    # Load data first to avoid errors
    portfolio_df, fund_df = load_data()
    
    if portfolio_df is None:
        st.stop()
    
    # Motion Ventures Header with integrated logo
    logo_src = load_logo()
    st.markdown(f"""
    <div class="motion-header">
        <div class="motion-logo-main">
            <img src="{logo_src}" alt="Motion Ventures">
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize filter state
    if 'filters_visible' not in st.session_state:
        st.session_state.filters_visible = True
    
    # Filters toggle
    if st.button("Filters" if not st.session_state.filters_visible else "Filters", key="filter_toggle"):
        st.session_state.filters_visible = not st.session_state.filters_visible
    
    # Horizontal filters
    if st.session_state.filters_visible:
        st.markdown('<div class="top-filters fade-in">', unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            company_options = sorted(portfolio_df['Company_Name'].unique().tolist())
            selected_companies = st.multiselect(
                "Search Companies",
                options=company_options,
                default=[],
                help="Type to search and select companies"
            )
        
        with col2:
            sectors = ['All'] + list(portfolio_df['Sector'].unique())
            selected_sector = st.selectbox("Sector", sectors)
        
        with col3:
            stages = ['All'] + list(portfolio_df['Investment_Stage'].unique())
            selected_stage = st.selectbox("Investment Stage", stages)
        
        with col4:
            health_statuses = ['All'] + list(portfolio_df['Health_Status'].unique())
            selected_health = st.selectbox("Health Status", health_statuses)
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        selected_companies = []
        selected_sector = 'All'
        selected_stage = 'All'
        selected_health = 'All'
    
    # Apply filters
    filtered_df = portfolio_df.copy()
    
    try:
        if selected_companies:
            filtered_df = filtered_df[filtered_df['Company_Name'].isin(selected_companies)]
        
        if selected_sector != 'All':
            filtered_df = filtered_df[filtered_df['Sector'] == selected_sector]
        if selected_stage != 'All':
            filtered_df = filtered_df[filtered_df['Investment_Stage'] == selected_stage]
        if selected_health != 'All':
            filtered_df = filtered_df[filtered_df['Health_Status'] == selected_health]
    except KeyError as e:
        st.error(f"Error applying filters: Missing column {str(e)}")
        filtered_df = portfolio_df.copy()
    
    if filtered_df.empty:
        st.warning("No data matches the selected filters. Please adjust your criteria.")
        st.stop()
    
    # Calculate metrics
    health_metrics = calculate_portfolio_health(filtered_df)
    
    # FUND PERFORMANCE SECTION
    st.markdown('<div class="section-divider fade-in">Fund Performance</div>', unsafe_allow_html=True)
    
    if fund_df is not None and not fund_df.empty:
        # Fund metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if 'IRR_Percent' in fund_df.columns:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{fund_df['IRR_Percent'].iloc[0]:.1f}%</div>
                    <div class="metric-label">Fund IRR</div>
                    <div class="metric-formula">Internal Rate of Return</div>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            if 'TVPI' in fund_df.columns:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{fund_df['TVPI'].iloc[0]:.2f}x</div>
                    <div class="metric-label">TVPI</div>
                    <div class="metric-formula">Total Value to Paid-in Capital</div>
                </div>
                """, unsafe_allow_html=True)
        
        with col3:
            if 'Total_Fund_Size_M' in fund_df.columns:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">${fund_df['Total_Fund_Size_M'].iloc[0]:.0f}M</div>
                    <div class="metric-label">Fund Size</div>
                    <div class="metric-formula">Total committed capital</div>
                </div>
                """, unsafe_allow_html=True)
        
        with col4:
            if 'Number_of_Investments' in fund_df.columns:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{fund_df['Number_of_Investments'].iloc[0]}</div>
                    <div class="metric-label">Total Investments</div>
                    <div class="metric-formula">Number of portfolio companies</div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown('<h3 class="subsection-header">Fund Metrics Breakdown</h3>', unsafe_allow_html=True)
        st.plotly_chart(create_fund_performance_chart(fund_df), use_container_width=True)
    
    # PORTFOLIO PERFORMANCE SECTION
    st.markdown('<div class="section-divider fade-in">Individual Portfolio Performance</div>', unsafe_allow_html=True)
    
    # Portfolio Overview
    st.markdown('<h3 class="subsection-header">Portfolio Overview</h3>', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{health_metrics.get('total_companies', 0)}</div>
            <div class="metric-label">Total Companies</div>
            <div class="metric-formula">Count of all portfolio investments</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">${health_metrics.get('total_investment', 0):.1f}M</div>
            <div class="metric-label">Total Investment</div>
            <div class="metric-formula">Σ(Investment Amount)</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">${health_metrics.get('current_valuation', 0):.1f}M</div>
            <div class="metric-label">Current Valuation</div>
            <div class="metric-formula">Σ(Current Company Valuation)</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        multiple = health_metrics.get('portfolio_multiple', 0)
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{multiple:.2f}x</div>
            <div class="metric-label">Portfolio Multiple</div>
            <div class="metric-formula">Current Valuation ÷ Total Investment</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Portfolio Health
    st.markdown('<h3 class="subsection-header">Portfolio Health Status</h3>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Healthy", health_metrics.get('healthy_companies', 0),
                 help="Companies with strong metrics")
    
    with col2:
        st.metric("Warning", health_metrics.get('warning_companies', 0),
                 help="Companies requiring attention")
    
    with col3:
        st.metric("Critical", health_metrics.get('critical_companies', 0),
                 help="Companies in distress")
    
    # Charts
    st.markdown('<h3 class="subsection-header">Portfolio Analytics</h3>', unsafe_allow_html=True)
    col1, col2 = st.columns([1.3, 0.7])
    
    with col1:
        st.plotly_chart(create_portfolio_overview_chart(filtered_df), use_container_width=True)
    
    with col2:
        st.plotly_chart(create_health_status_chart(filtered_df), use_container_width=True)
    
    # Performance Metrics
    st.markdown('<h3 class="subsection-header">Company Performance Metrics</h3>', unsafe_allow_html=True)
    st.plotly_chart(create_performance_metrics_chart(filtered_df), use_container_width=True)
    
    # Timeline
    st.markdown('<h3 class="subsection-header">Investment Timeline</h3>', unsafe_allow_html=True)
    st.plotly_chart(create_valuation_timeline(filtered_df), use_container_width=True)
    
    # Portfolio Details
    st.markdown('<h3 class="subsection-header">Portfolio Details</h3>', unsafe_allow_html=True)
    
    display_df = filtered_df.copy()
    key_columns = [
        'Company_Name', 'Sector', 'Investment_Stage', 'Health_Status',
        'Total_Investment_M', 'Current_Valuation_M', 'ARR_M', 
        'Monthly_Burn_Rate_M', 'Cash_Runway_Months'
    ]
    
    display_columns = [col for col in key_columns if col in display_df.columns]
    
    for col in ['Total_Investment_M', 'Current_Valuation_M', 'ARR_M', 'Monthly_Burn_Rate_M']:
        if col in display_df.columns:
            display_df[col] = display_df[col].round(2)
    
    st.dataframe(display_df[display_columns], use_container_width=True, height=400)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #718096; margin-top: 2rem; font-family: Source Serif Pro; font-size: 0.9rem;'>"
        "Motion Ventures Portfolio Dashboard • Real-time data synchronization"
        "</div>", 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()