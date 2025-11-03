print("💸 BiteWise – Be Wise with Every Bite You Skip 💸")

fee = 52000
meals = 4
days = 150
cost = fee / (meals * days)

date = input("Enter today's date (DD/MM): ")

print("Answer with 'yes' or 'no' 👇")
breakfast = input("Did you have breakfast today? ").lower()
lunch = input("Did you have lunch today? ").lower()
snacks = input("Did you have evening snacks today? ").lower()
dinner = input("Did you have dinner today? ").lower()

skipped = 0
if breakfast == "no":
    skipped += 1
if lunch == "no":
    skipped += 1
if snacks == "no":
    skipped += 1
if dinner == "no":
    skipped += 1

money_wasted = skipped * cost

print("----- DAILY SUMMARY -----")
print(f"Date: {date}")
print(f"Meals skipped: {skipped}")
print(f"Money wasted today: ₹ {money_wasted:.2f}")

if skipped == 0:
    print("No skips, no regrets - solid day.")
elif skipped <= 2:
    print("Still in the safe zone.")
else:
    print("You paid for food and ate air - that's a bad deal :(")
