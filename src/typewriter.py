import time



def slow_print(text):
    for character in text:
        print(character, end="", flush=True)
        time.sleep(0.02)
    print()

def slow_input(text):
    slow_print(text)
    return input("> ")
