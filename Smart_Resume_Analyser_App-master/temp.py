import streamlit as st
import pandas as pd
import base64
import time
import datetime
from pymongo import MongoClient

# Function to connect to MongoDB
def connect_to_mongodb():
    try:
        client = MongoClient('mongodb://localhost:27017/')  # Update if using a remote server
        db = client['sra']  # Database name (replace with your preferred name)
        collection = db['user_data']  # Collection name (replace with your preferred name)
        st.success("Connected to MongoDB successfully!")
        return collection
    except Exception as e:
        st.error(f"Error connecting to MongoDB: {e}")
        return None

# Function to insert data into MongoDB
def insert_data(collection, name, email, resume_score, timestamp, pages):
    try:
        data = {
            "Name": name,
            "Email": email,
            "Resume_Score": str(resume_score),
            "Timestamp": timestamp,
            "Pages": str(pages)
        }
        collection.insert_one(data)
        st.success("Data inserted successfully!")
    except Exception as e:
        st.error(f"Error inserting data: {e}")

# Function to fetch data for admin view
def fetch_all_data(collection):
    try:
        data = list(collection.find({}))
        df = pd.DataFrame(data, columns=['_id', 'Name', 'Email', 'Resume_Score', 'Timestamp', 'Pages'])
        return df
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return None

# Function to generate CSV download link
def get_table_download_link(df, filename, text):
    csv = df.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    href = f'<a href="data:file/csv;base64,{b64}" download="{filename}">{text}</a>'
    return href

# Main Streamlit app
def run():
    st.set_page_config(page_title="My App with MongoDB")
    st.title("My Application")

    # Connect to MongoDB
    collection = connect_to_mongodb()
    if collection is None:
        return

    # Sidebar for user selection
    st.sidebar.markdown("# Choose User")
    activities = ["Normal User", "Admin"]
    choice = st.sidebar.selectbox("Choose among the given options:", activities)

    # Normal User Section
    if choice == "Normal User":
        st.subheader("User Input Section")
        name = st.text_input("Enter your name")
        email = st.text_input("Enter your email")
        resume_score = st.slider("Select a resume score", 0, 100, 50)
        pages = st.number_input("Number of resume pages", min_value=1, value=1)

        if st.button("Submit"):
            ts = time.time()
            timestamp = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d_%H:%M:%S')
            insert_data(collection, name, email, resume_score, timestamp, pages)
            st.write(f"Submitted: {name}, {email}, Score: {resume_score}, Pages: {pages}, Time: {timestamp}")

    # Admin Section
    elif choice == "Admin":
        st.subheader("Admin Dashboard")
        admin_user = st.text_input("Username")
        admin_pass = st.text_input("Password", type="password")
        
        if st.button("Login"):
            if admin_user == "admin" and admin_pass == "admin123":  # Replace with your credentials
                st.success(f"Welcome, {admin_user}!")
                
                # Fetch and display data
                df = fetch_all_data(collection)
                if df is not None:
                    st.header("User Data")
                    st.dataframe(df)
                    st.markdown(get_table_download_link(df, "user_data.csv", "Download Report"), unsafe_allow_html=True)
            else:
                st.error("Invalid credentials")

if __name__ == "__main__":
    run()