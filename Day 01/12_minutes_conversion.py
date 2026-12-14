total_minutes = int(input("Enter total minutes: "))
hours, minutes = divmod(total_minutes, 60)
print(f"{hours} Hours {minutes} Minutes ")