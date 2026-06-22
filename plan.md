Plan:
The player is an astronaut who wakes up on a mysterious planet after a crash. The player must explore 
different areas of the planet by making choices (A/B options). Each choice leads the player closer to 
finding their crashed ship or deeper into dangerous situations. The game progresses through a series 
of decision points. The player will eventually reach one of several endings depending on the choices 
they make -
Successfully finding the ship and escaping the planet
Getting lost on the planet
Failing the mission due to wrong choices
The goal is to survive and escape the planet by making the correct decisions.

Requirements List
Basic Game (Must-Have)
Player starts on a mysterious planet
Text-based story with A/B choices
At least 3 decision points
At least 2 endings (win/lose)
Simple structure using functions

Main Game (Nice-to-Have)
More story paths and branching choices
3–5 different endings
Simple tracking of player choices using variables
Expanded exploration of the planet (multiple locations)
Replay option after game ends
Advanced Game (Wish List)
Inventory system (items found on planet)
Random events using the random module
Score system based on choices
Hidden or secret ending
Save/load progress using a file
Coding Plan (Procedures / Structure)

The program will be built using functions such as:
start_game() → begins the story
planet_choice_1() → first decision point
path_left() / path_right() → branching story paths
find_ship() → winning condition
game_over() → losing condition
Game Flow (Simplified)

Start Game
→ Wake up on planet
→ Choice 1 (explore left or right)
→ Choice 2 (find clue or ignore it)
→ Choice 3 (approach structure or continue exploring)
→ Ending:
Find ship → escape (win)
Wrong choices → lost or death (lose)