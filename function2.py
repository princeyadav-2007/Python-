def my_function(*numbers):
  if len(numbers) == 0:
    return None
  max_num = numbers[0]
  for num in numbers:
    if num > max_num:
      max_num = num
  return max_num

print(my_function(3, 7, 2, 9, 1))
print(my_function(10, 20, 5, 40))
print(my_function(200, 50, 100, 25))
print(my_function(8, 3, 6))
print(my_function())
def smallest(*numbers):
    if len(numbers) == 0:
        return None
    min_num = numbers[0]
    for num in numbers:
        if num < min_num:
            min_num = num
    return min_num
print(smallest(10,24,4,23,545,335,7645,1))
print(smallest(6,45,76,4,54,32,))
