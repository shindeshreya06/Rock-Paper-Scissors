import random
import emoji

print(emoji.emojize(":video_game: :fire: Rock Paper Scissors :fire: :video_game:"))
print()

options = ["rock", "paper", "scissor"]

emojis = {
    "rock":emoji.emojize(":rock:"),
    "paper": "📄",
    "scissor": "✂️"
}

user = input("Enter your choice (rock/paper/scissor): ").lower()

if user not in options:
    print(emoji.emojize(":cross_mark: Invalid Input! Please enter rock, paper or scissor."))
    exit()

print(f"You chose: {user} {emojis[user]}")

computer = random.choice(options)

print(f"Computer chose: {computer} {emojis[computer]}")

print("-" * 35)

# Tie case
if(user == computer):
    print(emoji.emojize(":handshake: It's a Tie!"))

# User's win cases
elif(user == "rock" and computer=="scissor"):
    print(emoji.emojize(":party_popper: Congratulations! You Win! :trophy:"))
elif(user == "paper" and computer=="rock"):
    print(emoji.emojize(":party_popper: Congratulations! You Win! :trophy:"))
elif(user == "scissor" and computer=="paper"):
    print(emoji.emojize(":party_popper: Congratulations! You Win! :trophy:"))

# Computer's win cases
elif(user == "rock" and computer == "paper"):
    print(emoji.emojize(":robot: Computer Wins! Better luck next time! :clapping_hands:"))
elif(user == "paper" and computer == "scissor"):
    print(emoji.emojize(":robot: Computer Wins! Better luck next time! :clapping_hands:"))
elif(user == "scissor" and computer == "rock"):
    print(emoji.emojize(":robot: Computer Wins! Better luck next time! :clapping_hands:"))

else:
    print(emoji.emojize(":cross_mark: Invalid Input!"))

print(emoji.emojize("\n:smiling_face_with_sunglasses: Thanks for playing!"))
