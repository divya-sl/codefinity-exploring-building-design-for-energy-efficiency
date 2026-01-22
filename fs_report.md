This file is a merged representation of the entire codebase, combined into a single document

## Purpose
This file contains a packed representation of the entire repository's contents.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block or first three lines for files with .csv extensions

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- This file includes only .ipynb and .csv file contents in full or partial form
- All other file types are represented only through the directory structure
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files

# Directory Structure

````
./
energy_efficiency.csv
fs_report.md
main.py
````

# Files

## File: energy_efficiency.csv
````
,X1,X2,X3,X4,X5,X6,X7,X8,Y1,Y2
0,0.98,514.5,294.0,110.25,7.0,2.0,0.0,0.0,15.55,21.33
1,0.98,514.5,294.0,110.25,7.0,3.0,0.0,0.0,15.55,21.33
````

## File: main.py
````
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

````
