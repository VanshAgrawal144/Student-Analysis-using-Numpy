import numpy as np

# 1. GENERATE STUDENT DATA
marks = np.random.randint(0, 101, size=(50, 5))

print("========== STUDENT PERFORMANCE ANALYZER ==========")

print("\nStudent Marks:\n")
print(marks)

# Dataset information
print("\n========== DATASET INFORMATION ==========")

print("Shape:", marks.shape)
print("Number of Students:", marks.shape[0])
print("Number of Subjects:", marks.shape[1])
print("Data Type:", marks.dtype)

# 2. CALCULATE TOTAL AND PERCENTAGE
# Total marks of each student
total = np.sum(marks, axis=1)

# Average percentage of each student
percent = np.mean(marks, axis=1)

print("\n========== STUDENT RESULTS ==========")

print("\nTotal Marks:\n", total)

print("\nPercentage of Each Student:\n", percent)
# 3. CLASS STATISTICS

# Average marks in each subject
subject_avg = np.mean(marks, axis=0)

# Highest and lowest marks in each subject
subject_highest = np.max(marks, axis=0)
subject_lowest = np.min(marks, axis=0)

# Overall class average
class_avg = np.mean(marks)

# Standard deviation of marks
std = np.std(marks)

print("\n========== CLASS STATISTICS ==========")

print("\nSubject-wise Average:", subject_avg)
print("\nSubject-wise Highest:", subject_highest)
print("\nSubject-wise Lowest:", subject_lowest)

print("\nOverall Class Average:", class_avg)
print("\nStandard Deviation:", std)

# 4. IDENTIFY TOPPERS AND WEAK STUDENT

# Highest percentage
topper = np.max(percent)

# Index of topper
topper_index = np.argmax(percent)

print("\n========== TOPPER DETAILS ==========")

print("Topper: Student", topper_index + 1)
print("Percentage:", topper)

# Students scoring below class average
weak_students = np.where(percent < class_avg)[0]

print("\n========== BELOW AVERAGE STUDENTS ==========")

print("Student Numbers:", weak_students + 1)

# 5. RANK STUDENT

# Sort students according to percentage
ranking = np.argsort(percent)[::-1]

print("\n========== STUDENT RANKING ==========")

for i, student in enumerate(ranking):
    print(f"Rank {i+1}: Student {student+1} | Percentage: {percent[student]:.2f}%")

# 6. ADDITIONAL ANALYSIS


# Students scoring above 90%
excellent = np.where(percent >= 90)[0]

# Students scoring below 40%
failed = np.where(percent < 40)[0]

print("\n========== ADDITIONAL ANALYSIS ==========")

print("Students scoring above 90%:", len(excellent))
print("Students scoring below 40%:", len(failed))

print("\n========== ANALYSIS COMPLETED ==========")
