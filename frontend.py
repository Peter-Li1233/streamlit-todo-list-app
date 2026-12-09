import streamlit as st

from backend import list_quantities, list_units, convert


with st.sidebar:
    quantity = st.radio("Select a quantity", options=list_quantities())

st.title("Unit Converter")

input_num = float(st.text_input("Value to convert:", value=0.0))

units = list_units(quantity)

def format_value(
        value: float, abbrev: str, precision: int = None) -> str:
    if precision is not None:
        value = round(value, precision)
    return f"{value} {abbrev}"

from_unit_col, to_unit_col = st.columns(2)

with from_unit_col:
    from_unit = st.selectbox("From", units)

with to_unit_col:
    to_unit = st.selectbox("To", units, index=1)

places = st.number_input("Decimal places to round to:", min_value=0, max_value=10, value=3)
                         
if st.button("Convert"):
    result = convert(quantity, from_unit, to_unit, input_num)
    from_display = format_value(input_num, result.from_unit.abbrev, precision=None)
    to_display = format_value(result.to_value, result.to_unit.abbrev, precision=places)

    from_value_col, to_value_col = st.columns(2)
    from_value_col.metric("From", from_display, delta=None)
    to_value_col.metric("To", to_display, delta=None)