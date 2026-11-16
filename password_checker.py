import streamlit as st

# Add you own conditions if you like
conditions = {
    'More than 8 characters': lambda pw: len(pw) > 8,
    'At least one uppercase letter': lambda pw: any(char.isupper() for char in pw),
    'At lease one lowercase letter': lambda pw: any(char.islower() for char in pw),
    'At lease one special character':
        lambda pw: any(char in ",.!?@#$%^&*()-_+=|\\/:;<>~" for char in pw),
}

def get_password_properties(password):
    """Returns a dictionary with the properties of the password."""
    return {condition: check(password) for condition, check in conditions.items()}

st.title("Password Checker")
password = st.text_input("Enter your password", type="password")
properties = get_password_properties(password)

if st.button("Check Password"):
    st.write("Password Properties:")
    for condition, is_met in properties.items():
        st.write(f"{condition}: {'✅' if is_met else '❌'}")
        