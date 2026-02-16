def AreAnagrams(s1,s2):
    return sorted(s1)==sorted(s2)
print(AreAnagrams("hello","helol"))