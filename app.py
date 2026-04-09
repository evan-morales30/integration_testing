import streamlit as st

# Set up session state variables
if "multiplier" not in st.session_state:
    st.session_state.multiplier = 1

if "count" not in st.session_state:
    st.session_state.count = 0

# Set up callbacks for inputs
def increment():
    st.session_state.count += st.session_state.multiplier

def decrement():
    st.session_state.count -= st.session_state.multiplier
    if st.session_state.count < 0:
        st.session_state.count = 0

# Write to page
with st.expander("Options"):
    # Using radio for exclusive selection: 1x, 10x, or 100x
    mode = st.radio(
        "Increment Mode",
        options=[1, 10, 100],
        index=0,
        format_func=lambda x: f"{x}x mode",
        key="multiplier"
    )

st.write(f"Total count is {st.session_state.count}")

st.button(
    f"plus {st.session_state.multiplier}",
    key="increment",
    on_click=increment,
)
st.button(
    f"minus {st.session_state.multiplier}",
    key="decrement",
    on_click=decrement,
)