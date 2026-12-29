"""Digits as spoken words, so a heard "51" equals a written "fifty-one".  spoken("51. 52.") -> "fifty one. fifty two." """
import re
A = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); T = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def say(n):
    if n < 20: return A[n]
    if n < 100: return T[n // 10] + (" " + A[n % 10] if n % 10 else "")
    if n < 1000: return A[n // 100] + " hundred" + (" " + say(n % 100) if n % 100 else "")
    return say(n // 1000) + " thousand" + (" " + say(n % 1000) if n % 1000 else "")
def spoken(s): return re.sub(r"\d+", lambda m: f" {say(int(m[0]))} " if len(m[0]) < 7 else m[0], re.sub(r"(?<=\d),(?=\d{3})", "", s))
