#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'findSequences' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING numbers as parameter.
#

def findSequences(numbers):
    end = []
    num =numbers.split()
    val = [int(x) for x in num]
    while len(val) != 0:
        a,b,c = [(x) for x in val[:3]]
        if (b-a) == (c-b):
            A = (b-a)
            for i in range (len(val)):
                d = a + (i*A)
                if val[i] != d :
                    del val[:i]
                    #side note: for my proffeser so i learend while doing this project that append can not be used like end.append("A",A) cause i can only enter like 1 item but i checked how to use append and list and worked in general and this was 1 soultion and i guss i did learn something new
                    end.append(f"A{A}")
                    break 
                elif i == len(val)-1:
                    val = []
                    end.append(f"A{A}")
                    break 
                    
        elif (b/a)==(c/b):
            G = (b/a)
            d = a 
            # for my proffeser so i didn't add d = a beofre the loop and um i kind of let G-3 in test case 1 get printed twice for some reason i lucky i figured it out and i added round() i learned that myself to fix the fact that decimals or fractions might not fit
            for i in range (len(val)):
                d = a * (G ** i)
                if val[i] != round(d) :
                    if G < 1:
                        G = -1/G                   
                    del val[:i]
                    int_g = int(G)
                    end.append(f"G{int_g}")
                    break
                elif i == len(val)-1:
                    val = []
                    int_g = int(G)
                    end.append(f"G{int_g}")
                    break 
                    
        elif c == a+b:
            F = b-a 
            for i in range (len(val)):
                if i >= 2 and val[i] != val[i-2] + val[i - 1]:
                    del val[:i]
                    end.append(f"F{F}")
                    break 
                elif i == len(val)-1:
                    val = []
                    end.append(f"F{F}")
                    break 
                    
        elif(c - b) - (b-a) == 1 or (c - b) - (b-a) == -1:
            T = b - a
            e = T
            d = a
            for i in range (len(val)):
                if val[i] != d :
                    del val[:i]
                    end.append(f"T{T}")
                    break 
                elif i == len(val)-1:
                    val = []
                    end.append(f"T{T}")
                    break 
                d += e
                if T > 1:
                    e += 1
                elif T<-1:
                    e-=1
    return " ".join(end)
            
        
            
            
        
                
    

if __name__ == '__main__':

    numbers = input()

    result = findSequences(numbers)

    print (result)