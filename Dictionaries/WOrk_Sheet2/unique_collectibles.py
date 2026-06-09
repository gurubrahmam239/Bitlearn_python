
"""
3. The Unique Collector’s Auction
You’re at a collector’s auction. Each lot number is a key, and the value is the type of collectible. Auctioneers want to quickly know how many unique collectibles are being auctioned, not just the number of lots. Can you wow them with an instant count?
Input: auction = {'lot1': 'coin', 'lot2': 'stamp', 'lot3': 'coin', 'lot4': 'comic'}
Expected Output: Unique collectibles: ['coin', 'stamp', 'comic']
"""
#Find unique collectibles
def unique_collectibles():
    auction = {'lot1': 'coin','lot2': 'stamp','lot3': 'coin','lot4': 'comic'}
    items = list(set(auction.values()))
    print("Unique collectibles:", items)
unique_collectibles()