
def heading(title):
    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50 + "\n")

def instruction(message):
    print("\n" + "-" * 50)
    print(message)
    print("-" * 50)

def warn(message):
    print("\n" + "*" * 50)
    print(message.center(50))
    print("*" * 50 + "\n")
