secret_number=7
while True:
    guess=int(input('Guess a number'))

    if guess==secret_number:
        print('Correct')
        break
    else:
        print("Wrong!\nTry again")
