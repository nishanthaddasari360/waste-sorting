import streamlit as st

# Page configuration
st.set_page_config(
    page_title="EcoSort - Waste Sorting Guide",
    page_icon="♻️",
    layout="centered"
)

# Initialize session state
if "users" not in st.session_state:
    st.session_state.users = {
        "admin": {"password": "1234", "points": 0}
    }

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "identified" not in st.session_state:
    st.session_state.identified = False

if "completed" not in st.session_state:
    st.session_state.completed = False

# Waste information
waste_data = {
    "Plastic": {
        "category": "Dry Waste",
        "method": [
            "Wash plastic containers.",
            "Remove food and liquid residue.",
            "Separate plastic bottles and containers.",
            "Put them in the dry waste recycling bin."
        ],
        "points": 10
    },

    "Paper": {
        "category": "Dry Waste",
        "method": [
            "Collect newspapers and waste paper.",
            "Keep paper clean and dry.",
            "Separate cardboard from other waste.",
            "Send it to a paper recycling center."
        ],
        "points": 10
    },

    "Food Waste": {
        "category": "Wet Waste",
        "method": [
            "Collect fruit and vegetable peels.",
            "Separate food waste from plastic.",
            "Put food waste in a compost bin.",
            "Use the compost as natural fertilizer."
        ],
        "points": 15
    },

    "Battery": {
        "category": "Hazardous Waste",
        "method": [
            "Never throw batteries into regular bins.",
            "Keep used batteries in a safe container.",
            "Avoid damaging or opening batteries.",
            "Take them to an authorized battery collection center."
        ],
        "points": 20
    }
}

# Application title
st.title("♻️ EcoSort")
st.subheader("Waste Sorting and Recycling Guide")

st.write("Learn how to sort waste, recycle materials and earn reward points!")

# ---------------- LOGIN PAGE ----------------

if not st.session_state.logged_in:

    menu = st.selectbox(
        "Choose Option",
        ["Login", "Register"]
    )

    if menu == "Login":

        st.header("🔐 User Login")

        username = st.text_input("Enter Username")
        password = st.text_input(
            "Enter Password",
            type="password"
        )

        if st.button("Login"):

            if username in st.session_state.users:

                if st.session_state.users[username]["password"] == password:

                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.success("Login Successful!")
                    st.rerun()

                else:
                    st.error("Incorrect Password")

            else:
                st.error("User Not Found")

        st.info("Demo Login: admin / 1234")

    # ---------------- REGISTER PAGE ----------------

    elif menu == "Register":

        st.header("📝 Create New Account")

        new_user = st.text_input("Create Username")
        new_password = st.text_input(
            "Create Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        if st.button("Register"):

            if not new_user or not new_password:
                st.warning("Please fill all fields.")

            elif new_user in st.session_state.users:
                st.error("Username already exists.")

            elif new_password != confirm_password:
                st.error("Passwords do not match.")

            else:
                st.session_state.users[new_user] = {
                    "password": new_password,
                    "points": 0
                }

                st.success("Registration Successful! Please Login.")

# ---------------- MAIN DASHBOARD ----------------

else:

    username = st.session_state.username

    st.sidebar.title("🌱 EcoSort Menu")

    st.sidebar.write("Welcome, " + username)

    page = st.sidebar.radio(
        "Navigate",
        [
            "Dashboard",
            "Identify Waste",
            "Recycling Guide",
            "My Rewards",
            "Logout"
        ]
    )

    # ---------------- DASHBOARD ----------------

    if page == "Dashboard":

        st.header("🏠 User Dashboard")

        st.success("Welcome to EcoSort, " + username + "!")

        points = st.session_state.users[username]["points"]

        st.metric("⭐ Total Reward Points", points)

        st.write("### What can you do?")
        st.write("♻️ Identify different waste materials.")
        st.write("🌱 Learn proper recycling methods.")
        st.write("🏆 Complete recycling activities and earn points.")
        st.write("🌍 Help keep the environment clean.")

    # ---------------- IDENTIFY WASTE ----------------

    elif page == "Identify Waste":

        st.header("♻️ Identify Your Waste")

        waste = st.selectbox(
            "Select your waste item",
            list(waste_data.keys())
        )

        if st.button("Identify Waste"):

            st.session_state.identified = True
            st.session_state.selected_waste = waste
            st.session_state.completed = False

        if st.session_state.identified:

            selected = st.session_state.selected_waste
            category = waste_data[selected]["category"]

            st.success("Category: " + category)

            st.write("### Recycling Instructions")

            for step in waste_data[selected]["method"]:
                st.write("✅ " + step)

            st.info(
                "Complete the recycling activity to earn "
                + str(waste_data[selected]["points"])
                + " points!"
            )

            if st.button("I Have Recycled This Waste"):

                if not st.session_state.completed:

                    reward = waste_data[selected]["points"]

                    st.session_state.users[username]["points"] += reward

                    st.session_state.completed = True

                    st.balloons()

                    st.success(
                        "Congratulations! You earned "
                        + str(reward)
                        + " points!"
                    )

                else:
                    st.warning("Points already awarded for this activity.")

    # ---------------- RECYCLING GUIDE ----------------

    elif page == "Recycling Guide":

        st.header("🌱 How to Recycle Waste")

        for item, details in waste_data.items():

            with st.expander(item):

                st.write("Category: " + details["category"])

                st.write("### Steps to Recycle")

                for step in details["method"]:
                    st.write("✅ " + step)

                st.write(
                    "🏆 Reward: "
                    + str(details["points"])
                    + " points"
                )

    # ---------------- REWARDS PAGE ----------------

    elif page == "My Rewards":

        st.header("🏆 My Rewards")

        points = st.session_state.users[username]["points"]

        st.metric("Your Total Points", points)

        st.write("### Reward Levels")

        if points >= 100:
            st.success("🥇 Gold Eco Champion!")

        elif points >= 50:
            st.success("🥈 Silver Eco Champion!")

        elif points >= 20:
            st.info("🥉 Bronze Eco Champion!")

        else:
            st.info("🌱 Keep Recycling to Earn More Points!")

        st.progress(min(points / 100, 1.0))

        st.write("Reach 100 points to become a Gold Eco Champion!")

    # ---------------- LOGOUT PAGE ----------------

    elif page == "Logout":

        st.header("🚪 Logout")

        st.write("Are you sure you want to logout?")

        if st.button("Confirm Logout"):

            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.identified = False
            st.session_state.completed = False

            st.success("Logged out successfully!")

            st.rerun()

st.divider()

st.caption("🌍 EcoSort - Reduce Waste, Reuse Materials, Recycle for a Better Future.")
