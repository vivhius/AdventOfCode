from Helpers import apicalls


def readInput(file):
    IDset = {}
    for id in file.splitlines():
        id = int(id)
        if id in IDset:
            temp = IDset[id] + 1
            IDset[id] = temp
        else:
            IDset[id] = 1
    return IDset

def topThreeIDs(IDset):
    first = second = third = None
    for id, count in IDset.items():
        if first is None or count > IDset[first]:
            third = second
            second = first
            first = id
        elif second is None or count > IDset[second]:
            third = second
            second = id
        elif third is None or count > IDset[third]:
            third = id

    return first, second, third

def leastCommonIDs(IDset):
    first = second = third = None
    for id, count in IDset.items():
        if first is None or count < IDset[first]:
            third = second
            second = first
            first = id
        elif second is None or count < IDset[second]:
            third = second
            second = id
        elif third is None or count < IDset[third]:
            third = id

    return first, second, third


def multiply(data):
    return data[0] * data[1] * data[2]


print(multiply(topThreeIDs(readInput(apicalls.getData("https://adventofcode.com/2026/day/1/input")))))

print(multiply(leastCommonIDs(readInput(apicalls.getData("https://adventofcode.com/2026/day/1/input")))))
