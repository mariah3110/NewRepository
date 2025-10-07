# Einfaches Begrüßungsprogramm
def greet_user(name: str) -> str:
    """
    Generiert eine personalisierte Begrüßungsnachricht
    Args:
        name: Der Name des Benutzers
    Returns:
        Ein formatierter Begrüßungsstring
    """
    return f"Hallo, {name}! Willkommen zur modernen Softwareentwicklung."

def main():
    """Hauptfunktion zum Ausführen des Begrüßungsprogramms"""
    user_name = input("Geben Sie Ihren Namen ein: ")
    greeting = greet_user(user_name)
    print(greeting)

if __name__ == "__main__":
    main()