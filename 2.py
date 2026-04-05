"""
Filtering Possible Answers 
This is where the computer eliminates impossible numbers

Steps:
1 Generate ALL possible 4-digit numbers (no repeats)
2 Make a guess (e.g. 1234)
3 Assume feedback (e.g. 1 bull, 1 cow)
4 Remove all candidates that don't match that feedback

Key idea:
Keep only numbers that would produce the SAME result

Don't forget to reuse your score() function from previous exercises

"""

from itertools import permutations # use this to generate all possible candidates


