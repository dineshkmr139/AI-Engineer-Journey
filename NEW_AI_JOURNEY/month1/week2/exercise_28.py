
numbers = [1, 2, 3, 4]

output_in_list = [
    num * 2 
    for num in numbers
]
print(output_in_list)

output_in_dict = {
    num * 3 : num
    for num in numbers
}
print(output_in_dict)

for num in numbers:
    print(num)