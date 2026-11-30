class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:



        cache = {}

        

        def sum_money(current_sum, index):
            if current_sum > amount or index >= len(coins):
                return float('inf')
            if current_sum == amount:
                return 0
            if (index, current_sum) not in cache:
                cache[(index, current_sum)] = min( 1 + sum_money(current_sum + coins[index], index), sum_money(current_sum, index + 1))
            return cache[(index, current_sum)]
           
        

        return sum_money(0,0) if sum_money(0,0) != float('inf') else -1
        

        
            
            

        