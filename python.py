import random
import math
import sys
import time

def loader_spinner_animation(duration=2):
    spinner = ["|","/","-","\\"]
    end_with = time.time() + duration
    i = 0

    while (time.time()< end_with):
        sys.stdout.write("\r      ⏳ Thinking"+ spinner[i % len(spinner)])
        sys.stdout.flush()
        time.sleep(0.1)
        i = i + 1
    sys.stdout.write("\r      ✅ Done!      \n")
    sys.stdout.flush()

def play_game():
    print()
    print("🙏 Welcome To The Number Guessing Game!")
    print("🎯 Choose a Number From 1 to 100.")
    print()

    computer_Guess = random.randint(1,100)
    attempts = 1
    max_Attempts = 10

    while (attempts <= max_Attempts):
        print(f"🔁 Attempts: {attempts}")
        try:
            player_Guess = int(input("🫵   Your Guess: "))

            if (player_Guess > 100 or player_Guess < 1):
                loader_spinner_animation(duration=2)
                print("⚠️  Please! Choose a Number Between 1 to 100.")
                continue

            print("      🤔 Checking Your Guess...")
            loader_spinner_animation(duration=2)

            if (player_Guess > computer_Guess):
                print("📈 Too High!")
            elif(player_Guess < computer_Guess):
                print("📉 Too Low!")
            else: 
                print(f"🎉 Congratulations! You Have Guessed It in {attempts} attempts 🍾")
                break

            if (attempts == 1):
                if(computer_Guess % 2 == 0):
                    print("🔍 Hint: The Number is Even.")
                    print()
                else:
                    print("🧠 Hint: The Number is Odd.")
                    print()

            elif (attempts == 2):
                if(computer_Guess % 3 == 0):
                    print("🔍 Hint: The Number is Divisible By 3.")
                    print()
                else:
                    print("🧠 Hint: The Number is not Divisible by 3.")
                    print()

            elif (attempts == 3):
                root = math.isqrt(computer_Guess)
                if(root*root == computer_Guess):
                    print("🔍 Hint: The Number is a Perfect Square Number.")
                    print()
                else:
                    print("🧠 Hint: The Number is not a Perfect Sqaure Number.")
                    print()
            
            elif (attempts == 4):
                if(computer_Guess > 50):
                    print("🔍 Hint: The Numbr is Greater Than 50")
                    print()
                else:
                    print("🧠 Hint: The Number is Smaller Than 50")
                    print()

            else:
                sum_of_digit = sum(int(i)for i in str(computer_Guess))
                print(f"💡 Hint: The Sum of Its Digit is {sum_of_digit}")
                print()
            attempts = attempts + 1

        except ValueError:
            print("Invalid Input")
         
    else:
        print(f"💢 You Have Reached You Max Attempts.\n   The Number Was {computer_Guess}\n🤞 Better Luck Next Time. ")
        
while True:
    play_game()
    while True:
        play_again = input("▶️ Do You Want To Play Again? (yes/no)").strip().lower()
        if (play_again == "yes"):
            print("🎮 Restarting the Game!")
            loader_spinner_animation(duration=2)
            break
        elif(play_again == "no"):
            print("🫂 Thank You For Playing My Game!")
            sys.exit()
        else:
            print("❓ Please Type yes Or no.")
