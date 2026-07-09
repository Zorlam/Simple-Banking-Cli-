import pickle
users = {}
current_user = None

def save_file(users):
    with open("bank_data.pkl", "wb") as file:
        pickle.dump(users, file)
    
def load_file():
    try:
        with open("bank_data.pkl", "rb") as file:
            data = pickle.load(file)
            return data
    except FileNotFoundError:
        return {}

def check_login(current_user):
    if current_user is None:
        print("You have to log in first!")
        return False
    else:
        return True


def show_balance(users, current_user):
        balance = users[current_user]["balance"]
        print(f'You have ${balance:,.2f} in your account')

    
def show_history(users, current_user):
    print("\n === Transaction History === ")
    history = users[current_user]["history"]
    for item in history:
        print(f"{item['type']}: ${item['amount']:,.2f}")

def withdraw_money(users, current_user, withdraw):
    balance = users[current_user]["balance"]
    history = users[current_user]["history"]
    if withdraw > balance:
        transaction = {
            "type": "Failed withdraw",
            "amount": withdraw
        }
        print("Insuficcient funds!")
        history.append(transaction)
    else:
        balance = users[current_user]["balance"]
        users[current_user]["balance"] -= withdraw
        
        transaction = {
                "type": "withdraw",
                  "amount": withdraw
        }
        history.append(transaction)
        print(f'{withdraw:,.2f} Withdrawn')

def deposit_money(users, current_user, deposit):
    balance = users[current_user]["balance"]
    users[current_user]["balance"] += deposit

    history = users[current_user]["history"]
    transaction = {
        "type": "deposit",
        "amount": deposit
    }
    print(f'${deposit:,.2f} Added to account')
    history.append(transaction)
    
def create_account(users, username):
    if username in users: 
        print("account already exists")
        return users
    
    users[username] = {
        "balance": 0.00,
        "history": []
    }
    print("Account created successfully")
    return users

def login(users, username):
    if username in users:
        print(f'Welcome {username}')
        return username
    else:
        print("This user does not exist")
    return None

users = load_file()

while True:
    print("\n == Welcome to Z's bank == ")
    print("1. Deposit")
    print("2. Check Balance")
    print("3. Transaction History")
    print("4. Withdraw")
    print("5. Exit")
    print("6. Create an account")
    print("7. Login")


    try:
        take = int(input("Select an option: "))
    except:
        print("Invalid option")
        continue
    if take not in [1, 2, 3, 4, 5, 6, 7]:
        print("Out of menu range")
        continue
    elif  take in [1, 2, 3, 4] and not check_login(current_user):
            continue
    

    if take == 1:
        deposit = float(input("How much would you like to deposit?: "))
        balance = deposit_money(users, current_user, deposit)
        save_file(users)

    elif take == 2:
        show_balance(users, current_user)

    elif take == 3:
        show_history(users, current_user)

    elif take == 4:
        withdraw = float(input("Enter an amount you would like to withdraw: "))
        withdraw_money(users, current_user, withdraw)
        save_file(users)
    
    elif take == 5:
        break

    elif take == 6:
        username = input("Enter a username: ")
        users = create_account(users, username)
        save_file(users)

    elif take == 7:
        username = input("Enter your username")
        username = login(users, username)
        current_user = username 
