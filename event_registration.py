
def register_event(name, seats):
    if seats > 0:
        return f"{name} registered successfully"
    return "No seats available"


print(register_event("Varsh", 10))
