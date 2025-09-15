import random

def calc_score(hand):
    total = sum(hand)
    aces = hand.count(11)
    while total > 21 and aces >= 1:
        total -= 10
        aces -= 1
    return total

def show_score(name, hand):
    print(f"{name} cards: {hand} = {calc_score(hand)}")



should_continue = True

while should_continue:
    print("LETS PLAY BJ")

    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

    player_cards = [random.choice(cards), random.choice(cards)]
    house_cards = [random.choice(cards)]

    print(f"Your cards: {player_cards} = {calc_score(player_cards)}")
    show_score("House", house_cards)



    player_standing = False

    while not player_standing and calc_score(player_cards) <= 21:
        next_card = input("Type 'y' to get another card, type 'n' to pass\n").lower()
        if next_card == "y":
            player_cards.append(random.choice(cards))
            print(f"Your cards: {player_cards}, current score {calc_score(player_cards)}")
        elif next_card == "n":
            player_standing = True



    while calc_score(house_cards) < 17:
        house_cards.append(random.choice(cards))


    if calc_score(player_cards) > 21:
        print("You busted. House wins")
    elif calc_score(house_cards) > 21:
        print(f"House cards: {house_cards} = {calc_score(house_cards)}")
        print("House busted. You win!")
    else:
        player_dif = abs(21 - calc_score(player_cards))
        house_dif = abs(21 - calc_score(house_cards))
        if player_dif < house_dif:
            print(f"House cards: {house_cards} = {calc_score(house_cards)}")
            print("YOU WON")
        elif player_dif > house_dif:
            print("House wins")
            print(f"House cards: {house_cards} = {calc_score(house_cards)}")
        elif player_dif == house_dif:
            print(f"House cards: {house_cards} = {calc_score(house_cards)}")
            print("It is a draw")

    should_continue = input("Play again? y / n\n").lower()
    if should_continue == "y":
        should_continue = True
    else:
        should_continue = False