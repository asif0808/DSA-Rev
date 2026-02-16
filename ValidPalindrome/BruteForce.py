def IsPalindrome(s):
    new_s=""
    for i in s:
        if i.isalnum():
            new_s+=i
    return new_s.lower()==new_s[::-1].lower()
print(IsPalindrome("A man, a plan, a canal: Panama"))