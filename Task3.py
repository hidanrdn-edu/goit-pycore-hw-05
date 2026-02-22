import sys

def parse_log_line(line: str) -> dict:
    parts = line.split()
    if len(parts) < 4:
        return None  # Невірний формат рядка

    date = parts[0]
    timestamp = parts[1]
    log_level = parts[2]
    message = ' '.join(parts[3:])

    return {
        'date': date,
        'timestamp': timestamp,
        'log_level': log_level,
        'message': message
    }

def parse_log_file(file_path: str) -> list:
    log_entries = []
    try:
        with open(file_path, 'r') as file:
            for line in file:
                entry = parse_log_line(line.strip())
                if entry:
                    log_entries.append(entry)
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")  
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
    return log_entries

def filter_logs_by_level(logs: list, level: str) -> list:
    filtered_logs = [log for log in logs if log['log_level'] == level]
    return filtered_logs

def count_logs_by_level(logs: list) -> dict:
    log_count = {}
    for log in logs:
        level = log['log_level']
        if level in log_count:
            log_count[level] += 1
        else:
            log_count[level] = 1
    return log_count

def display_log_counts(counts: dict):
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for level, count in counts.items():
        print(f"{level:<16} | {count}")

def display_log_details(logs: list, level: str):
    print(f"\nДеталі логів для рівня '{level}':")
    for log in logs:
        print(f"{log['date']} {log['timestamp']} - {log['message']}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python Task3.py <log_file_path> [log_level]")
        return
    
    file_path = sys.argv[1]
    log_level = sys.argv[2].upper() if len(sys.argv) > 2 else None
    
    logs = parse_log_file(file_path)
    
    if not logs:
        print("No logs found or error reading file.")
        return
    

    counts = count_logs_by_level(logs)
    
    display_log_counts(counts)
    
    if log_level:
        filtered_logs = filter_logs_by_level(logs, log_level)
        if filtered_logs:
            display_log_details(filtered_logs, log_level)
        else:
            print(f"\nНемає записів для рівня '{log_level}'.")

if __name__ == "__main__":
    main()
    