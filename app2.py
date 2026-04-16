import streamlit as st  # For creating the web app UI
import pandas as pd  # For handling and analyzing data
import chardet  # For detecting file encoding
import matplotlib.pyplot as plt  # For visualizations (not used directly in this version but imported for future use)

# Set page title and layout of the Streamlit web app
st.set_page_config(page_title="Sales Data Analyzer", layout="wide")

# Display the title of the app
st.title("📊 Sales Data Analyzer")


# Load and apply custom CSS style to the app
with open("style.css" ) as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Upload CSV file
uploaded_file = st.file_uploader("Upload your sales CSV file", type=["csv"])



# Function to detect the encoding of the uploaded file using chardet
def detect_encoding(file):
    rawdata = file.read(10000)  # Read a sample of 10000 bytes from the file
    file.seek(0)  # Reset file pointer to the beginning after reading
    result = chardet.detect(rawdata)   # Detect encoding using chardet
    return result['encoding']   # Return the detected encoding string


# If a file is uploaded
if uploaded_file is not None:
    try:
        encoding = detect_encoding(uploaded_file)  # Detect the encoding of the uploaded file
        data = pd.read_csv(uploaded_file, encoding=encoding)  # Read the CSV file using the detected encoding 
        st.success(f"File uploaded and read successfully using encoding: `{encoding}`")   # Show success message with detected encoding

        # Preview data
        st.subheader("🔍 Data Preview")
        st.dataframe(data.head())   # Display the first few rows of the data

        # Summary statistics
        st.subheader("📈 Summary Statistics")
        st.write(data.describe(include='all'))   # Display summary statistics for all columns

        # Show columns and select for analysis
        st.subheader("🛠️ Column Selector")
        st.write("Choose columns to view insights:")
        numeric_cols = data.select_dtypes(include='number').columns.tolist()   # Get list of numeric columns (for y-axis)
        all_cols = data.columns.tolist()      # Get list of all columns (for x-axis)

        x_axis = st.selectbox("Select X-axis column (e.g., Date/Product)", all_cols)  # Dropdown to select x-axis column (can be date, product, category etc.)
        y_axis = st.selectbox("Select Y-axis column (e.g., Sales/Revenue)", numeric_cols)  # Dropdown to select y-axis column (e.g., sales, revenue - must be numeric)

        if x_axis and y_axis:    # If both x-axis and y-axis are selected
            st.subheader("📊 Basic Visualization")
            grouped_data = data.groupby(x_axis)[y_axis].sum().sort_values(ascending=False)  # Group data by x-axis and sum the y-axis values, sort descending

            st.bar_chart(grouped_data)  # Display bar chart of the grouped data

            # Show top 5
            st.write(f"Top 5 `{x_axis}` by `{y_axis}`")    # Show top 5 records from the grouped data
            st.dataframe(grouped_data.head())

    except Exception as e:
        st.error(f"⚠️ Error reading the file: {e}")   # Show error message if reading file fails
else:
    st.info("Please upload a CSV file to start the analysis.")   # Message to prompt file upload
