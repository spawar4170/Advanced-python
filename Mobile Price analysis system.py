import numpy as np
import pandas as pd

# Course names and fees
courses = ['Python', 'Java', 'Data Science',
           'AI', 'Web Development']

fees = np.array([15000, 20000, 35000, 45000, 22000])

# Calculations
print("Average Fee:", np.mean(fees))
print("Maximum Fee:", np.max(fees))
print("Minimum Fee:", np.min(fees))

# Create DataFrame
df = pd.DataFrame({
    'Course': courses,
    'Fee': fees
})

print("\nCourse Details:")
print(df)

# Display courses above 25000
print("\nCourses having fees more than 25000:")
print(df[df['Fee'] > 25000])
