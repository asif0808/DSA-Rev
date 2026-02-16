def AreAnagrams(s1,s2):
    if len(s1)!=len(s2):
        return False
    freq={}
    for ch in s1:
        if ch not in freq:
            freq[ch]=1
        else:
            freq[ch]+=1
    # print(freq)
    for ch in s2:
        if ch not in freq:
            return False
        freq[ch]-=1
        if freq[ch]<0:
            return False
    return True
print(AreAnagrams("hello","loleh"))