def total_salary(path):
    try:
        total = 0
        count = 0
        
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                
                try:
                    parts = line.split(',')
                    if len(parts) != 2:
                        print(f"Warning: wrong format for the line '{line}', skip")
                        continue
                    salary = float(parts[1])
                    total += salary
                    count += 1
                    
                except (ValueError, IndexError) as e:
                    print(f"Warning: line processing error '{line}': {e}")
                    continue
        
        if count == 0:
            print("Warning: file doesn't have correct data")
            return (0, 0)
        
        average = total / count
        
        return (total, average)
    
    except FileNotFoundError:
        print(f"Error: file '{path}' not found")
        raise
    except Exception as e:
        print(f"File reading error: {e}")
        raise


# Use example
if __name__ == "__main__":
    test_file = "salary_data.txt"
    
    try:
        total, average = total_salary(test_file)
        print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
    except Exception as e:
        print(f"Не вдалося обробити файл: {e}")
