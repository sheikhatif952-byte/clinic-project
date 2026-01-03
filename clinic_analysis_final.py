# ================================
# Clinic Appointment Data Analysis (Final)
# ================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# 1. Load Dataset
# -------------------------------
data = pd.read_csv("appointments_extended.csv")

# -------------------------------
# 2. Data Cleaning
# -------------------------------
data.dropna(inplace=True)
data['Appointment Date'] = pd.to_datetime(data['Appointment Date'])

# -------------------------------
# 3. Analysis / Summary (Terminal)
# -------------------------------
status_count = data['Status'].value_counts()
doctor_count = data['Doctor Name'].value_counts()
payment_count = data['Payment'].value_counts()
avg_age = data['Age'].mean()
avg_duration = data.groupby('Doctor Name')['Duration'].mean()

most_busy_doctor = doctor_count.idxmax()
missed_percentage = (status_count.get('Missed',0)/len(data))*100

print("\n--- Clinic Appointment Summary ---")
print(f"Total Appointments: {len(data)}")
print(f"Most Busy Doctor: {most_busy_doctor}")
print(f"Missed Appointment Percentage: {missed_percentage:.2f}%")
print(f"Average Patient Age: {avg_age:.2f} years")
print(f"Average Appointment Duration per Doctor:\n{avg_duration}")
print(f"Payment Status Count:\n{payment_count}")
print(f"Appointment Status Count:\n{status_count}")

# -------------------------------
# 4. Visualization (Charts)
# -------------------------------
sns.set(style="whitegrid")

# 4.1 Appointment Status (Bar)
plt.figure(figsize=(6,4))
sns.countplot(x='Status', data=data, palette="Set2")
plt.title("Appointment Status Distribution")
plt.show()

# 4.2 Doctor-wise Appointments (Pie)
plt.figure(figsize=(6,6))
doctor_count.plot(kind='pie', autopct='%1.1f%%', startangle=140, colors=sns.color_palette("Set3"))
plt.title("Doctor-wise Appointment Distribution")
plt.ylabel("")
plt.show()

# 4.3 Patient Age Distribution (Histogram)
plt.figure(figsize=(6,4))
plt.hist(data['Age'], bins=6, color='skyblue', edgecolor='black')
plt.title("Patient Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Patients")
plt.show()

# 4.4 Gender-wise Appointments (Countplot)
plt.figure(figsize=(6,4))
sns.countplot(x='Gender', hue='Status', data=data, palette="pastel")
plt.title("Appointments by Gender and Status")
plt.show()

# 4.5 Doctor vs Payment Status (Stacked Bar)
payment_doctor = pd.crosstab(data['Doctor Name'], data['Payment'])
payment_doctor.plot(kind='bar', stacked=True, color=['lightgreen','salmon'])
plt.title("Payment Status per Doctor")
plt.xlabel("Doctor Name")
plt.ylabel("Number of Appointments")
plt.show()