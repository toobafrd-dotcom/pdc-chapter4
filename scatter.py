# Scatter - distribute one item to each simulated process
# Run directly: python scatter.py

data = [10, 20, 30, 40]

for process_id, item in enumerate(data):
    print(f"Process {process_id} received: {item}")
