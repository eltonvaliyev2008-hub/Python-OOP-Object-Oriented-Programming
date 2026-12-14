"""from uuid import uuid4
from datetime import datetime
from socket import gethostname , gethostbyname
from enum import Enum
from pprint import pprint

class Status(Enum):
    Active = 1
    Modified = 2
    Passive = 3

class BaseEntity:
    def __init__(self):
        self.__id = None
        self.__create_date = None
        self.__computer_name = None
        self.__ip_address = None
        self.__status = None

    def set_values_private_attributes(self):
        self.__id = uuid4()
        self.__create_date = datetime.now()
        self.__computer_name = gethostname()
        self.__ip_address = gethostbyname(gethostname())
        self.__status = Status.Active

class Product(BaseEntity):
    def __init__(self, name: str, description: str):
        super().__init__()
        self.description = description
        self.name = name
        self.__price = None
        self.__stock = None

    def set_values_product_attributes(self, price: float, stock: int):
        if price > 0 and stock > 0:
            super().set_values_private_attributes()
            self.__price = price
            self.__stock = stock
            print('Product has been created')
            pprint(self.__dict__)
        else:
            print('Invalid inputs..!\nProduct has not been created..!')

p1 = Product(name='Boxing Gloves', description='A boxing gloves')
p1.set_values_product_attributes(price=50, stock=10)"""

"""
from abc import ABC, abstractmethod
from datetime import datetime

class BaseBill:
    def __init__(self, bill_name: str, value_add_task: float, amount: float):
        self.amount = amount
        self.value_add_task = value_add_task
        self.bill_name = bill_name


class WaterBill(BaseBill):
    def __init__(self, bill_name: str, value_add_task: float, amount: float, mill: int):
        super().__init__(bill_name, value_add_task, amount)
        self.mill = mill


class NaturalGasBill(BaseBill):
    def __init__(self, bill_name: str, value_add_task: float, amount: float, m3: float):
        super().__init__(bill_name, value_add_task, amount)
        self.m3 = m3


class ElectricityBill(BaseBill):
    def __init__(self, bill_name: str, value_add_task: float, amount: float, kw: float):
        super().__init__(bill_name, value_add_task, amount)
        self.kw = kw


class BaseService(ABC):
    @abstractmethod
    def calculate_bill(self, bill: BaseBill) -> float:
        pass

    def create_log(self, bill: BaseBill, calculate_bill_result: float) -> str:
        with open(file='bill_info.txt', mode='a', encoding='utf-8') as file:
            file.write(
                f'Bill Name: {bill.bill_name}\n'
                f'Total Amount: {calculate_bill_result}\n'
                f'Payment Date: {datetime.now()}\n'
                f'=================================\n'
            )
        return f'{bill.bill_name} payment.'


class WaterBillService(BaseService):
    def calculate_bill(self, bill: WaterBill) -> float:
        return bill.value_add_task * bill.amount * bill.mill


class NaturalGasService(BaseService):
    def calculate_bill(self, bill: NaturalGasBill) -> float:
        return bill.value_add_task * bill.amount * bill.m3


class ElectricityService(BaseService):
    def calculate_bill(self, bill: ElectricityBill) -> float:
        return bill.value_add_task * bill.amount * bill.kw


water_bill = WaterBill(bill_name='ISKI', value_add_task=25.5, amount=45.7, mill=100)
water_bill_service = WaterBillService()
bill_result = water_bill_service.calculate_bill(bill=water_bill)
water_bill_service.create_log(bill=water_bill, calculate_bill_result=bill_result)"""


"""class Sebet:
    def __init__(self):

        self.mehsullar = []

    def elave(self , ad):
        self.mehsullar.append(ad)

    def __len__(self):
        return len(self.mehsullar)

    def __contains__(self , ad):
        return ad in self.mehsullar

    def __getitem__(self , index):
        return self.mehsullar[index]

s = Sebet()
s.elave("alma")
s.elave("nar")
print(len(s))
print('alma' in s)
print('heyva' in s)
print(s[0])

for x in s:
    print('dovr:', x)"""

"""class Vektor:
    def __init__(self , x , y):
        self.x = x
        self.y = y

    def __add__(self , other):
        return Vektor(self.x + other.x , self.y + other.y)

    def __sub__(self, other):
        return Vektor(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        return Vektor(self.x * k, self.y * k)

    def __str__(self):
        return f'{type(self).__name__}({self.x}, {self.y})'

v1 = Vektor(1, 2)
v2 = Vektor(3, 4)
print(v1 + v2)
print(v2 - v1)
print(v1 * 3)
print(v1)
"""


"""class Isdifadeci:
    def __init__(self , ad , yas):
        self.ad = ad
        self.yas = yas

    @classmethod
    def from_string(cls , metn):
        ad , yas = metn.split('-')
        return cls(ad , int(yas))

    @staticmethod
    def yas_yoxla(yas):
        return 0 <= yas <= 120

a = Isdifadeci.from_string('Ali-25')
print(a.ad, a.yas)
print(Isdifadeci.yas_yoxla(150))
print(Isdifadeci.yas_yoxla(25))"""


"""class Telebe:

    def __init__(self , ad , yas , bal):
        self.ad = ad
        self.yas = yas
        self.bal = bal

    def __eq__(self, value):
        return self.ad == value.ad and self.yas == value.yas and self.bal == value.bal

    def __lt__(self, other):
        return self.bal < other.bal

    def to_dict(self):
        return {'ad' : self.ad , 'yas' : self.yas , 'bal' : self.bal}

    @classmethod
    def from_dict(cls , d):
        return cls(d['ad'] , d['yas'] , d['bal'])

t1 = Telebe('Aysel', 19, 85)
t2 = Telebe('Orxan', 20, 72)
t3 = Telebe('Leyla', 18, 91)

print(t1.to_dict())

import json

try:
    json.dumps(t1)
except TypeError as e:
    print('TypeError:', e)

with open('telebeler.json', 'w', encoding='utf-8') as f:
    json.dump([t.to_dict() for t in (t1, t2, t3)], f)

with open('telebeler.json', encoding='utf-8') as f:
    yuklenen = [Telebe.from_dict(d) for d in json.load(f)]

print(yuklenen[0] == t1)
print(len(yuklenen))
print(yuklenen[0] is t1)"""


class Mehsul:
    def __init__(self, ad, qiymet):
        self.ad = ad
        self.qiymet = qiymet

    def __str__(self):
        return f'{self.ad} ({self.qiymet} AZN)'

    def __eq__(self, other):
        return self.ad == other.ad


class Sebet:
    def __init__(self):
        self.siyahi = []

    def elave(self, mehsul, say=1):
        for cut in self.siyahi:
            if cut[0] == mehsul:
                cut[1] += say
                return
        self.siyahi.append([mehsul, say])

    def cixar(self, ad):
        for cut in self.siyahi:
            if cut[0].ad == ad:
                self.siyahi.remove(cut)
                return True
        return False

    def cem(self):
        return sum(m.qiymet * s for m, s in self.siyahi)

    def __len__(self):
        return len(self.siyahi)

    def __str__(self):
        xetler = [f'{m.ad} x{s} = {m.qiymet * s} AZN' for m, s in self.siyahi]
        xetler.append(f'Cəmi: {self.cem()} AZN')
        return '\n'.join(xetler)


class Musteri:
    def __init__(self, ad, balans):
        self.ad = ad
        self.balans = balans

    def al(self, sebet):
        c = sebet.cem()
        if self.balans >= c:
            self.balans -= c
            sebet.siyahi.clear()
            return True
        return False


alma = Mehsul('Alma', 2)
armud = Mehsul('Armud', 3)
s = Sebet()
s.elave(alma, 5)
s.elave(armud, 2)
s.elave(alma, 1)
print(s)
print(len(s))
m1 = Musteri('Ali', 10)
print(m1.al(s))
m2 = Musteri('Aysel', 50)
print(m2.al(s), m2.balans, len(s))