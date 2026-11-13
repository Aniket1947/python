def name():
    print("Welcome to Aniket Homes.")
print(f'If it print __main__ it mean running from orignal file and if it provide file name it mean this code is import from another file and running from the given file.This is running from {__name__}.')
if __name__ == "__main__":
    name()