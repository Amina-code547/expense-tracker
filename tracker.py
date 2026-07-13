import json
def main():
  try:
    with open("expenses.json" , "r") as file:
      expenses = json.load (file)
  except FileNotFoundError:
    expenses = []  #Holds all expenses

  while True:
    print("\n--Expense Tracker--")
    print("1. Add expense")
    print("2. View expenses")
    print("3. View Total")
    print("4. Exit")

    choice = input("Choose an option: ")
    if choice == "1":
      amount = input ("Amount: ")
      category = input("Category: ")
      note = input("Note: ")

      expense = {"amount":amount, "category": category, "note": note}
      expenses.append(expense)
      print("Added:" ,amount , "-" , category, "-" , note)

    elif choice == "2":
      for expense in expenses:
        print(expense["amount"], "-" , expense["category"]  , "-" , expense["note"])

    elif choice == "3":
      total = 0
      for expense in expenses :
        total = total + float(expense["amount"])
      print ("Total:" , total)

      
      
    elif choice == "4":
      print("Goodbye!")
      break

main()