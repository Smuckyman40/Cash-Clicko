import sys

if sys.platform != "win32":
    print("Uh oh! Cash Clicko requires Windows to run, due to using msvcrt.")
    input("Press Enter to exit...")
    sys.exit()
elif sys.version_info < (3, 14):
    print("Whoops! Cash Clicko requires Python 3.14 or newer.")
    input("Press Enter to exit...")
    sys.exit()
else:
    import msvcrt
    import os
    import time
    
    def main(): 
        cash = 0
        cps = 0
        
        class Upgrade:
            def __init__(self, name, cost, cps, earn, letto):
                self.name = name
                self.cost = cost
                self.cps = cps
                self.owned = 0
                self.earn = earn
                self.letto = letto
            
            def buy(self):
                nonlocal cash
                if cash >= self.cost:
                    cash -= self.cost
                    self.owned += 1
                    self.cost = int(self.cost * 1.3)
    
        upgrades = {
            "Autoclicker": Upgrade("Autoclicker", 15, 300, 1, "A")
        }
        
        def save_game():
            with open("cash_clicko_save.txt", "w") as f:
                f.write(f"{cash}\n")
                f.write(f"{cps}\n")
                for item in upgrades.values():
                    f.write(f"{item.owned},{item.cost}\n")
                    
        def load_game():
            nonlocal cash, cps
            if os.path.exists("cash_clicko_save.txt"):
                lines = open("cash_clicko_save.txt").read().splitlines()
                cash = int(lines[0])
                cps = float(lines[1])
                for i, item in enumerate(upgrades.values(), start=2):
                    owned, cost = lines[i].split(",")
                    item.owned, item.cost = int(owned), int(cost)
                    
        def format_num(numbey):
            if numbey < 1000:
                return f"{numbey}"
            for suffix in ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]:
                numbey /= 1000.0
                if numbey < 1000:
                    return f"{numbey:.2f}{suffix}"
            return "too high lol"
                    
        def draw_screen():
            print("\033[H", end="")
            print("===========================")
            print("==== CASH CLICKO: v1.0 ====")
            print("===========================")
            print(f"Cash: ${format_num(cash)}\033[K")
            print(f"CPS: {format_num(cps)}\033[K")
            print("===========================")
            for item in upgrades.values():
                print(f"{item.name}s: {item.owned} | ${format_num(item.cost)} [{item.letto}]\033[K")
            print("===========================")
            
        load_game()
        
        print("\033[?25l")
        os.system('cls')
        draw_screen()
                    
        ticks = 0
        
        while True:
            draw_screen()
            
            ticks += 1
            
            for item in upgrades.values():
                if item.owned > 0 and ticks % item.cps == 0:
                    cash += item.earn * item.owned
                    
            if msvcrt.kbhit():
                key = msvcrt.getwch().lower()
                if key == " ":
                    cash += 1
                if key == "a":
                    upgrades["Autoclicker"].buy()
                if key == "q":
                    os.system('cls')
                    print("Thanks for playing!")
                    print("\033[?25h")
                    save_game()
                    break
                    
            time.sleep(0.01)
            
if __name__ == "__main__":
    main()