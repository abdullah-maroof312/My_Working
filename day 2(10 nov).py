#DAILY PYTHON PRACTICE

#DAY 2 
#Ex 1
#PROGRAM 1
for num in range(11):
    print(num)
print("\n-------------------")

#program 2
for num in range(0,21,2):
    print(num)
print("\n-------------------")

for num in range(21):
    if num % 2 == 0:
        print(num)
print("\n-------------------")

#program 3
num = 5
while num <= 15:
    print(num)
    num += 1
print("\n-------------------")

#program 4
name = "Abdullah Maroof"
for character in name:
    print(character)
print("\n-------------------")

#program 5
for num in range(11):
    if num == 5:
        continue
    if num == 8:
        break
    print(num)
print("\n-------------------\n\n")

#ex 2
#program 1
movies = ['Maze Runner','RA ONE','GOLMAL','AVENGERS','SUPERMAN']
for movie_name in movies:
    print(movie_name)
print("\n-------------------")

#program 2
movies = ['Maze Runner','RA ONE','GOLMAL','AVENGERS','SUPERMAN']
movies.pop(0)
movies.append('Need for Speed')
print(movies)
print("\n-------------------")

#program 3
number_list = [3,6,7,2,5,6,7,4]
print('Sum of List Number: ', sum(number_list))
print('Maximum Number from Number list: ', max(number_list))
print('Minimum Number from Number list: ', min(number_list))
print("\n-------------------")

#program 4
words = ['hen','man','vs code','coursera','english','car']
words.insert(2,'python')
print(words)
print("\n-------------------")

#program 5
words = ['hen','man','vs code','coursera','english','car']
words.sort(reverse=False)
print(words)
print("\n-------------------\n\n")

#ex 3
#program 1


