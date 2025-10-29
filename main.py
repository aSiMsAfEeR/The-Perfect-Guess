import random
n = random.randint(1, 200)
a = -1
guessess = 1
while (a != n):
    a = int(input("Guess the number: "))
    if(a > n) :
        print("Lower Number please")
        guessess += 1
    elif(a < n) :
        print("Higher Number please")
        guessess += 1

print(f"Congratulations! You have guessed the number {n} correctly in {guessess} attempt.")
