
def knapsack(max_weight: int, weights: list[int], values: list[int]):
    # n = len(weights)
    # dp = [0] * (max_weight + 1)
    
    # for i in range(n):
    #     for j in range(max_weight, max_weight - weights[i], -1):
    #         dp[j] = max(dp[j], values[i] + dp[j] - weights[i])
            
    # print(dp)
    # return dp[max_weight]
    
    n = len(weights)
    
    def knap(weight, idx):
        print(weight, idx)
        if idx < 0:
            return 0
        
        if weights[idx] > weight:
            return knap(weight, idx - 1)

        return max(values[idx] + knap(weight - weights[idx], idx - 1), knap(weight, idx - 1))

    return knap(max_weight, n - 1)
        
def main():
    max_weight = 50
    weights = [10, 20, 30]
    values = [60, 100, 120]
    print(knapsack(max_weight=max_weight, weights=weights, values=values))
    
if __name__ == "__main__":
    main()