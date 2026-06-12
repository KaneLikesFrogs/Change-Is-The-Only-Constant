# Solution

Initially I attempted to simply sort the coins from highest to lowest and solve and add based of that after some testing and checking I found that this did **not** work as it was too limited in its view of the numbers

~~~python

def solve_min_coins(denoms,counts,target):
    available = []
    for x in range(len(denoms)):
        item = {
            "value" : denoms[x],
            "available" : counts[x]
        }
        available.append(item)
    valueDesc = sorted(available,key=lambda d: d['value'],reverse=True) # sorts by value (desc)
    req = []
    total = 0
    for x in valueDesc:
        for y in range(x['available']):
            total += x['value']
            x['available'] -= 1
            req.append(x['value'])
            if total > target:
                total -= x['value']
                del req[-1]
                break
            if total == target:
                return req,len(req)
                # return len(req)

    return -1

~~~

The reason this did not work is it meant (by starting with the highest) that simpler solutions might get missed. For example an input of `[[1, 3, 4], [5, 5, 1], 6]` with the above solution would return (4+1+1) but in reality a simpler solution is simply 3+3. This solution can also return something as unsolvable by starting at the highest denomination (as any additions could cause it to exceed its limit).

After taking a step back reading around a little more I found that this is a variation of the [knapsack problem](https://en.wikipedia.org/wiki/Knapsack_problem). The wikipedia page does provide some insight and pseudocode solutions that I could fall back on as a reference but I tried to avoid relying upon these to create my own solution (as that felt more in the spirit of the challenge)

<br>
The tricky thing I found with this challenge was that, although easy to manually solve, it was harder to do progmatically. Eventually I came to an understanding that I not only needed a shifting window but needed to keep going even *after* finding a solution as the different denominations could lead to the creation of a shorter solution. This last bit was a critical part that I was missing for a little while but I eventually came to the solution below:

~~~python

def solve_min_coins(denoms,counts,target):
    allCoins = list()
    for index in range(len(denoms)):
        allCoins = allCoins + ([denoms[index]]*counts[index])
    solutions = []
    # loop below essentially creates a shifting window to look at permutations
    for index in range(len(allCoins)):
        coin = allCoins[index]
        reorder = list(allCoins)
        reorder = reorder[index:] + reorder[:index] 
        reorder.remove(coin)
        runningTotal = coin
        coinsUsed = [coin]
        if coin == target:
            solutions.append(coinsUsed)
        for otherCoin in reorder:
            runningTotal += otherCoin
            coinsUsed.append(otherCoin)
            if runningTotal > target:
                # while loop shifts the "window" along 
                while runningTotal > target:
                    try:
                        coinsUsed.remove(min(coinsUsed))
                        runningTotal = sum(coinsUsed)
                    except:
                        break
            if runningTotal == target:
                solutions.append(list(coinsUsed))

    shortest = len(allCoins)
    sortedSols = set()

    if len(solutions) == 0:
        print(f"No solutions for {denoms,counts,target}")
        return -1    
    else:
        print(f"Shortest solution(s) for {denoms,counts,target}:")
    for x in solutions:
        xsort = sorted(x,reverse=True)
        if len(xsort) < shortest:
            shortest = len(xsort)
        sortedSols.add(tuple(xsort))

    for x in sortedSols:
        if len(x) == shortest:
            print(f'\t{x}')
    print( f'\t({len(x)} coins used)')    
    return shortest

path = "C:/.../ChangeIsTheOnlyConstant/Challenge16.txt"

input = [
    ...
]

output = []
for x in input:
    output.append(solve_min_coins(*x))
print(output)


~~~

(have removed paths and inputs to keep output clearer)

The solution to this problem is therefore :

~~~

[73, -1, 6, -1, 4, 2, -1, 5, 2, -1, 5, 2, 3, -1, 2, 4, 4, 2, 2, 2, 4, 4, 3, 2, 3, 2, 4, 3, 3, 4, 3, 3, 3, 3, 3, 5, 4, 2, 3, 2, 2, 2, 4, 3, 2, -1, 4, 4, 5, 4, 4, 3, 3, 9, 2, 3, 4, 3, 4, 3, 4, 4, 6, 3, 4, 3, 4, 3, 2, 3, 3, 2, 4, 2, 3, 3, 3, 2, 3, 2, 4, 5, 3, 2, 3, 3, 3, 5, 2, 2, 4, 3, 2, 3, 3, 3, 4, 3, 3, 3]

~~~

<details>
<summary>But for the more verbose output</summary>

~~~

Shortest solution(s) for ([1], [100], 73):
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
        (73 coins used)
No solutions for ([1, 5], [3, 2], 14)
Shortest solution(s) for ([1, 5, 10], [10, 2, 1], 23):
        (10, 5, 5, 1, 1, 1)
        (6 coins used)
No solutions for ([2, 4], [10, 10], 7)
Shortest solution(s) for ([3, 7], [10, 10], 24):
        (7, 7, 7, 3)
        (8 coins used)
Shortest solution(s) for ([1, 3, 4], [5, 5, 1], 6):
        (3, 3)
        (4 coins used)
No solutions for ([1, 5, 10], [2, 1, 1], 18)
Shortest solution(s) for ([1, 7, 10], [10, 1, 1], 14):
        (10, 1, 1, 1, 1)
        (8 coins used)
Shortest solution(s) for ([4, 5, 9], [5, 5, 5], 18):
        (9, 9)
        (2 coins used)
No solutions for ([6, 9, 20], [5, 5, 5], 43)
Shortest solution(s) for ([5, 10], [0, 10], 50):
        (10, 10, 10, 10, 10)
        (5 coins used)
Shortest solution(s) for ([1, 2, 5], [0, 0, 10], 10):
        (5, 5)
        (2 coins used)
Shortest solution(s) for ([7], [3], 21):
        (7, 7, 7)
        (3 coins used)
No solutions for ([7], [2], 21)
Shortest solution(s) for ([1, 3, 5], [1, 1, 1], 8):
        (5, 3)
        (2 coins used)
Shortest solution(s) for ([1, 2, 5, 10], [1, 1, 1, 1], 18):
        (10, 5, 2, 1)
        (4 coins used)
Shortest solution(s) for ([2, 3, 7], [10, 10, 1], 14):
        (7, 3, 2, 2)
        (7 coins used)
Shortest solution(s) for ([1, 4, 6, 9], [2, 2, 2, 2], 18):
        (9, 9)
        (2 coins used)
Shortest solution(s) for ([5, 11, 17], [10, 10, 10], 34):
        (17, 17)
        (2 coins used)
Shortest solution(s) for ([1, 8, 15], [100, 1, 1], 23):
        (15, 8)
        (9 coins used)
Shortest solution(s) for ([1, 2], [10, 5], 7):
        (2, 2, 2, 1)
        (6 coins used)
Shortest solution(s) for ([1, 3], [5, 2], 8):
        (3, 3, 1, 1)
        (4 coins used)
Shortest solution(s) for ([2, 5], [5, 2], 12):
        (5, 5, 2)
        (3 coins used)
Shortest solution(s) for ([1, 4, 6], [5, 1, 1], 10):
        (6, 4)
        (2 coins used)
Shortest solution(s) for ([1, 3, 9], [3, 1, 1], 13):
        (9, 3, 1)
        (3 coins used)
Shortest solution(s) for ([2, 7, 10], [5, 1, 1], 17):
        (10, 7)
        (2 coins used)
Shortest solution(s) for ([1, 2, 5, 10], [3, 2, 1, 1], 18):
        (10, 5, 2, 1)
        (4 coins used)
Shortest solution(s) for ([1, 3, 5], [2, 2, 1], 11):
        (5, 3, 3)
        (3 coins used)
Shortest solution(s) for ([1, 2, 5], [10, 1, 1], 8):
        (5, 2, 1)
        (7 coins used)
Shortest solution(s) for ([1, 2, 5, 10], [10, 2, 1, 1], 19):
        (10, 5, 2, 2)
        (13 coins used)
Shortest solution(s) for ([3, 4, 7], [5, 2, 1], 15):
        (7, 4, 4)
        (3 coins used)
Shortest solution(s) for ([2, 5, 10], [3, 2, 1], 20):
        (10, 5, 5)
        (3 coins used)
Shortest solution(s) for ([1, 2, 3], [5, 5, 5], 9):
        (3, 3, 3)
        (6 coins used)
Shortest solution(s) for ([1, 3, 4, 5], [2, 2, 1, 1], 12):
        (5, 4, 3)
        (5 coins used)
Shortest solution(s) for ([2, 3, 5, 8], [3, 2, 2, 1], 18):
        (8, 5, 5)
        (3 coins used)
Shortest solution(s) for ([1, 5, 6], [5, 2, 1], 14):
        (6, 5, 1, 1, 1)
        (5 coins used)
Shortest solution(s) for ([1, 2, 4], [3, 3, 1], 9):
        (4, 2, 2, 1)
        (6 coins used)
Shortest solution(s) for ([1, 3, 7], [2, 2, 1], 10):
        (7, 3)
        (2 coins used)
Shortest solution(s) for ([2, 4, 6], [2, 2, 1], 12):
        (6, 4, 2)
        (3 coins used)
Shortest solution(s) for ([1, 2, 5], [1, 1, 1], 7):
        (5, 2)
        (2 coins used)
Shortest solution(s) for ([3, 5, 8], [2, 1, 1], 13):
        (8, 5)
        (2 coins used)
Shortest solution(s) for ([1, 2, 6], [3, 1, 1], 8):
        (6, 2)
        (3 coins used)
Shortest solution(s) for ([2, 3, 5], [5, 2, 2], 14):
        (5, 5, 2, 2)
        (6 coins used)
Shortest solution(s) for ([1, 4, 7], [3, 1, 1], 12):
        (7, 4, 1)
        (3 coins used)
Shortest solution(s) for ([1, 3, 6, 9], [2, 2, 1, 1], 15):
        (9, 6)
        (2 coins used)
No solutions for ([2, 5, 7], [1, 1, 1], 10)
Shortest solution(s) for ([1, 2, 5, 10], [2, 2, 1, 1], 19):
        (10, 5, 2, 2)
        (5 coins used)
Shortest solution(s) for ([1, 3, 5, 8], [3, 2, 2, 1], 17):
        (8, 5, 3, 1)
        (5 coins used)
Shortest solution(s) for ([2, 4, 6, 9], [2, 2, 1, 1], 18):
        (6, 4, 4, 2, 2)
        (5 coins used)
Shortest solution(s) for ([1, 2, 3, 7], [3, 2, 1, 1], 13):
        (7, 3, 2, 1)
        (5 coins used)
Shortest solution(s) for ([1, 3, 5], [5, 3, 2], 16):
        (5, 5, 3, 3)
        (4 coins used)
Shortest solution(s) for ([2, 5, 10], [2, 1, 1], 17):
        (10, 5, 2)
        (3 coins used)
Shortest solution(s) for ([1, 4, 6], [3, 1, 1], 11):
        (6, 4, 1)
        (3 coins used)
Shortest solution(s) for ([1, 2, 5], [10, 1, 1], 14):
        (5, 2, 1, 1, 1, 1, 1, 1, 1)
        (10 coins used)
Shortest solution(s) for ([3, 7, 11], [2, 1, 1], 18):
        (11, 7)
        (2 coins used)
Shortest solution(s) for ([1, 2, 3, 4], [2, 2, 2, 1], 9):
        (4, 3, 2)
        (4 coins used)
Shortest solution(s) for ([1, 5, 10, 20], [5, 2, 1, 1], 23):
        (20, 1, 1, 1)
        (4 coins used)
Shortest solution(s) for ([2, 3, 5, 7], [2, 2, 1, 1], 15):
        (7, 5, 3)
        (5 coins used)
Shortest solution(s) for ([1, 4, 5, 6], [3, 1, 1, 1], 13):
        (6, 5, 1, 1)
        (5 coins used)
Shortest solution(s) for ([1, 2, 3, 6], [2, 2, 1, 1], 10):
        (6, 2, 2)
        (6, 3, 1)
        (4 coins used)
Shortest solution(s) for ([1, 3, 5, 9], [3, 2, 1, 1], 16):
        (9, 3, 3, 1)
        (9, 5, 1, 1)
        (4 coins used)
Shortest solution(s) for ([2, 4, 7, 10], [2, 1, 1, 1], 18):
        (10, 4, 2, 2)
        (4 coins used)
Shortest solution(s) for ([1, 2, 5, 8], [5, 2, 1, 1], 19):
        (8, 5, 2, 2, 1, 1)
        (7 coins used)
Shortest solution(s) for ([1, 3, 6, 7], [2, 2, 1, 1], 14):
        (7, 6, 1)
        (4 coins used)
Shortest solution(s) for ([1, 2, 4, 5], [3, 2, 1, 1], 12):
        (5, 4, 2, 1)
        (4 coins used)
Shortest solution(s) for ([3, 5, 7, 9], [2, 1, 1, 1], 15):
        (7, 5, 3)
        (9, 3, 3)
        (3 coins used)
Shortest solution(s) for ([1, 2, 3, 5], [4, 2, 1, 1], 11):
        (5, 3, 2, 1)
        (5 coins used)
Shortest solution(s) for ([1, 4, 6, 8], [2, 2, 1, 1], 16):
        (8, 4, 4)
        (4 coins used)
Shortest solution(s) for ([2, 3, 5, 9], [3, 2, 1, 1], 14):
        (9, 5)
        (2 coins used)
Shortest solution(s) for ([1, 2, 5, 6], [3, 2, 1, 1], 13):
        (6, 5, 2)
        (4 coins used)
Shortest solution(s) for ([1, 3, 4, 7], [2, 2, 1, 1], 12):
        (7, 4, 1)
        (5 coins used)
Shortest solution(s) for ([2, 4, 6, 8], [2, 2, 1, 1], 14):
        (8, 6)
        (2 coins used)
Shortest solution(s) for ([1, 2, 3, 7], [3, 2, 1, 1], 13):
        (7, 3, 2, 1)
        (5 coins used)
Shortest solution(s) for ([1, 3, 5, 7], [2, 2, 1, 1], 12):
        (7, 5)
        (4 coins used)
Shortest solution(s) for ([2, 4, 5, 9], [3, 2, 1, 1], 15):
        (9, 4, 2)
        (4 coins used)
Shortest solution(s) for ([1, 2, 4, 6], [2, 2, 1, 1], 11):
        (6, 4, 1)
        (3 coins used)
Shortest solution(s) for ([1, 3, 5, 8], [3, 2, 1, 1], 14):
        (8, 3, 3)
        (8, 5, 1)
        (3 coins used)
Shortest solution(s) for ([2, 3, 6, 7], [2, 2, 1, 1], 13):
        (7, 6)
        (2 coins used)
Shortest solution(s) for ([1, 2, 5, 10], [4, 2, 1, 1], 17):
        (10, 5, 2)
        (4 coins used)
Shortest solution(s) for ([1, 3, 6, 9], [3, 2, 1, 1], 15):
        (9, 6)
        (5 coins used)
Shortest solution(s) for ([2, 5, 7, 10], [2, 1, 1, 1], 16):
        (7, 5, 2, 2)
        (4 coins used)
Shortest solution(s) for ([1, 2, 3, 4], [5, 2, 1, 1], 12):
        (4, 3, 2, 2, 1)
        (5 coins used)
Shortest solution(s) for ([1, 3, 5, 6], [3, 2, 1, 1], 14):
        (6, 5, 3)
        (5 coins used)
Shortest solution(s) for ([2, 4, 6, 9], [2, 2, 1, 1], 15):
        (9, 6)
        (3 coins used)
Shortest solution(s) for ([1, 2, 3, 7], [3, 2, 1, 1], 12):
        (7, 3, 2)
        (5 coins used)
Shortest solution(s) for ([1, 4, 5, 8], [2, 2, 1, 1], 14):
        (8, 5, 1)
        (3 coins used)
Shortest solution(s) for ([2, 3, 5, 7], [2, 2, 1, 1], 13):
        (7, 3, 3)
        (4 coins used)
Shortest solution(s) for ([1, 2, 4, 6], [3, 2, 1, 1], 15):
        (6, 4, 2, 2, 1)
        (5 coins used)
Shortest solution(s) for ([1, 3, 5, 9], [2, 2, 1, 1], 14):
        (9, 5)
        (4 coins used)
Shortest solution(s) for ([2, 5, 7, 10], [2, 1, 1, 1], 17):
        (10, 7)
        (2 coins used)
Shortest solution(s) for ([1, 2, 3, 6], [3, 2, 1, 1], 13):
        (6, 3, 2, 2)
        (5 coins used)
Shortest solution(s) for ([1, 3, 4, 7], [2, 2, 1, 1], 12):
        (7, 4, 1)
        (5 coins used)
Shortest solution(s) for ([2, 4, 6, 8], [2, 2, 1, 1], 14):
        (8, 6)
        (2 coins used)
Shortest solution(s) for ([1, 2, 5, 8], [3, 2, 1, 1], 15):
        (8, 5, 2)
        (4 coins used)
Shortest solution(s) for ([1, 3, 6, 9], [3, 2, 1, 1], 16):
        (9, 6, 1)
        (4 coins used)
Shortest solution(s) for ([2, 3, 5, 9], [2, 2, 1, 1], 15):
        (9, 3, 3)
        (5 coins used)
Shortest solution(s) for ([1, 2, 3, 4], [4, 2, 1, 1], 11):
        (4, 3, 2, 2)
        (5 coins used)
Shortest solution(s) for ([1, 3, 5, 7], [2, 2, 1, 1], 13):
        (7, 3, 3)
        (7, 5, 1)
        (5 coins used)
Shortest solution(s) for ([2, 4, 6, 9], [2, 2, 1, 1], 14):
        (6, 4, 4)
        (3 coins used)
Shortest solution(s) for ([1, 2, 5, 6], [3, 2, 1, 1], 12):
        (6, 5, 1)
        (3 coins used)

~~~


</details>


Timing this process with pythons time module reports 0.21s taken. Some of this overhead is from printing out the verbose solution so by removing these unnecesseary prints it can be cut down to about half of the above time (~0.11s).

## Further Optimisation and Extreme Testing

The issues with my solution aren't highlighted super well with the challenge input but another commenter provided an [extreme test case](https://stackoverflow.com/beta/challenges/79888254/challenge-16-change-is-the-only-constant/79889149) that looks like this:

~~~

extremeTest = [
  [832,1682,1859,2591,2818,3054,3599,3754,3945,4415,4974,5558,5979,6048,6724,6876,6925,7358,8022,9626],
  [105,128,173,204,240,284,325,345,405,454,537,560,655,679,778,833,862,874,911,967],
  2000000
]

~~~

The expected output of this would be:

~~~

2*832 + 7358 + 8022 + 206*9626 = 2 000 000 (total of 210 "coins") (though I suppose they're not really coins at this point)

~~~

This test took an extreme 290 seconds to complete (almost 5 minutes!) and instead of the 210 expected it returned 212 `{9626: 192, 8022: 7, 7358: 13}` which is only *almost* right (not really good enough).

Before this I did not filter values going into allCoins but could easily add this by simply checking against the target (which'd help bring the times down). 

In the extreme example there is 967 elements with a value of 9626 however if ALL of these were to be used it'd far exceed the target of 2million so could dial back what is actually included to just 207 elements (2 million/9626)

This only reduced the final output by 11 coin values but is nevertheless still worth doing as a starting point for optimisation. (Elements effected were `4415,4974,5558,5979,6048,6724,6876,6925,7358,8022,9626`)

This siginifcantly reduced the time down to 120s (which had already been bloated a little by reintroducing some of the prints). 

From here I got somewhat sidetracked trying to resolve why my solution was wrong before doing any further optimisation. I quickly found that when there was 206 items with value 9626 I would get 210, otherwise (if there were more) I'd end up with 212. 