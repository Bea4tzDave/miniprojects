from collections import Counter

print("pls out your log file beside this file")
path_to_log_file = input("Enter the path to the text file: ")
with open (path_to_log_file, 'r') as log_file:
    data = log_file.readlines()

time_of_log_file: str  = data[0].strip().split()[0]
first_event_time: str  = data[0].strip().split()[1]
last_event_time: str  = data[-1].strip().split()[1]
level: list = [line.strip().split()[2] for line in data]
error_messages: list = [" ".join(line.strip().split()[3:]) for line in data if line.strip().split()[2] == "ERROR"]
line_count = len(data)

level_counter = Counter(level)
error_messages_counter = Counter(error_messages)
print(level_counter)

print(f"""
SUMMARY REPORT — 2024-01-15
==============================
Total lines:       {line_count}
INFO:              {level_counter["INFO"]}
WARNING:           {level_counter["WARNING"]}
ERROR:             {level_counter["ERROR"]}
CRITICAL:          {level_counter["CRITICAL"]}

Top errors:
""")

for message, count in error_messages_counter.most_common():
    print(f"{message} x{count}")

print(f"""
First event: {first_event_time}
Last event:  {last_event_time}
""")

while True:
    choice: str = input("Your summary has been created would you like me to make a txt file for your summary (y/n): ").strip().lower()
    if choice in ("y", "yes"):
        with open ("summary.txt", 'w') as summary_file:
            summary_file.write(f"""
SUMMARY REPORT — 2024-01-15
==============================
Total lines:       {line_count}
INFO:              {level_counter["INFO"]}
WARNING:           {level_counter["WARNING"]}
ERROR:             {level_counter["ERROR"]}
CRITICAL:          {level_counter["CRITICAL"]}

Top errors:
""")
            for message, count in error_messages_counter.most_common():
                summary_file.write(f"{message} x{count} \n")

            summary_file.write(f"""
First event: {first_event_time}
Last event:  {last_event_time}
            """)
            print("Successfully created summary.txt file")
            break
    if choice in ("n", "no"):
        print("Thank you for using this program")
        quit()

    else:
        print("Invalid input")
