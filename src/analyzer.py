with open("samples/auth_sample.log", "r", encoding="utf-8") as log_file:
    for line in log_file:
        if "Failed password" in line:
            print(line.strip())