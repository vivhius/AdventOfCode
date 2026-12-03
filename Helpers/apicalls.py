import requests

def getData(url):
    return requests.get(url=url, cookies={"session":"53616c7465645f5f3b54d95cff2dc3bb98400f65ef136f7e84a81466fcaf5f98564535cbc8bf362e2d91f9b053003768ab0a15001c887bc3482f903b35a73448"}).text
