import numpy as np
import pandas as pd
from scipy.stats import skewnorm

# Reproducibility: A seed of 42 is used to seed the Random Number Generator
np.random.seed(42)

# Dataset parameters based on Stroke1
n_subjects = 24
weeks = range(1, 9)

# Assign groups (8 subjects per group)
groups = ["A"] * 8 + ["B"] * 8 + ["C"] * 8

#Initializing Indexing variables
x=0
y=0
z=0

#Initializing List for recording weekly observations
records = []

#Initializing Baseline variable
baseline=0

#Setting randomized baseline value for each group based off of calculated values
baseline_array_a = skewnorm.rvs(a=0.737054, loc=52.95977, scale=9.643638, size=10)

baseline_array_b = skewnorm.rvs(a=-0.759561, loc=47.00838, scale=9.734303, size=10)

baseline_array_c = skewnorm.rvs(a=1.42129, loc=40.21142, scale=9.16761, size=10)


#Recovery rate per week for each group based off calculated weekly average change in Barthel Index Score of Template Data
recovery_rate_array_a= [0,2.142857,5,7.142857,8.571429,5.714286,8.571429,8.571429]
recovery_rate_array_b= [0,3.125,6.25,5,5.625,5,1.875,0.625]
recovery_rate_array_c= [0,8.125,2.5,4.375,3.125,2.5,4.375,1.875]


#start of loop for each subject
for subject in range(1, n_subjects + 1):

    #Group Assignment for each subject
    group = groups[subject - 1]

    #Initializing indexing variables
    x = 0
    y = 0
    z = 0



# Baseline Barthel Index score assigned based off of group
    if group == "A":

        baseline = baseline_array_a[x]
        baseline= abs(baseline)
        baseline = max(0, min(100, baseline))
        baseline = round(baseline, 0)


    elif group == "B":
        baseline = baseline_array_b[y]
        baseline = abs(baseline)
        baseline = max(0, min(100, baseline))
        baseline = round(baseline, 0)


    elif group == "C":
        baseline = baseline_array_c[z]
        baseline = abs(baseline)
        baseline = max(0, min(100, baseline))
        baseline = round(baseline, 0)



    #Setting first score value to the baseline variable
    score=baseline


    #Initialization of variables related to recording an event
    n = 0
    int(n)
    status = 0
    # Initialization of score array with values that will not trigger a false positive event
    score_array = [1000, 32, 890, 2333, 1242, 34213, 23232323, 4343434, 12121212, 23231453344]
    #Initialization of recovery rate variable
    recovery_rate=0


    # start of loop for each subject's weekly analysis
    for week in weeks:

        # Initializing check values
        score_n_minus_one=0
        score_n_minus_2=1000

        # Setting each Recovery Rate Value based off group and week
        if group == "A":

            recovery_rate = recovery_rate_array_a[x]
            recovery_rate = abs(recovery_rate)
            x = x + 1

        elif group == "B":

            recovery_rate = recovery_rate_array_b[y]
            recovery_rate = abs(recovery_rate)
            y = y + 1

        elif group == 'C':

            recovery_rate = recovery_rate_array_c[z]
            recovery_rate = abs(recovery_rate)
            z = z + 1



        # Barthel Index Score Calculation based off of group
        if(week==1):
            score= baseline
        elif((week !=1) & (group =='A')):
            score = (score + recovery_rate * np.random.normal(1.25, 1) )
        elif ((week != 1) & (group == 'B') ):
            score = (score + recovery_rate * np.random.normal(.4, 1)+np.random.normal(1, 3))
        elif ((week != 1) & (group == 'C')):
            score = (score + recovery_rate * np.random.normal(.65, 1)+np.random.normal(1, 2))



        # Check to keep Barthel Index in valid range
        if score >= 100:
            score = 100

        score_array[n]=round(max(0, min(100, score/5)), 0)*5


        #Keep scores within valid Barthel Index range
        score = round(max(0, min(100, score/5)), 0)*5


        #Checking if event has occurred
        if ((score_array[n] == score_array[n - 1] == score_array[n - 2]) or (
                score_array[n - 1] == score_array[n - 2] and score_array[n] < score_array[n - 1]) or
              (score_array[n - 2] >= score_array[n - 1] >= score_array[n])):
            status = 1
        elif score <= 60 and week == 8:
            status = 1
        elif score == 100:
            status = 0

        if score == 100:
            status = 0

        if week == 1:
            status =0
        elif week == 2:
            status =0


        #Recording information into list as a dictionary
        records.append({
        "Subject": subject,
        "Group": group,
        "Week": week,
        "y": score,
        "Status": status
             })
        n += 1

        #Break for data formatting
        if status == 1:
            print("Break")
            break

# Create DataFrame
stroke1_synthetic = pd.DataFrame(records)

# Save to CSV
stroke1_synthetic.to_csv("stroke1_synthetic.csv", index=False)

print(stroke1_synthetic)
print(f"\nRows: {len(stroke1_synthetic)}")
print("File saved as: stroke1_synthetic.csv")