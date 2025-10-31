class Telefon:
    def __init__(self, brend, model, batareya):
        self.brend = brend
        self.model = model
        self.batareya = batareya  

    def batareya_korsat(self):
        print(f"Batareya darajasi: {self.batareya}%")

    def zaryadla(self, miqdor):
        self.batareya += miqdor
        if self.batareya > 100:
            self.batareya = 100
        print(f"Telefon zaryadlandi. Hozirgi batareya darajasi: {self.batareya}%")



tel = Telefon("Samsung", "Galaxy S24", 45)

tel.batareya_korsat()

tel.zaryadla(30)

tel.batareya_korsat()
