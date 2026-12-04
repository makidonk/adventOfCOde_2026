class id_object:
   def __init__(self, objectID, objectCount):
        self.objectID = objectID
        self.objectCount = objectCount

id_array = []

for i in range(1000):
    id_array.append(id_object(i, 0))

with open("day_1-input.txt", "r", encoding="utf-8") as file: 
    for line in file:
        currentId = int(line.strip())
        id_array[currentId].objectCount += 1

id_array.sort(key = lambda x: x.objectCount, reverse = True)

result = id_array[0].objectID * id_array[1].objectID * id_array[2].objectID
print(result)
