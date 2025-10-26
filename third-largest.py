# O(n) time complexity
# O(1) space complexity

    def thirdLargest(self,arr):
        if len(arr) < 3:
            return -1
        
        first = second = third = -1
        
        for num in arr:
            if num > first: 
                first, second, third = num, first, second
            elif num > second:
                second, third = num, second
            elif num > third:
                third = num 
                
        
        return third