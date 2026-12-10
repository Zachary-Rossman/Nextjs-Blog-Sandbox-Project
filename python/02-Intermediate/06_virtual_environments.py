import sys

def is_virtual_environment():
    return sys.prefix != sys.base_prefix

if __name__ == "__main__":
        # Display application Heading
        print("=== Python Environment Inspector ===")
        print()

        # Capture returned Boolean
        virtual_environment = is_virtual_environment()

        # Output
        print(f"Python Version: {sys.version}")
        print(f"Executable: {sys.executable}")
        print(f"Current Environment: {sys.prefix}")
        print(f"Base Environment: {sys.base_prefix}")
        print()

        print(f"Virtual Environment Active: {virtual_environment}")