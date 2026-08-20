# Electronic Voting Machine using Basic Python

## Description

The Electronic Voting Machine (EVM) is a simple Python project that simulates the basic working of a voting machine.

The system provides four candidates. A user can select a candidate and cast a vote. The program counts the votes and displays the total votes received by each candidate. It also identifies the candidate with the highest number of votes.

## Technologies Used

* Python
* Variables
* if-elif-else
* while loop
* input()
* print()
* Basic arithmetic

No external libraries or databases are used.

## Features

* Four candidates
* Vote counting
* Result display
* Winner identification
* Invalid choice handling
* Simple menu system
* Basic testbench

## Candidates

| Option | Candidate   |
| ------ | ----------- |
| 1      | Candidate 1 |
| 2      | Candidate 2 |
| 3      | Candidate 3 |
| 4      | Candidate 4 |

## Working

1. The program starts with all vote counts set to zero.
2. The user selects a candidate.
3. The selected candidate's vote count increases by one.
4. The process continues until the user selects the result option.
5. The program displays the votes received by all candidates.
6. The candidate with the highest number of votes is declared the winner.
7. The user can exit the program using the Exit option.

## Project Files

```text
Electronic-Voting-Machine/
│
├── evm.py
├── testbench.py
├── output.txt
└── README.md
```

## How to Run

Open the project folder in a terminal.

Run the main program:

```text
python evm.py
```

To run the testbench:

```text
python testbench.py
```

## Sample Result

```text
Candidate 1: 1 votes
Candidate 2: 2 votes
Candidate 3: 0 votes
Candidate 4: 1 votes

Winner: Candidate 2
```

## Advantages

* Very simple implementation
* Easy for beginners to understand
* No external libraries
* No database required
* Easy to modify
* Suitable for a basic BTech mini project
* Can be uploaded to GitHub easily

## Future Scope

The project can later be improved by adding voter ID verification, password protection, a graphical user interface, database storage, candidate information, and result visualization.

## Conclusion

The Electronic Voting Machine project demonstrates the basic concept of electronic voting using simple Python programming. It uses variables, conditions, loops, and input/output statements to count votes and determine the winner.
