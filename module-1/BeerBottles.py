
"""
Program: BeerBottles.py
Author: Valerie Sanchez
Course: CSD 325 - Advanced Python
Assignment: Module 1.3 - On the Wall
Date: December 6, 2026

Description:
This program asks the user how many bottles of beer are on the wall.
It calls a countdown function that displays the song lyrics while
counting down to one bottle. The program then reminds the user to
buy more bottles of beer.
"""


def countdown_function(bottle_count):
    """
    Counts down the bottles and displays the song lyrics.

    Args:
        bottle_count: The starting number of beer bottles.
    """


    while bottle_count > 0:
        if bottle_count == 1:

            print("1 bottle of beer on the wall, 1 bottle of beer.")
            print("Take one down and pass it around, 0 bottles of beer on the wall.")
        else:
            print(f"{bottle_count} bottles of beer on the wall, {bottle_count} bottles of beer.")
            next_word = "bottle" if bottle_count - 1 == 1 else "bottles"
            print(f"Take one down and pass it around, {bottle_count - 1} {next_word} of beer on the wall.")
        bottle_count = bottle_count - 1

bottle_count = int(input("Enter number of bottles: "))
countdown_function(bottle_count)
print("Time to buy more bottles of beer.")

