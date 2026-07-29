import math
import streamlit as st

st.title("Fund Allocation Calculator")

# Step 1: Choose source path
source_choice = st.selectbox(
    "From Salary or Fund?",
    ["Select source...", "Salary", "Fund"]
)

step = 0.05  # RM0.05 rounding rule

if source_choice == "Salary":
    st.markdown("### Salary-Based Allocation")
    st.info("Min: 10% | Max: 27.50%")
    
    gross_salary = st.number_input("Enter Gross Salary (RM):", value=5000.00, step=100.00)
    allocation_pct = st.slider(
        "Allocation Percentage (%):", 
        min_value=10.0, 
        max_value=27.5, 
        value=10.0, 
        step=0.5
    )
    
    if st.button("Calculate"):
        fund_a = round(gross_salary * (allocation_pct / 100.0), 2)
        
        # Apply 0.05 flooring rule to Funds B and C
        raw_b = fund_a * (allocation_pct / 100.0)
        fund_b = math.floor(raw_b / step + 1e-9) * step
        fund_c = fund_b
        
        total_deduction = fund_a + fund_b + fund_c
        
        st.markdown("---")
        st.subheader("Salary Allocation Breakdown")
        st.write(f"**Fund A ({allocation_pct}% of Gross):** RM {fund_a:.2f}")
        st.write(f"**Fund B (Floored to 0.05):** RM {fund_b:.2f}")
        st.write(f"**Fund C (Floored to 0.05):** RM {fund_c:.2f}")
        st.markdown("---")
        st.write(f"**Total Deduction from Salary:** RM {total_deduction:.2f}")

elif source_choice == "Fund":
    st.markdown("### Fund-Based Allocation")
    st.info("Min Total: 12% | Max Total: 33% (Divider logic applied to maximize Fund A)")
    
    total_target = st.number_input("Enter Total Fund Amount (RM):", value=250.00, step=0.05)
    
    if st.button("Calculate"):
        fund_b = math.floor((total_target / 12) / step + 1e-9) * step
        fund_c = fund_b
        fund_a = total_target - (fund_b + fund_c)
        
        st.markdown("---")
        st.subheader("Fund Breakdown Results")
        st.write(f"**Fund A:** RM {fund_a:.2f}")
        st.write(f"**Fund B:** RM {fund_b:.2f}")
        st.write(f"**Fund C:** RM {fund_c:.2f}")
        st.markdown("---")
        st.write(f"**Total:** RM {total_target:.2f} *(Exact)*")
