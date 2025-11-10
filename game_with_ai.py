import random
import math

ai_choice = random.randint(1, 10)
g_count = 0


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def is_square(n):
    return n > 0 and n == int(math.sqrt(n)) ** 2


while True:
    human_guess = input('Choice your Number or Hint (!1,!2,...): ')
    if human_guess.startswith('!'):
        if human_guess == '!1':
            print("AI think a prime Number?:", is_prime(ai_choice))

        if human_guess == "!2":
            print("AI think a square Number?:", is_square(ai_choice))

        continue

    if ai_choice != int(human_guess):
        g_count += 1
        print(f'You tried {g_count} times')
    else:
        print('You correct!')
        break
