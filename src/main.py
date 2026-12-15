
import strength_checker
import password_modifier
import password_recommendations
import password_generator


def main():
    choice = "0"

    while True:
        if choice == "0" or choice is None:
            print("\n" + "=" * 40)
            print("              C.H.I.P.E.R.A")
            print("=" * 40)

            print("1. Password Strength Checker")
            print("2. Password Input Modifier")
            print("3. Password Recommendations")
            print("4. Secure Password Generator")
            print("0. Exit")

            choice = input("\nSelect Menu: ")

            if choice == "0":
                print("Thank you for using C.H.I.P.E.R.A!")
                break

        if choice == "1":
            choice = strength_checker.main()

        elif choice == "2":
            choice = password_modifier.main()

        elif choice == "3":
            choice = password_recommendations.main()

        elif choice == "4":
            choice = password_generator.main()

        else:
            print("[ERROR] Invalid menu selection.")
            choice = "0"


if __name__ == "__main__":
    main()
