# All-to-All Communication - each process sends a message to every process
# Run directly: python alltoall.py

number_of_processes = 4

for sender in range(number_of_processes):
    for receiver in range(number_of_processes):
        message = f"Message from process {sender} to process {receiver}"
        print(message)
