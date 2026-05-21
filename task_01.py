import timeit

def find_coins_greedy(amount):
    """
    Жадібний алгоритм для видачі решти.
    Вибирає найбільші доступні номінали монет.
    """
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount %= coin
    return result

def find_min_coins(amount):
    """
    Алгоритм динамічного програмування для видачі решти.
    Знаходить мінімальну кількість монет для заданої суми.
    """
    coins = [50, 25, 10, 5, 2, 1]
    # dp[i] зберігатиме мінімальну кількість монет для суми i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    # coin_used[i] зберігатиме останню монету, додану для отримання суми i
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    # Якщо суму неможливо зібрати (хоча з монетою "1" це завжди можливо)
    if dp[amount] == float('inf'):
        return {}

    # Відновлення результату зі збережених даних
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return result

if __name__ == "__main__":
    test_amount = 113
    print("Сума:", test_amount)
    print("Жадібний алгоритм:", find_coins_greedy(test_amount))
    print("Динамічне програмування:", find_min_coins(test_amount))
    
    # Порівняння часу виконання
    greedy_time = timeit.timeit("find_coins_greedy(10000)", globals=globals(), number=100)
    dp_time = timeit.timeit("find_min_coins(10000)", globals=globals(), number=100)
    
    print(f"\nЧас виконання жадібного алгоритму (сума 10000): {greedy_time:.5f} секунд")
    print(f"Час виконання динамічного програмування (сума 10000): {dp_time:.5f} секунд")