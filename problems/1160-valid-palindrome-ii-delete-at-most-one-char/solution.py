def valid_palindrome(s):
    # s: a string of lowercase letters
    # return True or False
    
    s_reversed = s[::-1]
    
    if s == s_reversed:
        return True
    
    for i in range(len(s)):
        copy = s
        copy = copy.replace(s[i], "", 1)
        
        copy_reversed = copy[::-1]
        
        #print(f"Reversed: {copy_reversed}")
        #print(f"Copy: {copy}")
                
        if copy == copy_reversed:
            return True
    
    return False
