# Basic Testbench for Electronic Voting Machine

candidate1 = 0
candidate2 = 0
candidate3 = 0
candidate4 = 0

print("================================")
print(" EVM TESTBENCH")
print("================================")

# Test 1: Candidate 1
candidate1 = candidate1 + 1

if candidate1 == 1:
    print("Test 1: Candidate 1 vote - PASS")
else:
    print("Test 1: Candidate 1 vote - FAIL")


# Test 2: Candidate 2
candidate2 = candidate2 + 1
candidate2 = candidate2 + 1

if candidate2 == 2:
    print("Test 2: Candidate 2 votes - PASS")
else:
    print("Test 2: Candidate 2 votes - FAIL")


# Test 3: Candidate 3
candidate3 = candidate3 + 1

if candidate3 == 1:
    print("Test 3: Candidate 3 vote - PASS")
else:
    print("Test 3: Candidate 3 vote - FAIL")


# Test 4: Candidate 4
candidate4 = candidate4 + 1
candidate4 = candidate4 + 1
candidate4 = candidate4 + 1

if candidate4 == 3:
    print("Test 4: Candidate 4 votes - PASS")
else:
    print("Test 4: Candidate 4 votes - FAIL")


# Display final test values

print("\n================================")
print("TEST RESULTS")
print("================================")

print("Candidate 1:", candidate1)
print("Candidate 2:", candidate2)
print("Candidate 3:", candidate3)
print("Candidate 4:", candidate4)

print("================================")
print("All basic tests completed.")
