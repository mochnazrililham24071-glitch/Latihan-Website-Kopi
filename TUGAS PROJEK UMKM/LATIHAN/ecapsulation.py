#Polymorphism dengan inheritance
class Hewan:
    def suara(self):
        pass #method dikosongi akan diisi pada class abak

class Kucing(Hewan):
    def suara(self):
        return "Meonggg"

class Ayam(Hewan):
    def suara(self):
        return "Kukuruyuk"

class Kambing(Hewan):
    def suara(self):
        return "Mbekkk"

#Daftar Objek
hewan_list = [Kucing(), Ayam(), Kambing()]
for h in hewan_list:
    print(h.suara())

#Polymorphism tanpa inheritance
class Burung:
    def terbang(self):
        print("Burung terbang di udara")

class Pesawat:
    def terbang(self):
        print("Pesawat terbang di langit")

#Fungsi polymorphic
def aksi_terbang(objek):
    objek.terbang()

#Panggil fungsi dengan berbagai objek
aksi_terbang(Burung())
aksi_terbang(Pesawat())

#Polymorphism sehari-hari
class Pembayaran:
    def proses_pembayaran(self):
        pass

class Qris(Pembayaran):
    def proses_pembayaran(self):
        print("Pembayaran dengan QRIS sedabg diproses....")

class Transfer(Pembayaran):
    def proses_pembayaran(self):
        print("Pembayaran dengan Transfer sedabg diproses....")

class Dana(Pembayaran):
    def proses_pembayaran(self):
        print("Pembayaran dengan Dana sedabg diproses....")

bayar = [Qris(), Transfer(), Dana()]
for b in bayar:
    b.proses_pembayaran()

#Latihan 
class AlatMusik:
    def mainkan(self):
        pass

class Gitar(AlatMusik):
    def mainkan(self):
        print ("Gitar dipetik...jreng!")

class Piano(AlatMusik):
    def mainkan(self):
        print ("Piano dimainkan...ting ting!")

class Drum(AlatMusik):
    def mainkan(self):
        print ("Drun dipukul...dum dum!")

Mainkan = [Gitar(), Piano(), Drum()]
for b in Mainkan:
    b.mainkan()