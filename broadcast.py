# Broadcast - one sender shares the same message with all receivers
# Run directly: python broadcast.py

number_of_processes = 4
root_process = 0
message = "Welcome to the program!"

for process_id in range(number_of_processes):
    print(f"Process {process_id} received: {message}")
