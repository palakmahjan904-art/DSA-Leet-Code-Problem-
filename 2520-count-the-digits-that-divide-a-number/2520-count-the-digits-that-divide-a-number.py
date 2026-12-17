class Solution(object):
    def countDigits(self, num):
        original=num
        count=0
        while num>0:
            lastDigit=num%10
            if( lastDigit!=0 and original % lastDigit==0):
                count+=1
            num=num//10
        return count        
        """
        :type num: int
        :rtype: int
        """
        