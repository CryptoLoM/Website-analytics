import csv
import sys
import time

def solve_analytics(file_day1, file_day2):
    users_day1 = set()
    user_product_day1 = set()

    try:
        with open(file_day1, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if len(row) < 2: continue
                u_id, p_id = row[0].strip(), row[1].strip()
                users_day1.add(u_id)
                user_product_day1.add(f"{u_id}_{p_id}")
    except FileNotFoundError:
        print(f"Error: File {file_day1} not found.")
        return

    users_day2 = set()
    target_users = set()

    try:
        with open(file_day2, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if len(row) < 2: continue
                u_id, p_id = row[0].strip(), row[1].strip()
                users_day2.add(u_id)
                if f"{u_id}_{p_id}" not in user_product_day1:
                    target_users.add(u_id)
    except FileNotFoundError:
        print(f"Error: File {file_day2} not found.")
        return

    both_days_users = users_day1.intersection(users_day2)
    final_result = target_users.intersection(both_days_users)

    print(f"Users found: {len(final_result)}")
    for u_id in sorted(final_result):
        print(u_id)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python main.py <file1.csv> <file2.csv>")
    else:
        start_time = time.time()
        solve_analytics(sys.argv[1], sys.argv[2])
        print(f"Execution time: {time.time() - start_time:.4f} sec")