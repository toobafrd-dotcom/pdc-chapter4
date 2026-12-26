# Deadlock Problem - simple demonstration using normal Python
# Run directly: python deadLockProblems.py

print("Process 0 is waiting for a message from Process 1.")
print("Process 1 is waiting for a message from Process 0.")
print("\nIf both processes wait without sending or receiving correctly,")
print("neither can continue. This situation is called deadlock.")

print("\nSafe approach:")
print("Make sure one process can send while the other receives,")
print("or use a coordinated message-exchange approach.")
