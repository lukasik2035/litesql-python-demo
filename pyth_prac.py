

TEST_TEXT = "Ja cie krece, uga, buga Ja wale, elo menelo, wielkie elo"

def test_function(value: str) -> str:
    return print(value[::-1])

test_function("elo")

def remove_duplicates(nums: list[int]) -> list[int]:
    return print(set(nums))


remove_duplicates([1,2,3,3])

def word_count(text: str) -> dict:
    words = text.split()
    counted_words = {}
    lower_words = [word.lower() for word in words]
    for word in lower_words:
        if word in counted_words:
            counted_words[word] += 1
        else:
            counted_words.update({f"{word}": 1})
    return print(counted_words)


word_count(TEST_TEXT)

def first_unique_char(text: str) -> str | None:
    counted_words = {}
    for word in text.lower().split():
        if word in counted_words:
            counted_words[word] += 1
        else:
            counted_words[word] = 1
    for key, value in counted_words.items():
        if value == 1:
            return key

print(first_unique_char(TEST_TEXT))


numbers = [1, 2, 3, 4, 5]

square_nums = [num**2 for num in numbers]

print(square_nums)


def find_max(nums: list[int]) -> int:
    maximum = nums[0]

    for num in nums:
        if num > maximum:
            maximum = num
    return maximum

print(find_max(numbers))

def count_vowels(text: str) -> int:
    vowels = ["a", "e", "i", "o", "u"]
    counter = 0

    for letter in text:
        if letter in vowels:
            counter += 1
    return counter


print(count_vowels("eloo, menelo raz dwa trzy"))


def missing_number(nums: list[int]) -> int:
    count = 0
    for num in nums:
        count+=1
        if num != count:
            return count


print(missing_number([1, 2, 3, 5, 6]))

def longest_word(words: list[str]) -> str:
    longest = words[0]

    for word in words:
        if len(longest) < len(word):
            longest = word
    return longest

print(longest_word(["python", "sql", "docker", "javascript"]))


def flatten_list(nested_list: list[list]) -> list:
    flat_list = []
    [flat_list.extend(l) for l in nested_list]
    return flat_list

    
print(flatten_list([[1, 2], [3, 4], [5]]))


def longest_word(text: str) -> str:
    list_of_words = text.split()
    longest = list_of_words[0]
    for word in list_of_words:
        if len(longest) < len(word):
            longest = word

    return longest

print(longest_word("python interviews are sometimes tricky"))


def sum_of_two(nums: list, target: int):
    for i in nums:
        for e in nums:
            if i == target - e:
                return (e, i)
            else:
                continue

print(sum_of_two([1, 2, 8, 9, 5], 6))

def reverse_string(text):
    return text[::-1]

print(reverse_string("elooo"))

def palidrome_check(word):
    if word == word[::-1]:
        print(f"Word {word} is palidrome")
    else:
        print(f"Word {word} is not palidrome")


palidrome_check("cwel")


def first_unique_char(text):
    chars = []
    for char in text:
        if char not in chars:
            chars.append(char)
        else:
            return char
print(first_unique_char("ello, menelo yow"))


def find_max(values):
    max = values[0]
    for i in values:
        if i > max:
            max = i
    return max

print(find_max([1,11,6,9]))

def filre_by_age(dicts):
    return [p for p in dicts if p["age"] > 18]

print(filre_by_age([
    {"name": "A", "age": 17},
    {"name": "B", "age": 20},
    {"name": "C", "age": 30},
]))


def second_largest(nums):
    remove_dups = list(set(nums))
    remove_dups.sort(reverse=True)
    return remove_dups[1]
    

print(second_largest([1,2,5,8,23,44]))

def char_occurance_in_str(text: str):
    cont_dict = {}
    for char in text:
        if char in cont_dict.keys():
            cont_dict[char] += 1
        else:
            cont_dict.update({char: 1})
    return cont_dict

print(char_occurance_in_str("kurwinoooxrrr"))

def most_frequent(nums: list[int]) -> int:
    most_freq = nums[0]
    for i in nums:
        if nums.count(most_freq) < nums.count(i):
            most_freq = i
    return most_freq

print(most_frequent([1,1,2,2,3,3,3,3,4,4,4,4,4,1,1,1,1,1]))

def fizzbuzz(n: int) -> list:
    
    if n % 5 == 0 and n % 3 == 0:
        print("FizzBuzz")
    else:
        if n % 3 == 0:
            print("Fizz")
        elif n % 5 == 0:
            print("Buzz")
        else:
            print("fuckOfff")

fizzbuzz(5)
fizzbuzz(10)
fizzbuzz(15)
fizzbuzz(12)


def logging(func):
    def wrapper(*args, **kwargs):
        print("something to log")
        return func(*args, **kwargs)
    return wrapper

@logging
# @pytest.mark.parametrize("a","b","c", [(1, 2, 3), (3,5,7)])
def printing_something():
    print("elo")


printing_something()

def function_with_args(*args, **kwargs):
    print(f"{args} and {kwargs}")

function_with_args(1, 2, "d", elo="hakuna", ypol=123)