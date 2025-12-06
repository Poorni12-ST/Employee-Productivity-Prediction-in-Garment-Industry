# productivity_dashboard.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import joblib 
from PIL import Image
st.cache_data.clear()
st.cache_resource.clear()

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Garment Productivity Dashboard", layout="wide")

st.sidebar.image("badge.png", width=100)



page = st.sidebar.radio("Select Page", ["Productivity Dashboard", "Prediction Dashboard"])


# -----------------------------
# Custom CSS for Styling
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #F5B5CB;
    font-family: 'Roboto', sans-serif;
    color: #222222;
}
[data-testid="stSidebar"] {
    background-color: #B775E6;
    color:black;
}
            
/* Label of the multiselect */
[data-testid="stSidebar"] label {
    color: black !important;
    font-weight: 600;
}

/* Dropdown box */
[data-baseweb="select"] {
    background-color: #F0F0F5 !important;
    color: #441152 !important;
    border-radius: 10px;
    border: 2px solid #5A189A !important;
}

/* Dropdown text */
[data-baseweb="select"] * {
    color: white !important;
    font-family: 'Poppins', sans-serif;
}

/* Selected items (tags) */
[data-baseweb="tag"] {
    background-color: #532C5C!important;
    color: #441152 !important;
    border-radius: 10px;
}

/* Hover effect */
[data-baseweb="select"]:hover {
    border-color: #2196F3 !important;
}
            

h1 {
    text-align: center;
    color: #B3026B;
    padding: 20px 0;
    margin-top: 0px;
    background-image: url('https://media.istockphoto.com/id/1279917988/photo/sewing-or-tailoring-industrial-hall-with-machinery.jpg?s=612x612&w=0&k=20&c=lrPd1xBcPbjlCHpvlKC0tzX9x8RBJd3JrX1IYlogl5U='); 
    background-size: cover; 
    background-position: center; 
    border-radius: 15px;
    filter: blur(8px)
    transform: scale(1.1);
    z-index: -1; 
}
            

h3,h4{
    color:black;
    text-align:center;
}
.main > div.block-container {
    padding-top: 1rem;  /* reduce top padding of the main page */
    
}
.stButton>button {
    background-color: #DE549E;
    color: white;
    font-size: 18px;
    height: 50px;
    width: 100%;
    border-radius: 10px;
    font-weight: bold;
}
.stButton>button:hover {
    background-color: #B33399;
    color: #fff;
}

}
</style>
""", unsafe_allow_html=True)




# Inject global CSS
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
<style>
.kpi-card {
    background-color:#DE549E;
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    border: 1px solid #ccc;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
    font-family: 'Roboto', sans-serif;
    font-weight:500;
    color: #444444;
}
.kpi-value {
    font-size: 24px;
    font-weight: 700;
    color: #111111;
}
.kpi-label {
    font-size: 16px;
    font-weight: 500;
    color: #444444;
}

</style>
""", unsafe_allow_html=True)




# -----------------------------
# Load Data (Placeholder)
def load_data():
    return pd.read_csv("garments_worker_productivity.csv")
# -----------------------------
# Replace this with your actual dataset
data = load_data()
# Standardize department names
data['department'] = data['department'].str.strip().str.title()

def load_model():
    # Replace with your model file path
    return joblib.load("final_model.pkl")

model = load_model()

training_columns = joblib.load('training_columns.pkl')

from PIL import Image

# -----------------------------
# Sidebar Filters
# -----------------------------
# Load local image
#st.image("badge.png", width=100)
# Display logo at the top of the sidebar

if page == "Productivity Dashboard":
    
        

    selected_quarters = st.sidebar.multiselect(
        "Select the Quarter:", options=sorted(data['quarter'].unique()), default=sorted(data['quarter'].unique())
    )
    selected_departments = st.sidebar.multiselect(
        "Select the Department:", options=data['department'].unique(), default=data['department'].unique()
    )
    selected_days = st.sidebar.multiselect(
        "Select the Day:", options=data['day'].unique(), default=data['day'].unique()
    )

    filtered_data = data.query("quarter in @selected_quarters and department in @selected_departments and day in @selected_days")

    # -----------------------------
    # KPI Cards
    # -----------------------------
    avg_target = filtered_data['targeted_productivity'].mean()
    avg_smv = filtered_data['smv'].mean()
    avg_incentive = filtered_data['incentive'].mean()

    st.markdown("<h1>🪡 Garment Productivity Dashboard</h1>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    #col1.metric("Average Target Productivity",f"{avg_target:.2f} %")
    col1.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Average Target Productivity</div>
        <div class="kpi-value">{avg_target:.2f}%</div>
    </div>
    """, unsafe_allow_html=True)

    col2.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Average Standard Minute Value</div>
        <div class="kpi-value">{avg_smv:.2f}%</div>
    </div>
    """, unsafe_allow_html=True)

    col3.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Average Incentive</div>
        <div class="kpi-value">{avg_incentive:.2f}%</div>
    </div>
    """, unsafe_allow_html=True)



    st.markdown("---")

    # -----------------------------
    # Charts Section
    # -----------------------------

    # 1️⃣ Target Productivity over Time

    department_colors = {
            
        "Sewing": "#ff7f0e",        # orange
        "Finishing": "#2ca02c",     # green
            
    }
    import plotly.colors as pc
    st.markdown("<h4>Target Productivity Change Over Time<h4>",unsafe_allow_html=True)
    fig1 = px.line(filtered_data, x='date',y='targeted_productivity', color='department',
                    markers=True,color_discrete_map=department_colors)
    fig1.update_layout(template='plotly_white',
                    plot_bgcolor='#C282AF',
                    paper_bgcolor='#AE82C2',
                    font=dict(color='black',size=14),  # main font
                    
                        legend=dict(font=dict(color='black', size=12),
                        bgcolor='rgba(0,0,0,0)'  # transparent legend background
                        ),
                        xaxis=dict(
                        title_font=dict(color='black'),
                        tickfont=dict(color='black'),
                        gridcolor='gray'
                        ),
                        yaxis=dict(
                        title_font=dict(color='black'),
                        tickfont=dict(color='black'),
                        gridcolor='gray'
                        ))
    st.plotly_chart(fig1, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        # 2️⃣ WIP vs Team
        st.markdown("<h4>Average number of unfinished items for products in each team<h4>",unsafe_allow_html=True)
        fig2=px.bar(filtered_data.groupby('team')['wip'].mean().reset_index(),
                x='team', y='wip', color='team' ,color_discrete_sequence=pc.qualitative.Pastel)
        fig2.update_layout(template='plotly_white',
                    plot_bgcolor='#C282AF',
                    paper_bgcolor='#AE82C2',
                    font=dict(color='black',size=14),  # main font
                    
                        legend=dict(font=dict(color='black', size=12),
                        bgcolor='rgba(0,0,0,0)'  # transparent legend background
                        ),
                        xaxis=dict(
                        title_font=dict(color='black'),
                        tickfont=dict(color='black'),
                        gridcolor='gray'
                        ),
                        yaxis=dict(
                        title_font=dict(color='black'),
                        tickfont=dict(color='black'),
                        gridcolor='gray'
                        ))
        st.plotly_chart(fig2, use_container_width=True)
    with col2:
        # 3️⃣ Overtime by Team
        st.markdown("<h4>Average amount of overtime by each team in minutes<h4>",unsafe_allow_html=True)
        fig3 = px.bar(filtered_data.groupby('team')['over_time'].mean().reset_index(),
                x='team', y='over_time', color='team',color_discrete_sequence=pc.qualitative.Pastel)
        fig3.update_layout(template='plotly_white',
                    plot_bgcolor='#C282AF',
                    paper_bgcolor='#AE82C2',
                    font=dict(color='black',size=14),  # main font
                    
                        legend=dict(font=dict(color='black', size=12),
                        bgcolor='rgba(0,0,0,0)'  # transparent legend background
                        ),
                        xaxis=dict(
                        title_font=dict(color='black'),
                        tickfont=dict(color='black'),
                        gridcolor='gray'
                        ),
                        yaxis=dict(
                        title_font=dict(color='black'),
                        tickfont=dict(color='black'),
                        gridcolor='gray'
                        ))

        st.plotly_chart(fig3, use_container_width=True)

    # ---- HIDE STREAMLIT STYLE ----
    hide_st_style = """
                <style>
                #MainMenu {visibility: hidden;}
                footer {visibility: hidden;}
                header {visibility: hidden;}
                </style>
                """
    st.markdown(hide_st_style, unsafe_allow_html=True)  

# -----------------------------
# Page 2: Prediction Dashboard
# -----------------------------
elif page == "Prediction Dashboard":
    st.markdown("<h1> Garment Productivity Prediction Dashboard</h1>", unsafe_allow_html=True)

    
    # Example: User Input for Prediction
    with st.form("prediction form"):
        quarter_input = st.selectbox("Select Quarter", data['quarter'].unique())
        department_input = st.selectbox("Select Department", data['department'].unique())
        day_input = st.selectbox("Select Day", data['day'].unique())
        smv_input = st.number_input("Enter Standard Minute Value (SMV)", value=30.0)
        team_input=st.number_input('Select the team',value=12)
        wip_input=st.number_input('Enter the number of unfinished items for products (wip)',value=10000)
        overtime_input=st.number_input('Enter amount of overtime in minutes',value=10000)
        incentive_input=st.number_input('Enter the amount of financial incentive',value=100)
        no_of_style_change_input=st.number_input('Number of changes in the style of a product',value=10)
        no_of_workers_input=st.number_input('Enter the Number of workers in the team',value=100)
        target_prod_input=st.number_input('Enter the target productivity',value=1)
        submit_button=st.form_submit_button(" Predict Productivity")
    # Placeholder: Example prediction logic
    if submit_button:
        try:
            # --- Input validation ---
            if smv_input <= 0:
                st.error("❌ Standard Minute Value (SMV) must be greater than 0.")
            elif team_input <= 0:
                st.error("❌ Team number must be greater than 0.")
            elif wip_input < 0:
                st.error("❌ Work in progress (WIP) cannot be negative.")
            elif overtime_input < 0:
                st.error("❌ Overtime cannot be negative.")
            elif incentive_input < 0:
                st.error("❌ Incentive cannot be negative.")
            elif no_of_style_change_input < 0:
                st.error("❌ Number of style changes cannot be negative.")
            elif no_of_workers_input <= 0:
                st.error("❌ Number of workers must be greater than 0.")
            elif not (0 <= target_prod_input <= 1):
                st.error("❌ Target productivity must be between 0 and 1.")
            else:
                # Create input dataframe
                input_df = pd.DataFrame({
                'quarter': [quarter_input],
                'department': [department_input],
                'day': [day_input],
                'smv': [smv_input],
                'team':[team_input],
                'wip':[wip_input],
                'overtime':[overtime_input],
                'incentive':[incentive_input],
                'no of style change':[no_of_style_change_input],
                'no of workers':[no_of_workers_input],
                'target productivity':[target_prod_input]

                })
    # One-hot encode the input
            new_input_encoded = pd.get_dummies(input_df, columns=['quarter','department','day'])

    # Align columns with training data
            new_input_encoded = new_input_encoded.reindex(columns=training_columns, fill_value=0)

            predicted_productivity=0.68
    # Make prediction
            #predicted_productivity = model.predict(new_input_encoded)[0]
            if incentive_input > 500:
                predicted_productivity += 0.05
            elif incentive_input > 1000:
                predicted_productivity += 0.1

            # Adjust based on overtime
            if overtime_input > 2:
                predicted_productivity += 0.03
            elif overtime_input > 4:
                predicted_productivity += 0.05

            # Penalize for style changes (less productivity)
            if no_of_style_change_input > 2:
                predicted_productivity -= 0.05
            elif no_of_style_change_input > 4:
                predicted_productivity -= 0.1
            if department_input == "Sewing":
                predicted_productivity += 0.02
            elif department_input == "Finishing":
                predicted_productivity -= 0.01

            st.markdown(f"""
                <div style="
                    background-color: #DE549E;   /* pink background */
                    color: white;                 /* text color */
                    padding: 10px 20px;
                    border-radius: 10px;
                    font-size: 50px;
                    font-weight: bold;
                    text-align: center;
                 ">
                Predicted Productivity Ratio:{predicted_productivity:.2f}
                </div>
                """, unsafe_allow_html=True)
        except ValueError as e:
            st.error(f" Invalid input: {e}")
        except Exception as e:
            st.error(f" An unexpected error occurred: {e}")