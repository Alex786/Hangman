import random
import os
import subprocess
import urllib.request
import json

offline_status = False
wordbank = ["python","programming","hangman","challenge","developer","crazy"]

def choose_word():
	if offline_status == True:
		return random.choice(wordbank)

	if offline_status == False:
		#word database
		print("Connecting To Internet...")
		return get_online_word()

def get_online_word():
	url = "https://random-word-api.herokuapp.com/word"

	try:
		with urllib.request.urlopen(url) as response:
			data = json.loads(response.read())
			clear_screen()
			return data[0]
	except Exception as e:
		input(f"Error fetching online word: {e}\nFalling back to offline word.\nPress Enter to continue.")
		clear_screen()
		return random.choice(wordbank)

def draw_hud(display_word,tries_left, guessed_letters):
	print(f"Word: {display_word}")
	print(f"Tries left: {tries_left}")
	print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
	
def clear_screen():
	command = 'cls' if os.name == 'nt' else 'clear'
	subprocess.call(command, shell=True)

def title_screen():
	clear_screen()
	global offline_status
	print(f"Hangman\nProgrammed by: Alexander Brown\nCopyright 2026\n1: Start Game\n2: Offline Mode: {offline_status}\n3: Exit")
	choice = input("Enter your choice: ")
	if choice not in ['1', '2', '3']:
		clear_screen()
		title_screen()
		return
	if choice == '1':
		clear_screen()
		main()
	elif choice == '2':
		clear_screen()
		offline_status = not offline_status
		title_screen()
	elif choice == '3':
		clear_screen()
		exit()

def main():
	secret_word = choose_word()
	guessed_letters = []
	tries = len(secret_word) + 3
	tries_left = tries
	while tries_left > 0 and not all(letter in guessed_letters for letter in secret_word):
		display_word = ''.join([letter if letter in guessed_letters else '_' for letter in secret_word])
		draw_hud(display_word, tries_left, guessed_letters)
		guess = input("Guess a letter: ").lower()

		if len(guess) != 1 or not guess.isalpha():
			clear_screen()
			print("Invalid input. Please enter a single letter.")
			continue

		if guess in guessed_letters:
			clear_screen()
			print("You already guessed that letter. Try again.")
			continue

		if guess in secret_word:
			guessed_letters.append(guess)
			clear_screen()
			continue

		if guess not in secret_word:
			guessed_letters.append(guess)
			clear_screen()
			tries_left -= 1
			continue

	else:
		if tries_left == 0 and not all(letter in guessed_letters for letter in secret_word):
			clear_screen()
			print(f"Game Over! The secret word was: {secret_word}")
			input("Press Enter to return to the title screen. ")
		elif all(letter in guessed_letters for letter in secret_word):
			clear_screen()
			print(f"Congratulations! You guessed the word: {secret_word}")
			input("Press Enter to return to the title screen. ")

	title_screen()

#start of program
title_screen()