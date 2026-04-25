#3. Write a Python program to solve the Fake Coin Problem using a divide-and-conquer approach.

def find_fake(coins):
    if len(coins) == 1:
        return coins[0]

    mid = len(coins) // 2
    left = coins[:mid]
    right = coins[mid:]

    if sum(left) < sum(right):
        return find_fake(left)
    else:
        return find_fake(right)

coins = [10,10,10,9,10,10]  # 9 is fake (lighter)
print("Fake coin:", find_fake(coins))