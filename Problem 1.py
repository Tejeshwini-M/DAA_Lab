def dfa_simulation():
    states = input("Enter states (space separated): ").split()
    alphabet = input("Enter alphabet (space separated): ").split()
    
    transition = {}
    print("Enter transition table:")
    for state in states:
        transition[state] = {}
        for symbol in alphabet:
            transition[state][symbol] = input(f"δ({state},{symbol}) = ")

    start = input("Enter start state: ")
    final_states = input("Enter final states: ").split()
    string = input("Enter input string: ")

    current = start
    for ch in string:
        current = transition[current][ch]

    if current in final_states:
        print("Accepted")
    else:
        print("Rejected")

dfa_simulation()