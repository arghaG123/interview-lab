import copy

original = [[1,2],[3,4]]

shallow = copy.copy(original)
shallow[0][0] = 99
print("Original after shallow copy edit:" , original)

original = [[1,2],[3,4]]
deepcopy= copy.deepcopy(original)
deepcopy[0][0] = 99
print("Original after deepcopy :" , original)

