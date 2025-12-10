from abc import ABC, abstractmethod

#Abstraction
class Pembayaran(ABC): #CLASS ABSTRACT
    @abstractmethod
    def proses_pembayaran(self):
        pass

class KartuDebit(Pembayaran):
    def proses_pembayaran(self, jumlah):
        print(f"Pembayaran sebesar Rp {jumlah} dengan kartu debit berhasil diporses")

class GoPay(Pembayaran):
    def proses_pembayaran(self, jumlah):
        print(f"Pembayaran sebesar Rp {jumlah} dengan GoPay berhasil diporses")

#Penggunaan
p1 = KartuDebit()
p2 = GoPay()

print("=== Status Pembayaran ===")
for p in [p1, p2]:
    p.proses_pembayaran(90000)