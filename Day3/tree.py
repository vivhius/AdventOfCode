from Helpers import apicalls, timer

def importData():
    data = apicalls.getData("https://adventofcode.com/2026/day/3/input").strip().splitlines()
    forest = []
    for row in data:
        tempList = []
        for col in row:
            tempList.append(col)
        forest.append(tempList)
    return forest

@timer.timer_ms
def findSquares(forest):
    squares = 0
    for y, row in enumerate(forest):
        for x, tree in enumerate(row):
            if (tree == "#"):
                squares += checkSquares(forest, y, x)
    return squares


def checkSquares(forest, y, x):
    counter = 0
    for i in range(1, len(forest) - y):
        if y + i >= len(forest) or x + i >= len(forest[0]):
            break
        elif (forest[y][x] == "#"
            and forest[y][x+i] == "#"
            and forest[y+i][x] == "#"
            and forest[y+i][x+i] == "#"
            ):
            counter += 1
    return counter


@timer.timer_ms
def checkRotatedSquares(forest):
    trees = {
        (x,y)
        for y, row in enumerate(forest)
        for x, col in enumerate(row)
        if col == "#"
    }
    counter = 0
    for y1, x1 in trees:
        for y2, x2 in trees:
            dy = y2-y1
            dx = x2-x1
            if dy >= 0 and dx > 0:
                if (y2 + dx, x2 - dy) in trees and (y1 + dx, x1 - dy) in trees:
                    counter += 1
    return counter


forest = importData()
print(checkRotatedSquares(forest))