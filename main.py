# main.py
# Is file ko RPS_game.py aur RPS.py ke saath run karein.

# RPS_game.py se game function aur bots ko import karein
from RPS_game import play, mrugesh, abby, quincy, kris

# RPS.py se apne player function ko import karein
from RPS import player

# Har bot ke khilaaf 1000 games khelein
print("Player vs Quincy:")
play(player, quincy, 1000)
print("\nPlayer vs Abby:")
play(player, abby, 1000)
print("\nPlayer vs Kris:")
play(player, kris, 1000)
print("\nPlayer vs Mrugesh:")
play(player, mrugesh, 1000)

# Neeche diye gaye code ko uncomment karke unit tests run karein.
# import test_module
# test_module.run_tests()
