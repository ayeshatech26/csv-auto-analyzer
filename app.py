import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Config
st.set_page_config(page_title="Universal CSV Explorer", layout="wide")

st.title("🔍 Universal CSV Data Explorer")
st.markdown("Upload **ANY** CSV file to instantly see rows, stats, and charts!")

# --- 1. File Upload ---
uploaded_file = st.sidebar.file_uploader("Upload your CSV file", type=['csv'])

if uploaded_file is not None:
    try:
        # Load Data
        df = pd.read_csv(uploaded_file, on_bad_lines='skip')
        df.columns = df.columns.str.strip() # Clean column names

        # --- 2. Data Overview ---
        st.subheader("📄 Raw Data Preview")
        st.dataframe(df.head(20), use_container_width=True)

        # --- 3. Quick Stats ---
        st.divider()
        st.subheader("📊 Quick Statistics")
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Rows", df.shape[0])
        col2.metric("Total Columns", df.shape[1])
        
        # Numeric columns detect karna
        num_cols = df.select_dtypes(include=['number']).columns.tolist()
        cat_cols = df.select_dtypes(include=['object']).columns.tolist()
        col3.write(f"**Numeric Columns Found:** {len(num_cols)}")

        # --- 4. Automated Visualizations ---
        st.divider()
        if len(num_cols) > 0:
            st.subheader("📈 Automated Visuals")
            
            # Sidebar controls for User
            st.sidebar.header("Chart Settings")
            x_axis = st.sidebar.selectbox("Select X-axis", options=df.columns)
            y_axis = st.sidebar.selectbox("Select Y-axis (Numeric)", options=num_cols)
            chart_type = st.sidebar.radio("Select Chart Type", ["Bar Chart", "Line Chart", "Scatter Plot"])

            fig, ax = plt.subplots(figsize=(10, 5))
            
            if chart_type == "Bar Chart":
                # Sirf top 10 values dikhana taake graph mess na ho
                top_data = df.nlargest(10, y_axis) if len(df) > 10 else df
                sns.barplot(data=top_data, x=x_axis, y=y_axis, palette='viridis', ax=ax)
            elif chart_type == "Line Chart":
                sns.lineplot(data=df.sort_values(by=x_axis), x=x_axis, y=y_axis, marker='o', ax=ax)
            else:
                sns.scatterplot(data=df, x=x_axis, y=y_axis, hue=x_axis if len(df[x_axis].unique()) < 10 else None, ax=ax)

            plt.xticks(rotation=45)
            st.pyplot(fig)
        else:
            st.warning("No numeric columns found to create charts!")

        # --- 5. Data Info (Technical) ---
        with st.expander("Show Column Types"):
            st.write(df.dtypes.astype(str))

    except Exception as e:
        st.error(f"⚠️ Error: {e}")

else:
    st.info("👈 Please upload a CSV file from the sidebar to begin.")