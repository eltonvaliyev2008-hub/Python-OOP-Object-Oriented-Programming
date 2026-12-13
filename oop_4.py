"""class Telebe:
    def __init__(self, ad, bal):
        self.ad = ad
        self.bal = bal

    def __eq__(self, other):
        return self.ad == other.ad and self.bal == other.bal

    def __lt__(self, other):
        return self.bal < other.bal

    def __str__(self):
        return f'{self.ad} ({self.bal})'


class Magistr(Telebe):
    def __init__(self, ad, bal, tezis):
        super().__init__(ad, bal)
        self.tezis = tezis

    def __eq__(self, other):
        return super().__eq__(other) and self.tezis == other.tezis

    def __str__(self):
        return super().__str__() + f' [tezis: {self.tezis}]'


m1 = Magistr('Aysel', 85, 'AI')
m2 = Magistr('Aysel', 85, 'AI')
m3 = Magistr('Aysel', 85, 'Web')
t = Telebe('Orxan', 72)

print(m1 == m2, m1 == m3, t < m1)
print(sorted([m1, t])[0])
print(m1)"""

#! kod verilib sehvi ozum tapdim 3 dene
"""class Heyvan:
    def __init__(self, ad):
        self.ad = ad
        self.yemler = []

    def ye(self, yem):
        self.yemler.append(yem)


class It(Heyvan):
    def __init__(self, ad, cins):
        super().__init__(ad)
        self.cins = cins

    def ses(self):
        return 'Hav'

    def tanit(self):
        return f'{self.ad} ({self.cins})'


class Pisik(Heyvan):
    def __init__(self, ad):
        super().__init__(ad)

    def ses(self):
        return 'Miyau'


a = It('Rex', 'Buldoq')
b = It('Max', 'Pudel')
a.ye('sumuk')
print(b.yemler)
print(a.tanit())
print(Pisik('Tom').ses())"""

"""
class Mehsul:
    def __init__(self , ad ,qiymet):
        self.ad = ad
        self.qiymet = qiymet

    def qiymet_hesabla(self , say = 1):
        return self.qiymet * say


class Endirimli(Mehsul):

    def __init__(self, ad, qiymet , endirim):
        super().__init__(ad, qiymet)
        self.endirim = endirim

    def qiymet_hesabla(self, say=1):
        return super().qiymet_hesabla(say) - (100 - self.endirim) / 100

class Elektronika(Mehsul):

    def __init__(self, ad, qiymet , zemanet):
        super().__init__(ad, qiymet)
        self.zemanet = zemanet

    def qiymet_hesabla(self, say=1):
        return super().qiymet_hesabla(say) + self.zemanet * say


class Sebet:
    def __init__(self):
        self.siyahi = []

    def elave(self , mehsul , say = 1):
        self.siyahi.append([mehsul , say])

    def cem(self):
        return sum(m.qiymet_hesabla(s) for m, s in self.siyahi)

    def __len__(self):
        return len(self.siyahi)

    def __str__(self):
        setirler = [f'{m.ad} x{s} = {m.qiymet_hesabla(s)} AZN' for m, s in self.siyahi]
        return '\n'.join(setirler + [f'Cemi: {self.cem()} AZN'])

sb = Sebet()
sb.elave(Mehsul('Alma', 2), 5)
sb.elave(Endirimli('Armud', 4, 25), 2)
sb.elave(Elektronika('Telefon', 500, 12), 1)
print(len(sb))
print(sb.cem())
print(sb)"""


"""class Heyvan:
    def hereket(self):
        return ['hereket']

class Ucan(Heyvan):
    def hereket(self):
        return ['ucur'] + super().hereket()

class Uzen(Heyvan):
    def hereket(self):
        return ['uzur'] + super().hereket()

class Ordek(Ucan, Uzen):
    def hereket(self):
        return ['ordek'] + super().hereket()

print(Ordek().hereket())
print([k.__name__ for k in Ordek.__mro__])
"""
"""
from datetime import datetime


class BaseBill:
    def __init__(self, bill_name: str, value_add_task: float, amount: float):
        self.amount = amount
        self.value_add_task = value_add_task
        self.bill_name = bill_name

    def calculate_bill(self) -> float:
        return self.value_add_task * self.amount

    def create_log(self):
        with open(file='bill_info.txt', mode='a', encoding='utf-8') as file:
            file.write(
                f'Bill Name: {self.bill_name}\n'
                f'Total Amount: {self.calculate_bill()}\n'
                f'Payment Date: {datetime.now()}\n'
                f'================================\n'
            )


class WaterBill(BaseBill):
    def __init__(self, bill_name: str, value_add_task: float, amount: float, mill: int):
        super().__init__(bill_name, value_add_task, amount)
        self.mill = mill

    def calculate_bill(self) -> float:
        return super().calculate_bill() * self.mill


class NaturalGasBill(BaseBill):
    def __init__(self, bill_name: str, value_add_task: float, amount: float, m3: float):
        super().__init__(bill_name, value_add_task, amount)
        self.m3 = m3

    def calculate_bill(self) -> float:
        return super().calculate_bill() * self.m3


class ElectricityBill(BaseBill):
    def __init__(self, bill_name: str, value_add_task: float, amount: float, kw: float):
        super().__init__(bill_name, value_add_task, amount)
        self.kw = kw

    def calculate_bill(self) -> float:
        return super().calculate_bill() * self.kw


water_bill = WaterBill(bill_name='ISKI', value_add_task=25.5, amount=45.7, mill=100)
water_bill.create_log()"""

