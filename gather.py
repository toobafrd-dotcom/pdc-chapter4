# Gather - collect one value from each simulated process
# Run directly: python gather.py

number_of_processes = 4
values = []

for process_id in range(number_of_processes):
    local_value = process_id * process_id
    print(f"Process {process_id} produced: {local_value}")
    values.append(local_value)

print("Gathered values:", values)
