# Reduction - combine values from simulated processes using addition
# Run directly: python reduction.py

number_of_processes = 4
values = []

for process_id in range(number_of_processes):
    value = process_id + 1
    values.append(value)
    print(f"Process {process_id} value: {value}")

total = sum(values)
print("Sum of process values:", total)
