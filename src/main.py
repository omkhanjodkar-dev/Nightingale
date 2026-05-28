import os
import time
import pygetwindow as pgw

def setup():
    pass

def cls():
    os.system('cls')

def getOpenWindows():
    lis = pgw.getAllTitles()
    result = []
    
    for ctr in range(0, len(lis)):
        if lis[ctr] != '':
            result.append(lis[ctr])
    
    return result

def focus(window):
    window.restore()
    window.activate()

def unfocus(window):
    window.minimize()

def getActive():
    return pgw.getActiveWindowTitle()

def slp(t):
    time.sleep(t)

def calibrate(window: str):
    cls()
    print("Calibration in progress...")
    win = pgw.getWindowsWithTitle(window)[0]
    for i in range(1, 4):
        print(f"Test({i}/3)")
        slp(1)
        focus(win)
        if getActive() != window:
            return False
        slp(1)
        unfocus(win)
        if getActive() == window:
            return False
        slp(1)
    return True


def main():
    cls()
    print("Welcome!")
    print("What do you want to do today?")
    print("\t1. Focus Window(s)")
    print("\t2. Focus Input Device(s)")
    print("\t3. Custom")
    choice = int(input("\n: "))
    if choice == 1:
        cls()
        print("Alright!")
        print("These are the currently opened windows you have: ")
        result = getOpenWindows()
        for i in range(0, len(result)):
            print(f"\t{i+1}. {result[i]}")
        choice = int(input("\n: "))
        window = result[choice - 1]
        calibrationResult = calibrate(window)
    elif choice == 2:
        pass
    elif choice == 3:
        pass
    else:
        print("Invalid Input!")

if __name__ == "__main__":
    setup()
    main()