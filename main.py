import time
import os
_ = os.system('clear')

grey = '\033[1;30m'
red = '\033[1;31m'
green = '\033[1;32m'
yellow = '\033[1;33m'
blue = '\033[1;34m'
reset = '\033[0m'

ingsput = '\033[43;1;35m'

print(f"{red}Welcome {yellow}To My {blue}Tools\n{reset}")

def ask():
	while True:
		answ = input(f"{ingsput}Save file ? y/n : {reset}")
		if answ == "y":
			save_file()
			print('File saved')
			break
		elif answ == "n":
			print('Unsaved')
			break
		else:
			print('Please enter valid input')
		


def save_file():
	try:
		with open('result.txt', 'a') as f:
			f.write(str(content))
	except FileNotFoundError:
		return('File Not Found')

try:
	while True:
		path = input(f'{ingsput} Enter your file : {reset}')
		print(f'\n{red}Choose {yellow}your {blue}color{reset}\n\n1. Grey\n2. Red\n3. Green\n4. Yellow\n5. Blue\n')
		color = int(input(f'{ingsput} Color : {reset}'))
		try:
			with open(path, 'r') as f:
				content = f.readlines()
				if color == 1:
					print(f'\n{grey}{content}{reset}\n')
					ask()
				elif color == 2:
					print(f'\n{red}{content}{reset}\n')
					ask()
				elif color == 3:
					print(f'\n{green}{content}{reset}\n')
					ask()
				elif color == 4:
					print(f'\n{yellow}{content}{reset}\n')
					ask()
				elif color == 5:
					print(f'\n{blue}{content}{reset}\n')
					ask()
				else:
					print(f'\n{red}Color did not exist\n')
					x = input('Save file ? y/n :')
					if x == 'y':
						save_file()
						print('File Saved')
					elif x == 'n':
						break
		except FileNotFoundError:
			print(f'{red}File not found{reset}')
except KeyboardInterrupt:
	print(f'\n{green} Program Forced To End\n\n {blue}Thanks for using my tools !{reset}\n')
time.sleep(2)
_ = os.system('clear')

