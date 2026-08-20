# Electronic Voting Machine
# Basic Python Project

candidate1 = 0
candidate2 = 0
candidate3 = 0
candidate4 = 0

while True:

    print("\n==============================")
    print("   ELECTRONIC VOTING MACHINE")
    print("==============================")
    print("1. Candidate 1")
    print("2. Candidate 2")
    print("3. Candidate 3")
    print("4. Candidate 4")
    print("5. Show Results")
    print("6. Exit")
    print("==============================")

    choice = input("Enter your choice: ")

    if choice == "1":
        candidate1 = candidate1 + 1
        print("Vote recorded for Candidate 1")

    elif choice == "2":
        candidate2 = candidate2 + 1
        print("Vote recorded for Candidate 2")

    elif choice == "3":
        candidate3 = candidate3 + 1
        print("Vote recorded for Candidate 3")

    elif choice == "4":
        candidate4 = candidate4 + 1
        print("Vote recorded for Candidate 4")

    elif choice == "5":

        print("\n==============================")
        print("         ELECTION RESULTS")
        print("==============================")

        print("Candidate 1:", candidate1, "votes")
        print("Candidate 2:", candidate2, "votes")
        print("Candidate 3:", candidate3, "votes")
        print("Candidate 4:", candidate4, "votes")

        print("==============================")

        if candidate1 > candidate2 and candidate1 > candidate3 and candidate1 > candidate4:
            print("Winner: Candidate 1")

        elif candidate2 > candidate1 and candidate2 > candidate3 and candidate2 > candidate4:
            print("Winner: Candidate 2")

        elif candidate3 > candidate1 and candidate3 > candidate2 and candidate3 > candidate4:
            print("Winner: Candidate 3")

        elif candidate4 > candidate1 and candidate4 > candidate2 and candidate4 > candidate3:
            print("Winner: Candidate 4")

        else:
            print("Result: Tie")

    elif choice == "6":
        print("Thank you for using the Electronic Voting Machine.")
        break

    else:
        print("Invalid choice. Please try again.")