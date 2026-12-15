class Solution(object):
    def reverse(self, x):
        max_val=2**31-1
        rev=0 # create varialbe to store reverse value
        if x<0:
            sign=-1   #check if numbr is negative -1
            x=abs(x)  #use fuction abs to convert negative number to positive
        else:
            sign=1  #ager number opsitive he to +1
        while x>0:
            digit=x%10 
            if rev>max_val//10 or (rev==max_val//10 and digit>7):
                return 0
            rev=(rev*10)+digit #x%10=last digit and add with rev to store in reverse
            x=x//10         # to delete last digit
        rev=rev*sign        #give sign to the number 

        if -2**31<rev<2**31-1: # check range 
            return rev
        else:
            return 0


         
    
        """
        :type x: int
        :rtype: int
        """
        