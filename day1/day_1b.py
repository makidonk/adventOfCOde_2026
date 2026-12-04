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

newid_array = []

for i, idObject in enumerate(id_array):
    print(idObject.objectID, idObject.objectCount)
    if idObject.objectCount >= 1:
        newid_array.append(idObject)

newid_array.sort(key = lambda x: x.objectCount, reverse = False)

result = newid_array[0].objectID * newid_array[1].objectID * newid_array[2].objectID
# print(newid_array[0].objectID, newid_array[0].objectCount, newid_array[1].objectID, newid_array[1].objectCount, newid_array[2].objectID, newid_array[2].objectCount)
print(result)
