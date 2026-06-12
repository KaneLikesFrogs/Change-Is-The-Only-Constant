import time
import math
def num_frequency(numList : list) -> dict:
    numFreq = dict()
    for num in numList:
        try:
            numFreq.update({num:numFreq[num]+1})
        except:
            numFreq[num] = 1
    return(numFreq)

def solve_min_coins(denoms,counts,target):
    allCoins = list()
    for index in range(len(denoms)):
        if denoms[index] * counts[index] > target:
            print(f"reducing {denoms[index]} count from {counts[index]} to {math.floor(target/denoms[index])}")
            allCoins = allCoins + ([denoms[index]] * math.floor(target/denoms[index]))
        else:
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
        pass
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

path = "C:/Data/Design/StackOverflowChallenges/ChangeIsTheOnlyConstant/Challenge16.txt"

input = [
  [[1],[100],73],
  [[1,5],[3,2],14],
  [[1,5,10],[10,2,1],23],
  [[2,4],[10,10],7],
  [[3,7],[10,10],24],
  [[1,3,4],[5,5,1],6],
  [[1,5,10],[2,1,1],18],
  [[1,7,10],[10,1,1],14],
  [[4,5,9],[5,5,5],18],
  [[6,9,20],[5,5,5],43],
  [[5,10],[0,10],50],
  [[1,2,5],[0,0,10],10],
  [[7],[3],21],
  [[7],[2],21],
  [[1,3,5],[1,1,1],8],
  [[1,2,5,10],[1,1,1,1],18],
  [[2,3,7],[10,10,1],14],
  [[1,4,6,9],[2,2,2,2],18],
  [[5,11,17],[10,10,10],34],
  [[1,8,15],[100,1,1],23],
  [[1,2],[10,5],7],
  [[1,3],[5,2],8],
  [[2,5],[5,2],12],
  [[1,4,6],[5,1,1],10],
  [[1,3,9],[3,1,1],13],
  [[2,7,10],[5,1,1],17],
  [[1,2,5,10],[3,2,1,1],18],
  [[1,3,5],[2,2,1],11],
  [[1,2,5],[10,1,1],8],
  [[1,2,5,10],[10,2,1,1],19],
  [[3,4,7],[5,2,1],15],
  [[2,5,10],[3,2,1],20],
  [[1,2,3],[5,5,5],9],
  [[1,3,4,5],[2,2,1,1],12],
  [[2,3,5,8],[3,2,2,1],18],
  [[1,5,6],[5,2,1],14],
  [[1,2,4],[3,3,1],9],
  [[1,3,7],[2,2,1],10],
  [[2,4,6],[2,2,1],12],
  [[1,2,5],[1,1,1],7],
  [[3,5,8],[2,1,1],13],
  [[1,2,6],[3,1,1],8],
  [[2,3,5],[5,2,2],14],
  [[1,4,7],[3,1,1],12],
  [[1,3,6,9],[2,2,1,1],15],
  [[2,5,7],[1,1,1],10],
  [[1,2,5,10],[2,2,1,1],19],
  [[1,3,5,8],[3,2,2,1],17],
  [[2,4,6,9],[2,2,1,1],18],
  [[1,2,3,7],[3,2,1,1],13],
  [[1,3,5],[5,3,2],16],
  [[2,5,10],[2,1,1],17],
  [[1,4,6],[3,1,1],11],
  [[1,2,5],[10,1,1],14],
  [[3,7,11],[2,1,1],18],
  [[1,2,3,4],[2,2,2,1],9],
  [[1,5,10,20],[5,2,1,1],23],
  [[2,3,5,7],[2,2,1,1],15],
  [[1,4,5,6],[3,1,1,1],13],
  [[1,2,3,6],[2,2,1,1],10],
  [[1,3,5,9],[3,2,1,1],16],
  [[2,4,7,10],[2,1,1,1],18],
  [[1,2,5,8],[5,2,1,1],19],
  [[1,3,6,7],[2,2,1,1],14],
  [[1,2,4,5],[3,2,1,1],12],
  [[3,5,7,9],[2,1,1,1],15],
  [[1,2,3,5],[4,2,1,1],11],
  [[1,4,6,8],[2,2,1,1],16],
  [[2,3,5,9],[3,2,1,1],14],
  [[1,2,5,6],[3,2,1,1],13],
  [[1,3,4,7],[2,2,1,1],12],
  [[2,4,6,8],[2,2,1,1],14],
  [[1,2,3,7],[3,2,1,1],13],
  [[1,3,5,7],[2,2,1,1],12],
  [[2,4,5,9],[3,2,1,1],15],
  [[1,2,4,6],[2,2,1,1],11],
  [[1,3,5,8],[3,2,1,1],14],
  [[2,3,6,7],[2,2,1,1],13],
  [[1,2,5,10],[4,2,1,1],17],
  [[1,3,6,9],[3,2,1,1],15],
  [[2,5,7,10],[2,1,1,1],16],
  [[1,2,3,4],[5,2,1,1],12],
  [[1,3,5,6],[3,2,1,1],14],
  [[2,4,6,9],[2,2,1,1],15],
  [[1,2,3,7],[3,2,1,1],12],
  [[1,4,5,8],[2,2,1,1],14],
  [[2,3,5,7],[2,2,1,1],13],
  [[1,2,4,6],[3,2,1,1],15],
  [[1,3,5,9],[2,2,1,1],14],
  [[2,5,7,10],[2,1,1,1],17],
  [[1,2,3,6],[3,2,1,1],13],
  [[1,3,4,7],[2,2,1,1],12],
  [[2,4,6,8],[2,2,1,1],14],
  [[1,2,5,8],[3,2,1,1],15],
  [[1,3,6,9],[3,2,1,1],16],
  [[2,3,5,9],[2,2,1,1],15],
  [[1,2,3,4],[4,2,1,1],11],
  [[1,3,5,7],[2,2,1,1],13],
  [[2,4,6,9],[2,2,1,1],14],
  [[1,2,5,6],[3,2,1,1],12]
]

output = []
start = time.time()
for x in input:
    output.append(solve_min_coins(*x))
print(output)
print(f"{time.time() - start}s taken")
 
extremeTest = [
  [832,1682,1859,2591,2818,3054,3599,3754,3945,4415,4974,5558,5979,6048,6724,6876,6925,7358,8022,9626],
  [105,128,173,204,240,284,325,345,405,454,537,560,655,679,778,833,862,874,911,967],
  2000000
]

# print(solve_min_coins(*extremeTest))