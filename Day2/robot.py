from Helpers import apicalls, timer

checkpoints = "roygbv"
data = apicalls.getData("https://adventofcode.com/2026/day/2/input").strip()

@timer.timer_ms
def getDistance(data):
    distance = 0
    position = "r"

    for goal in data:
        while (True):
            distance += 1
            position = checkpoints[distance % 6]
            if (position == goal):
                break
    return distance

def furthestPoint(position, dataList):
    if position in dataList:
        return position
    point = checkpoints.find(position)
    if point < 0:
        return KeyError
    while (True):
        point += (len(checkpoints) - 1)
        goal = checkpoints[point % 6]
        if goal in dataList:
            return goal


@timer.timer_ms
def getLongestDistance(data):
    distance = 0
    position = "r"
    dataList = []
    for point in data:
        dataList.append(point)
    dataList.sort()

    while (dataList != []):
        goal = furthestPoint(position, dataList)
        while (True):
            distance += 1
            position = checkpoints[distance % 6]
            if (position == goal):
                dataList.remove(goal)
                break
    return distance


print(getLongestDistance(data))
