# Name: Jayakumar M
# Roll Number: IITP_AIMLTN_2602471
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Write your code here
max_temp=max(temperatures)
min_temp=min(temperatures)
print(f"Highest Temperature:{max_temp}°C")
print(f"Lowest Temperature:{min_temp}°C")


print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Write your code here
count=0
for temp in temperatures:
    if temp<=30:
        continue
    else:
        count+=1
print(f"Hot Days (>30°C): {count}")


print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
# Write your code here
alert = 0
for day in range(len(temperatures)):
    temp = temperatures[day]
    if temp >= 40:
        print("Hot Days before alert:", alert)
        print("Alert! Extreme temperature", temp, "°C detected on Day", day + 1)
        break
    if temp > 30:
        alert += 1
