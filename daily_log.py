from datetime import date

# Manipulates the date to a wanted format
def get_date(a_date):
    return f'{a_date.month}/{a_date.day}/{a_date.year}'

# Adds to the file
def add_to(filename, log_text):
    with open(filename, 'a', encoding='utf-8') as file:
        file.write(f'{date.today()} | {log_text}\n')

# Gets the number of lines and then returns it for the count
def count_entries(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return len(file.readlines())

# Opens the file (use with so it automatically closes) and then saves it to filename and prints the success message 
def open_and_edit_file(filename):  

    log_text = get_user_input()
        
    if log_text:
        # Get the date in a wanted format
        todays_date = get_date(date.today())
        
        # append and print the statement to show user its saved
        add_to(filename, log_text)

        count = count_entries(filename)

        if count == 1:
            print(f'Saved on {todays_date}! You have {count} entry!')
        else:
            print(f'Saved on {todays_date}! You have {count} entries!')

    else:
        print('No entry was made. Please enter something to be tracked.')

def get_user_input():

    log_text = input('What would you like to log today?\n')
    
    if len(log_text.strip()) != 0:
        return log_text.strip()
    
    return None

def main():
    open_and_edit_file('log.txt')

# Run only when executed directly, not when a different script imports its functions
if __name__=="__main__":
    main()

# As for my reflection, I think what was difficult was knowing what to append and what to log, also adding the encoding='utf-8' was cool as it allows special characters and emojis in the log!