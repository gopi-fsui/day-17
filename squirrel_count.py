
import pandas
squirrel_data = pandas.read_csv("./2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")



Color = ["Gray","Cinnamon","Black"]
squirrel_count:dict[str,list[int]] = {"Fur Color":["Gray", "Red", "Black"], "Count":[]}

for color in Color:
    squirrel_count["Count"].append(len(squirrel_data[squirrel_data["Primary Fur Color"] == color]))

pandas.DataFrame(squirrel_count).to_csv("squirrel_count")
