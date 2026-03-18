import os
import time

def main():
	history = [] # list to store command history

	while True:
		try:
			inputText = input("shell> ").strip() # read the user input and remove leading/trailing whitespace
		except EOFError:
			break

		if not inputText:
			continue # if the input is empty, prompt again

		# exit command
		if inputText == "exit":
			break

# ---- HISTORY ----

		# /// History \\\
		if inputText == "history":
			start = max(0, len(history) - 10) # show the last 10 commands
			for i in range(start, len(history) - 10):
				print(f"{i + 1}: {history[i]}") # print each command with its index
			history.append("history") # add the history command to the history list
			continue
			
		# /// !! Command \\\
		if inputText == "!!":
			if len(history) == 0:
				print("No commands in history.")
				continue
			inputText = history[-1] # get the last command from history
			print(inputText) # print the command being executed

		# /// !N Command \\\
		elif inputText.startswith("!"):
			try:
				index = int(inputText[1:]) - 1 # get the command index from the input
				if index < 0 or index >= len(history):
					print("No such command in history.")
					continue
				inputText = history[index] # get the command at the specified index
				print(inputText) # print the command being executed
			except ValueError:
				print("Invalid history command.")
				continue


# ---- PROCESSING ----

		# add command to history after processing
		history.append(inputText)

		# split the input into a list of words
		inputList = inputText.split() 

		# check for background execution (&)
		background = False
		if inputList[-1] == "&":
			background = True
			inputList = inputList[:-1] # remove the '&' from the command list


		# /// FORK \\\
		try:
			pid = os.fork() # fork the process
		except OSError as e:
			print(f"Fork failed: {e}")
			continue

		# /// CHILD PROCESS \\\
		if pid == 0:
			try:
				os.execvp(inputList[0], inputList) # execute the command using os.execvp()
			except FileNotFoundError:
				print(f"Command not found: {inputList[0]}")
			except Exception as e:
				print(f"Error executing command: {e}")
			os._exit(1) # exit the child process with an error code

		# /// PARENT PROCESS \\\
		else:
			os.waitpid(pid, 0) # wait for the child process to finish

		

if __name__ == "__main__":
	main()