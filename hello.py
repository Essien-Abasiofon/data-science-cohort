def main():
    name = input("what's your name?").strip().title()
    hello(name)
    hello()

def hello(to="world"):
    print(f"hello, {to}")

main()