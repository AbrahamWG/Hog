from dice import six_sided, make_test_dice
from ucb import main, trace, interact

GOAL = 100

def roll_dice(num_rolls, dice=six_sided):
    assert type(num_rolls) == int, "num_rolls must be an integer."
    assert num_rolls > 0, "Must roll at least once."
    
    total = 0
    k = 0
    sow_sad = False

    while k < num_rolls:
        value = dice()
        if value == 1:
            sow_sad = True
        total += value
        k += 1
    
    if sow_sad:
        return 1
    else:
        return total


def boar_brawl(player_score, opponent_score):
    second_digit = opponent_score % 100 
    k = 0 
    while second_digit >= 10:
        second_digit -= 10
        k += 1 

    calculation = 3 * abs(player_score % 10 - k)
    if calculation == 0:
        return 1
    else:
        return calculation


def take_turn(num_rolls, player_score, opponent_score, dice=six_sided):
    assert type(num_rolls) == int, "num_rolls must be an integer."
    assert num_rolls >= 0, "Cannot roll a negative number of dice in take_turn."
    assert num_rolls <= 10, "Cannot roll more than 10 dice."
    
    if num_rolls == 0:
        return boar_brawl(player_score, opponent_score)
    else:
        return roll_dice(num_rolls, dice=dice)


def simple_update(num_rolls, player_score, opponent_score, dice=six_sided):
    score = player_score + take_turn(num_rolls, player_score, opponent_score, dice)
    return score


def is_prime(n):
    if n == 1:
        return False
    k = 2
    while k < n:
        if n % k == 0:
            return False
        k += 1
    return True


def num_factors(n):
    count = 0
    k = 1

    while k <= n:
        if n % k == 0:
            count += 1
        k += 1
    return count


def sus_points(score):
    if num_factors(score) == 3 or num_factors(score) == 4:
        k = score
        while k > 0:
            if is_prime(k) == True:
                return k
            k += 1
    else:
        return score


def sus_update(num_rolls, player_score, opponent_score, dice=six_sided):
    score = simple_update(num_rolls, player_score, opponent_score, dice)
    final_score = sus_points(score)
    return final_score


def always_roll_5(score, opponent_score):
    return 5


def play(strategy0, strategy1, update, score0=0, score1=0, dice=six_sided, goal=GOAL):
    who = 0

    while score0 < goal and score1< goal:
        if who == 0:
            num_rolls = strategy0(score0, score1)
            score0 = update(num_rolls, score0, score1, dice)
        else:
            num_rolls = strategy1(score1, score0)
            score1 = update(num_rolls, score1, score0, dice)
        who = 1 - who

    return score0, score1


def always_roll(n):
    assert n >= 0 and n <= 10

    def always(curr_score, opp_score):
        return n
    
    return always


def catch_up(score, opponent_score):
    if score < opponent_score:
        return 6
    else:
        return 5


def is_always_roll(strategy, goal=GOAL):
    n, k = 0, 0
    first_score = strategy(0, 0)
    while n < goal:
        while k < goal:
            if first_score != strategy(n, k):
                return False
            k += 1
        n += 1
        k = 0
    return True


def make_averaged(original_function, times_called=1000):
    def average_and_return(*args):
        total, k = 0, 0
        while k < times_called:
            total += original_function(*args)
            k += 1
        return total / times_called
    return average_and_return


def max_scoring_num_rolls(dice=six_sided, times_called=1000):
    num_rolls, max_ave, lower_roll = 1, 0, 10
    averaged_dice = make_averaged(roll_dice, times_called)

    while num_rolls <= 10:
        rolled_dice_average = averaged_dice(num_rolls, dice)
        if max_ave < rolled_dice_average:
            max_ave = rolled_dice_average
            lower_roll = num_rolls
        num_rolls += 1
    return lower_roll


def winner(strategy0, strategy1):
    score0, score1 = play(strategy0, strategy1, sus_update)
    if score0 > score1:
        return 0
    else:
        return 1


def average_win_rate(strategy, baseline=always_roll(6)):
    win_rate_as_player_0 = 1 - make_averaged(winner)(strategy, baseline)
    win_rate_as_player_1 = make_averaged(winner)(baseline, strategy)
    return (win_rate_as_player_0 + win_rate_as_player_1) / 2


def run_experiments():
    six_sided_max = max_scoring_num_rolls(six_sided)
    print("Max scoring num rolls for six-sided dice:", six_sided_max)

    print("always_roll(6) win rate:", average_win_rate(always_roll(6)))
    print("catch_up win rate:", average_win_rate(catch_up))
    print("always_roll(3) win rate:", average_win_rate(always_roll(3)))
    print("always_roll(8) win rate:", average_win_rate(always_roll(8)))

    print("boar_strategy win rate:", average_win_rate(boar_strategy))
    print("sus_strategy win rate:", average_win_rate(sus_strategy))
    print("final_strategy win rate:", average_win_rate(final_strategy))


def boar_strategy(score, opponent_score, threshold=11, num_rolls=6):
    if boar_brawl(score, opponent_score) >= threshold:
        return 0
    else:
        return num_rolls


def sus_strategy(score, opponent_score, threshold=11, num_rolls=6):
    if (sus_update(0, score, opponent_score) - score) >= threshold:
        return 0
    else:
        return num_rolls


def final_strategy(score, opponent_score):
    return 6


@main
def run(*args):
    import argparse

    parser = argparse.ArgumentParser(description="Play Hog")
    parser.add_argument(
        "--run_experiments", "-r", action="store_true", help="Runs strategy experiments"
    )

    args = parser.parse_args()

    if args.run_experiments:
        run_experiments()
