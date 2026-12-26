# Virtual Topology - arrange simulated processes in a ring
# Run directly: python virtualTopology.py

number_of_processes = 4

for process_id in range(number_of_processes):
    left_neighbor = (process_id - 1) % number_of_processes
    right_neighbor = (process_id + 1) % number_of_processes

    print(
        f"Process {process_id}: "
        f"left neighbour = {left_neighbor}, "
        f"right neighbour = {right_neighbor}"
    )
