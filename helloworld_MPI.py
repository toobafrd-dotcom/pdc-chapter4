# Hello World - simulated processes using normal Python
# Run directly: python helloworld_MPI.py

number_of_processes = 4

for process_id in range(number_of_processes):
    print(f"Hello from process {process_id} of {number_of_processes}")
