dates = ["10-11-2024","14-07-2024","18-09-2024","08-09-2024","03-09-24","12-01,24"]
result = {
"1":0,
"2":0,
"3":0,
"4":0,
"5":0,
"6":0,
"7":0,
"8":0,
"9":0,
"10":0,
"11":0,
"12":0


}



for date in dates:
    print(date)
    splitted = date.split("-")
    month = splitted[1]
    month_as_int = int(month)
    match month_as_int:
        case 1:
            print("1 Found")
            current_value = result["1"]
            update_value = current_value + 1
            result["1"] = update_value

        case 2:
            print("2 found")
            current_value = result["1"]
            update_value = current_value + 1
            result["1"] = update_value

    print(f"the result is {result}")