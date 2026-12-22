import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(layout="wide")
#st.set_page_config(initial_sidebar_state="expanded") 
#st.title("🎈 Decarbonizationn Model")
st.markdown("<h1 style='text-align: center;'>🎈 Decarbonization Model</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-style: italic; color: gray;'>This app models baseline vs. post-transition energy, emissions, and cash flow.</p>", unsafe_allow_html=True)
#st.write("This app helps you visualize the emissions cutdown, annual carbon tax savings, and payback periods")

left_panel, main_canvas = st.columns([1, 3], gap="large")
with left_panel:
    with st.container(border=True):
        st.subheader("Controls")
#with st.sidebar:
        st.title("My Sidebar")
        grid = st.selectbox("Select Regional Grid mix", ["US", "EU", "UK", "Coal-Heavy", "Nuclear/Hydro"])
        elec= st.number_input("Enter Annual Electricity Use (MWh/yr)", min_value=0, max_value=1000000000, value=100)
        gas = st.number_input("Enter Annual Natural Gas Use (MMBtu/yr)", min_value=0, max_value=1000000000, value=100)
        tax = st.slider("Carbon Tax($/ton)", min_value=0, max_value=200, value=25)
        elec_price = st.number_input("Local Energy Tarrif(Electricity)", min_value=0, max_value=1000000000, value=100)
        gas_price = st.number_input("Local Energy Tarrif(Gas)", min_value=0, max_value=1000000000, value=100)
        Pr1 = st.checkbox("Clean_Power_PPA", value=False)
        Pr2 = st.checkbox("Waste_Heat_Recovery", value=False)
        Pr3 = st.checkbox("Heat_Pump_Electrification", value=False)
with main_canvas: 
  cols = st.columns(4)
  cols[0].metric("Annual CO2 Abatement", "100", "+10%")
  cols[1].metric("Annual Carbon Tax Savings", "$50k", "-5%")
  cols[2].metric("Estimated Project CAPEX", "4.2 Yrs", "-0.5")
  cols[3].metric("Simple Payback Period", "85%", "+3%")    

  mid_left, mid_right = st.columns(2)
#with mid_left:
#    st.subheader("Emissions Breakdown")
#   chart_data = pd.DataFrame({
#        "Year": ["Baseline", "Post Transition"],
#        "Emissions":["21", "22"],       
#    })
#    st.bar_chart(chart_data, x="Year", y=["Emissions"], stack=True)
  with mid_left:
    
    st.subheader("Emissions Breakdown                                                    ")
    years = ["Baseline", "Post Transition"]
    scope1 = [23, 10]
    scope2 = [40, 30]


    fig, ax = plt.subplots(figsize=(6, 3))
    ax.bar(years, scope1, label="Process Heat")
    ax.bar(years, scope2, bottom=scope1, label="Electricity")
    ax.legend()
    ax.set_ylabel("Emissions (tCO₂e)")
    st.pyplot(fig)   

  with mid_right:
    st.subheader("Engineering & Financial Audit")
    table = pd.DataFrame({
        "": [
            "Electricity (MWh)",
            "Fuel / Gas (MMBtu)",
            "Scope 1 Emissions (tCO₂e)",
            "Scope 2 Emissions (tCO₂e)",
            "Total CO₂ (tCO₂e)",
            "Net Annual Cash Flow ($)"
        ],
           "Baseline":[1,2,3,4,5,6],
            "Post-Transition":[1,2,3,4,5,6],
            "Change": ["-64%", "-60%", "-60%", "-64%", "-62%", "+26%"]
                             })
    st.dataframe(table, use_container_width=True, hide_index=True, height=250)

_, bottom_right = st.columns([3, 1])

with bottom_right:
    csv_data = table.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Export Summary",
        data=csv_data,
        file_name="decarbonization_audit.csv",
        mime="text/csv",
        use_container_width=True
    )