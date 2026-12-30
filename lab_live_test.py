
def charcter_frequency_occurance(text:str) -> dict:
    frequency = {}
    for char in text:
        if char in frequency:
            frequency[char] +=1
        else:
            frequency[char] = 1

    return frequency

def remove_dulicate_order(items:list) ->list:
    seen = set()
    unique_list = []
    for item in items:
        if item not in seen:
            seen.add(item)
            unique_list.append(item)
    return unique_list

def sum_two_numbers(numbers:list , target:int) -> list:
    seen_indexes = {}
    for index,num in enumerate(numbers) :
        needed = target - num
        if needed in seen_indexes:
            return [seen_indexes[needed],index]
        seen_indexes[num] = index
    return []

def is_valid_paranthesis(s:str) -> bool:
    stack = []
    matching = {
        ")":"(",
        "}":"{",
        "]":"["
    }

    for char in s:
        if char in "({[":
            stack.append(char)
        elif char in matching:
            if len(stack) == 0 or stack[-1] != matching[char]:
                return False
            stack.pop()
    return  len(stack) == 0

if __name__ == "__main__" :
    print("Frequency of character is :", charcter_frequency_occurance("argha ghosh"))
    print("Removed duplicate item list is :", remove_dulicate_order([3,2,1,4,3,6,2,7]))
    print("Two sum :" , sum_two_numbers([2,11,7,13],9))
    print("Valid character :" , is_valid_paranthesis("({[]})"))
    print("Invalid character :" , is_valid_paranthesis("([)]"))