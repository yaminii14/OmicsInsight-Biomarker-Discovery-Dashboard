import pandas as pd

df = pd.read_csv(r"Breast Cancer\processed\cleaned_expression.csv")

group1 = df[df["Response"] == 1]
group0 = df[df["Response"] == 0]

gene_columns = df.columns[1:-1]

mean_group1 = group1[gene_columns].mean()
mean_group0 = group0[gene_columns].mean()

difference = mean_group1 - mean_group0

top_upregulated = difference.sort_values(ascending=False).head(10)
top_downregulated = difference.sort_values().head(10)

print("Top Upregulated Biomarker Genes:")
print(top_upregulated)

print("\nTop Downregulated Biomarker Genes:")
print(top_downregulated)