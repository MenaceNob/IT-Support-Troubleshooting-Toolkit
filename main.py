
import platform
import shutil
import urllib.request


def system_information():
    print("\n--- SYSTEM INFORMATION ---")
    print("Operating System:", platform.system())
    print("Computer Name:", platform.node())
    print("Operating System Version:", platform.version())
    print("Python Version:", platform.python_version())


def disk_space():
    print("\n--- DISK SPACE ---")

    total, used, free = shutil.disk_usage("/")

    print("Total Space:", round(total / (1024 ** 3), 2), "GB")
    print("Used Space:", round(used / (1024 ** 3), 2), "GB")
    print("Free Space:", round(free / (1024 ** 3), 2), "GB")


def internet_check():
    print("\n--- INTERNET CONNECTION ---")

    try:
        urllib.request.urlopen(
            "https://example.com", timeout=5
        )
        print("Internet connection: Available")

    except Exception:
        print("Internet connection: Could not be verified")


def main():
    while True:
        print("\n==============================")
        print(" IT SUPPORT TROUBLESHOOTING")
        print("==============================")
        print("1. System Information")
        print("2. Check Disk Space")
        print("3. Check Internet Connection")
        print("4. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            system_information()

        elif choice == "2":
            disk_space()

        elif choice == "3":
            internet_check()

        elif choice == "4":
            print("Thank you for using the toolkit!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
