import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("OmicsInsight: Biomarker Discovery Dashboard")
st.info("Upload transcriptomic gene expression CSV data for differential biomarker candidate discovery.")

uploaded_file = st.sidebar.file_uploader("Upload Gene Expression CSV File")

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    group1 = df[df["Response"] == 1]
    group0 = df[df["Response"] == 0]

    gene_columns = df.columns[1:-1]

    mean_group1 = group1[gene_columns].mean()
    mean_group0 = group0[gene_columns].mean()

    difference = mean_group1 - mean_group0

    top_upregulated = difference.sort_values(ascending=False).head(10)
    top_downregulated = difference.sort_values().head(10)

    up_df = pd.DataFrame({
        "Gene": top_upregulated.index,
        "Expression Difference": top_upregulated.values
    })

    down_df = pd.DataFrame({
        "Gene": top_downregulated.index,
        "Expression Difference": top_downregulated.values
    })

    st.success("Transcriptomic dataset uploaded successfully.")

    st.subheader("Dataset Overview")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Samples", df.shape[0])
    col2.metric("Total Genes", len(gene_columns))
    col3.metric("Response Classes", "2")

    st.subheader("Top 10 Upregulated Biomarker Genes")
    st.dataframe(up_df)

    fig, ax = plt.subplots()
    ax.bar(up_df["Gene"], up_df["Expression Difference"])
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig)

    st.subheader("Top 10 Downregulated Biomarker Genes")
    st.dataframe(down_df)

    fig2, ax2 = plt.subplots()
    ax2.bar(down_df["Gene"], down_df["Expression Difference"])
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig2)

    st.subheader("Top Biomarker Heatmap")

    top20genes = list(top_upregulated.index) + list(top_downregulated.index)
    heatmap_data = df[top20genes]

    fig3, ax3 = plt.subplots(figsize=(12,6))
    sns.heatmap(heatmap_data.corr(), ax=ax3)
    st.pyplot(fig3)

    st.subheader("Clinical Interpretation")
    st.write("Genes showing the highest positive and negative transcriptomic shifts between response groups are potential biomarker candidates. These genes may contribute to disease progression, treatment response variability, or subtype-specific molecular signatures.")

    report = f"""
OMICS BIOMARKER DISCOVERY REPORT

Total Samples: {df.shape[0]}
Total Genes: {len(gene_columns)}

Top Upregulated Biomarkers:
{top_upregulated}

Top Downregulated Biomarkers:
{top_downregulated}
"""

    st.download_button("Download Biomarker Report", report, file_name="biomarker_report.txt")