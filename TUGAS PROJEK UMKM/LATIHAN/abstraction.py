from abc import ABC, abstractmethod

#Abstraction
class KetuaIT(ABC): #CLASS ABSTRACT
    @abstractmethod
    def KejarDeadline(self):
        pass

class Programmer(KetuaIT):
    def KejarDeadline(self):
        print("Menulis dan memperbaiki kode")

class Designer(KetuaIT):
    def KejarDeadline(self):
        print("Membuat design interface web")

class Marketer(KetuaIT):
    def KejarDeadline(self):
        print("Membuat konten di medsos")

#Penggunaan
Anggota_Tim = [Programmer(), Designer(), Marketer()]

print("=== Aktivitas Tim IT ===")
for anggota in Anggota_Tim:
    anggota.KejarDeadline()
