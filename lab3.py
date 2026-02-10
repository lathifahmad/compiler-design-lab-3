from collections import defaultdict, deque

# NFA structure
class NFA:
    def __init__(self):
        self.transitions = defaultdict(lambda: defaultdict(set))
        self.start_state = None
        self.final_states = set()
        self.states = set()
        self.alphabet = set()

    def add_transition(self, src, symbol, dest):
        self.transitions[src][symbol].add(dest)
        self.states.update([src, dest])
        if symbol != 'ε':
            self.alphabet.add(symbol)


# Compute ε-closure
def epsilon_closure(nfa, states):
    stack = list(states)
    closure = set(states)

    while stack:
        state = stack.pop()
        for next_state in nfa.transitions[state].get('ε', []):
            if next_state not in closure:
                closure.add(next_state)
                stack.append(next_state)
    return closure


# Move function
def move(nfa, states, symbol):
    result = set()
    for state in states:
        result.update(nfa.transitions[state].get(symbol, []))
    return result


# Subset construction algorithm
def nfa_to_dfa(nfa):
    dfa_states = []
    dfa_transitions = {}
    dfa_final_states = set()

    start = frozenset(epsilon_closure(nfa, {nfa.start_state}))
    queue = deque([start])
    dfa_states.append(start)

    while queue:
        current = queue.popleft()
        dfa_transitions[current] = {}

        for symbol in nfa.alphabet:
            next_states = epsilon_closure(nfa, move(nfa, current, symbol))
            next_frozen = frozenset(next_states)

            if next_frozen:
                dfa_transitions[current][symbol] = next_frozen

                if next_frozen not in dfa_states:
                    dfa_states.append(next_frozen)
                    queue.append(next_frozen)

    for state in dfa_states:
        if state & nfa.final_states:
            dfa_final_states.add(state)

    return dfa_states, dfa_transitions, dfa_final_states


# Example NFA
nfa = NFA()
nfa.start_state = 0
nfa.final_states = {2}

nfa.add_transition(0, 'ε', 1)
nfa.add_transition(1, 'a', 1)
nfa.add_transition(1, 'b', 2)

# Convert to DFA
dfa_states, dfa_transitions, dfa_final_states = nfa_to_dfa(nfa)

# Print DFA
print("DFA States:")
for s in dfa_states:
    print(set(s))

print("\nDFA Transitions:")
for state, trans in dfa_transitions.items():
    for symbol, dest in trans.items():
        print(f"{set(state)} --{symbol}--> {set(dest)}")

print("\nDFA Final States:")
for s in dfa_final_states:
    print(set(s))
