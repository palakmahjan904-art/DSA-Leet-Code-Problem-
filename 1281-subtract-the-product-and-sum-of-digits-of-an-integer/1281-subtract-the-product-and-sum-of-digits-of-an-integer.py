class Solution(object):
    def subtractProductAndSum(self, n):
        original=n
        product=1
        digitSum=0
        while n>0:
            lastDigit=n%10
            
            product=product*lastDigit
            digitSum=digitSum+lastDigit
            n=n//10
        subtract=product-digitSum
        return subtract   
          
        """
        :type n: int
        :rtype: int
        """
        