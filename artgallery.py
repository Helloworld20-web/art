class ItsArt:
    def __init__(self, artist, seller):
        self.artist = artist
        self.seller = seller
        self.art = []
        print(f"Art gallery by {self.artist}")

    def purchase(self, name, cost):
        self.art.append(name)
        self.art.append(cost)
        print(f"{name} with the price of: {cost} has been added to {self.artist}'s Gallery")

    def sell(self, name, cost):
        if name in self.art:
            self.art.remove(name)
            self.art.remove(cost)
            print(f"{name} with the price of: {cost} has been sold")

    def displayart(self):
        print(f"\n--- {self.artist} ({self.seller}) ---")
        if self.art:
            for i, name in enumerate(self.art, 1):
                print(f"  {i}. {name}")
        else:
            print("  No songs yet. Add some!")


    def __del__(self):
        print(f"Art gallery by '{self.artist}' has ended. Goodbye!")

artistname = input("Please enter artist name: ")
sellername = input("Please enter seller name: ")

gallery = ItsArt(artistname, sellername)

while True:
    print("\n1. Add Art  2. Remove Art  3. View Gallery  4. Delete & Quit")
    choice = input("Enter your choice: ")

    if choice == "1":
        artname = input("Enter song name: ")
        cost = input("Enter price amount: ")
        gallery.purchase(artname, cost)
    elif choice == "2":
        artname = input("Enter art name to sell: ")
        cost = input("Enter price amount: ")
        gallery.sell(artname, cost)
    elif choice == "3":
        gallery.displayart()
    elif choice == "4":
        del gallery
        break
    else:
        print("Invalid choice. Enter 1, 2, 3, or 4.")