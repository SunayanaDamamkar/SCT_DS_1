import matplotlib.pyplot as plt

# Example 1: Marks distribution histogram
marks = [72, 85, 90, 65, 78, 82, 94, 58, 73, 88, 91, 67, 79, 84, 96, 70, 60, 77, 81, 89]

plt.figure(figsize=(8, 5))
plt.hist(marks, bins=6, edgecolor='black', color='#4C72B0')
plt.title('Student Marks Distribution')
plt.xlabel('Marks')
plt.ylabel('Number of Students')
plt.grid(axis='y', alpha=0.75)
plt.tight_layout()
plt.savefig('marks_distribution_histogram.png')
plt.show()

# Example 2: Favorite programming language bar chart
languages = ['Python', 'JavaScript', 'Java', 'C++', 'R', 'Ruby']
votes = [45, 30, 20, 15, 10, 5]

plt.figure(figsize=(8, 5))
plt.bar(languages, votes, color='#55A868', edgecolor='black')
plt.title('Favorite Programming Language Distribution')
plt.xlabel('Programming Language')
plt.ylabel('Number of Students')
plt.tight_layout()
plt.savefig('language_distribution_bar_chart.png')
plt.show()

print('Saved marks_distribution_histogram.png and language_distribution_bar_chart.png')
