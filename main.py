import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("energy_efficiency.csv")

# Your code starts here
#df.plot(x='X1', y='Y1', kind ='scatter')
#plt.show()

print({
    "X1 (relative_compactness)": df["X1"].tolist(),
    "Y1 (heating_load)": df["Y1"].tolist()
})

plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x="X1", y="Y1", color='darkblue', s=50, alpha=1)
plt.title('Heating Load vs Relative Compactness')
plt.xlabel('Relative Compactness (X1)')
plt.ylabel('Heating Load (Y1)')
plt.grid(True)
plt.show()

orientation_effect = df.groupby('X6')['Y1'].mean().reset_index()
print("Average heating load by orientation (X6):")
print(orientation_effect)

best_orientataion = orientation_effect.loc[orientation_means["Y1"].idxmin()]
#lowest_mean = orientation_effect.min()
print(f"\nOrientation with lowest average heating load: {int(best_orientataion['X6'])}")
print(f"\nLowest average heating load: {best_orientataion['Y1']:.2f}")

sns.barplot(data=orientation_effect, x='X6', y='Y1', palette='viridis')
plt.title("Average Heating Load by Orientation")
plt.xlabel('Orientation (X6)')
plt.ylabel('Average Heating Load (Y1')
plt.show()

glazing_effect = df.groupby('X7')['Y2'].mean().reset_index()
print(glazing_effect)

sns.barplot(data=glazing_effect, x='X7', y='Y2', palette='coolwarm')
plt.title("Mean Cooling Load by Glazing Area")
plt.xlabel('Glazing Area (X7)')
plt.ylabel('Cooling Load (Y2)')
plt.show()

subset = df[df['X5'].isin([3.5,7.0])]
#.groupby('X5')['Y1, Y2'].reset_index()
#print(subset)
means_by_height = subset.groupby('X5')[['Y1','Y2']].mean().reset_index()
print(means_by_height)

print({
    "X5 (height)": means_by_height["X5"].tolist(),
    "Mean Y1 (heating load)": means_by_height["Y1"].tolist(),
    "Mean Y2 (cooling load)": means_by_height["Y2"].tolist()
})

plt.figure(figsize=(8, 5))
means_melted = means_by_height.melt(id_vars="X5", value_vars=["Y1", "Y2"],
                                     var_name="Load Type", value_name="Mean Load")
print(means_melted)
sns.barplot(data=means_melted, x="X5", y="Mean Load", hue="Load Type", palette="Set2")
plt.title('Mean Heating and Cooling Loads by Building Height')
plt.xlabel('Overall Height (X5)')
plt.ylabel('Mean Load')
plt.legend(title="")
plt.show()

corr_matrix = df.loc[:,"X1":"Y2"].corr()
print(corr_matrix)

corr_y1 = corr_matrix["Y1"]["X1":"X8"].abs().sort_values(ascending=False)
corr_y2 = corr_matrix["Y2"]["X1":"X8"].abs().sort_values(ascending=False)

top3_y1 = corr_y1.head(3)
top3_y2 = corr_y2.head(3)

print(f"Top 3 features for Y1 : {top3_y1}.to_dict()")
print(f"Top 3 features for Y2 : {top3_y2}.to_dict()")

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
sns.barplot(x=top3_Y1.index, y=top3_Y1.values, palette="Blues_d")
plt.title("Top 3 Features Correlated with Y1")
plt.ylabel("Absolute Correlation")

plt.subplot(1, 2, 2)
sns.barplot(x=top3_Y2.index, y=top3_Y2.values, palette="Reds_d")
plt.title("Top 3 Features Correlated with Y2")
plt.ylabel("Absolute Correlation")

plt.tight_layout()
plt.show()

                                                         
