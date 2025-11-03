from operator import truediv

days = 0
newRain = 0
newWind = 0
sentinelValue = True
while sentinelValue:
    myInput = input()
    if myInput == '-1.0':
        sentinelValue = False
    else:
        myList = myInput.split()
        rain = float(myList[0])
        wind = float(myList[1])
        print("The rain is", rain)
        print("The wind is", wind)
        newRain += rain
        newWind += wind
        days += 1
averageRain = newRain / 3
averageWind = newWind / 3
weatherSeverity = (averageRain * 10) + averageWind
print("The average rain is", round(averageRain,2))
print("The average wind is", round(averageWind,2))
print("The weather severity for these", days, "readings is", round(weatherSeverity,2))