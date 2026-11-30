''' Slip Card Cipher'''
''' by KryptoMagick (Karl Zander) '''
from random import shuffle

class SLIP:
    def __init__(self, key=None):
        if key is not None:
        	self.deck = list(key)
        else:
            self.deck = list(range(52))
        
    def gen_rand_decks(self):
    	shuffle(self.deck)
    	
    def update(self):
        self.deck.append(self.deck.pop(0))
        self.deck.append(self.deck.pop(0))
        p = self.deck[0]
        q = self.deck[1]
        self.deck[q], self.deck[p] = self.deck[p], self.deck[q]
        o = self.deck[self.deck[p]] % 26
        return o
         
    def encrypt_letter(self, letter):
        num = ord(letter) - 65
        key = self.update()
        num = (num + key) % 26
        return chr(num + 65)
        
    def decrypt_letter(self, letter):
        num = ord(letter) - 65
        key = self.update()
        num = (num - key) % 26
        return chr(num + 65)

    def encrypt(self, letters):
        ctxt = []
        for x in range(len(letters)):
            letter = self.encrypt_letter(letters[x])
            ctxt.append(letter)
        return "".join(ctxt)

    def decrypt(self, letters):
        ptxt = []
        for x in range(len(letters)):
            letter = self.decrypt_letter(letters[x])
            ptxt.append(letter)
        return "".join(ptxt)
        
slip = SLIP()
slip.gen_rand_decks()
m = [chr(65)] * 100000
msg = "".join(m)
ctxt = slip.encrypt(msg)
print(ctxt)
