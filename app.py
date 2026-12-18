import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.title("HR Analytics Dashboard")

st.write("Explore and visualize employee data.")

# Upload CSV file
uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

# Load data
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv(Path(__file__).parent / "hr_data.csv")

# Display dataset
st.subheader("Dataset Preview")

st.dataframe(df)

st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Rows", df.shape[0])
col2.metric("Total Columns", df.shape[1])
col3.metric("Missing Values", df.isnull().sum().sum())

st.subheader("Bar Chart")

column = st.selectbox("Select a variable", df.columns)

fig = px.bar(
    df[column].value_counts().reset_index(),
    x=column,
    y="count",
    title=f"Distribution of {column}"
)

st.plotly_chart(fig)

st.subheader("Histogram")

numeric_columns = df.select_dtypes(
    include="number"
).columns

if len(numeric_columns) > 0:

    hist_column = st.selectbox(
        "Select a numerical variable",
        numeric_columns
    )

    bins = st.slider("Number of bins", 5, 50, 15)

    fig = px.histogram(
        df,
        x=hist_column,
        nbins=bins,
        title=f"Distribution of {hist_column}"
    )

    st.plotly_chart(fig)

else:
    st.warning("No numerical variables available.")

    st.subheader("Scatter Plot")

if len(numeric_columns) >= 2:

    x_axis = st.selectbox(
        "Select X-axis",
        numeric_columns
    )

    y_axis = st.selectbox(
        "Select Y-axis",
        numeric_columns,
        index=1
    )

    fig = px.scatter(
        df,
        x=x_axis,
        y=y_axis,
        title=f"Relationship between {x_axis} and {y_axis}"
    )

    st.plotly_chart(fig)

else:
    st.warning("At least two numerical variables are required.")

    st.subheader("Correlation Heatmap")

if len(numeric_columns) >= 2:

    selected_columns = st.multiselect(
        "Select variables for correlation analysis",
        numeric_columns,
        default=list(numeric_columns[:5])
    )

    if len(selected_columns) >= 2:

        correlation = df[selected_columns].corr()

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Correlation Matrix"
        )

        st.plotly_chart(fig)

    else:
        st.warning("Select at least two variables.")

else:
    st.warning("Not enough numerical variables.")

    st.subheader("Descriptive Statistics")

st.dataframe(df.describe(include="all").T)