'''
Q4. Expense Settlement
Difficulty: Medium
Concepts: Dictionaries, nested data structures, arithmetic, sorting, greedy algorithms
'''
def calculate_balances(expenses):
    total =0
    balances = []
    paid = {}
    if not expenses:
        return []
    for person, amount in expenses:
        total += amount 
        paid[person] = paid.get(person, 0) + amount
    owed = total / len(paid)
    for person, amount in paid.items():
        balances.append((person, amount-owed))
    return sorted(balances, key = lambda x: (-x[1], x[0]))
        

assert calculate_balances([
    ("Maya", 3000),
    ("Leo", 1000),
    ("Sam", 2000),
    ("Maya", 3000)
]) == [
    ("Maya", 3000),
    ("Sam", -1000),
    ("Leo", -2000)
]

assert calculate_balances([
    ("Leo", 1000),
    ("Anna", 1000)
]) == [("Anna", 0), ("Leo", 0)]

assert calculate_balances([]) == []
assert calculate_balances([]) == []

#bonus: Return a list of transfers in the format (sender, recipient, amount) that settles everyone's balance.
def settle_expenses(expenses):
    cur = calculate_balances(expenses)
    receivers = []
    senders = []
    settle = []
    for person, amount in cur:
        if amount < 0:
            senders.append((person, -amount))
        elif amount > 0:
            receivers.append((person, amount))

    # part i struggled on
    while senders and receivers:
        sender, send = senders[-1]
        receiver, receive = receivers[-1]

        possible_payment = min(send, receive)
        send -= possible_payment
        receive -= possible_payment
        settle.append((sender, receiver, possible_payment))

        if send == 0:
            senders.pop()
            receivers[-1] = (receiver, receive)
        elif receive == 0:
            receivers.pop()
            senders[-1] = (sender, send)
    print(settle)

expenses = ([
    ("Maya", 3000),
    ("Leo", 1000),
    ("Sam", 2000),
    ("Maya", 3000)
])

settle_expenses(expenses)