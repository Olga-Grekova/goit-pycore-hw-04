def get_cats_info(path):

    cats_list = []
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                try:
                    cat_id, name, age = line.split(',')
                    
                    cat_info = {
                        "id": cat_id,
                        "name": name,
                        "age": age
                    }
                    
                    cats_list.append(cat_info)
                    
                except ValueError:
                    print(f"Error: wrong line format: {line}")
                    continue
                    
    except FileNotFoundError:
        print(f"Error: file '{path}' not find")
        return []
    except PermissionError:
        print(f"Error: permissions to access file missed '{path}'")
        return []
    except Exception as e:
        print(f"File can't be read: {e}")
        return []
    
    return cats_list


# Use exapmle
if __name__ == "__main__":
    cats_info = get_cats_info("cats_file.txt")
    print(cats_info)