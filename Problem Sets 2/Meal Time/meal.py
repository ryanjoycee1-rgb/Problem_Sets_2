def convert(time):
    x, y = time.split(":")
    x = int(x) + int(y)/60
    return x 

def main():
    time = (input("What is the time? "))
    x = convert(time)

    if 7.00 <= x <= 8.00:
        print("breakfast time")
    elif 12.00 <= x <= 13.00:
        print("lunch time")
    elif 18.00 <= x <= 19.00:
        print("dinner time")
    
if __name__ == "__main__":
    main()

