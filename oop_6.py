"""class Temperatur:
    def __init__(self , celsius):
        self.celsius = celsius

    @staticmethod
    def c_to_f(c):
        return c * 9 / 5 + 32

    @classmethod
    def from_fahrenheit(cls , f):
        return cls((f - 32) * 5 / 9)

    def __str__(self):
        return f'{self.celsius} C'

print(Temperatur.c_to_f(100))
t = Temperatur.from_fahrenheit(212)
print(t)
print(Temperatur.from_fahrenheit(32))"""

"""class Hesab:
    def __init__(self , ad , balans = 0):
        self.ad = ad
        self.__balans = balans

    @property
    def balans(self):
        return self.__balans

    def artir(self , mebleg):
        if not isinstance(mebleg , (int , float)) or mebleg <= 0:
            raise ValueError('mebleg 0 dan boyuk olmalidir')
        else:
            self.__balans += mebleg

    def azalt(self , mebleg):
        if not isinstance(mebleg , (int , float)) or mebleg <= 0:
            raise ValueError('mebleg 0 dan boyuk olmalidir')
        else :
            if self.__balans >= mebleg:
                self.__balans -= mebleg
                return True
            return False

h = Hesab('Ali', 100)
print(h.balans)
h.artir(50)
print(h.balans)
print(h.azalt(500))
print(h.azalt(30), h.balans)
try:
    h.artir(-5)
except ValueError as e:
    print('ValueError:', e)
try:
    h.balans = 1000
except AttributeError:
    print('balans-a yazmaq olmur')
try:
    print(h.__balans)
except AttributeError:
    print('__balans-a birbasa cixis yoxdur')
print(vars(h))
print(h._Hesab__balans)"""

"""class Duzbucaqli:
    def __init__(self , en ,uzun):
        self.en = en
        self.uzun = uzun

    @property
    def sahe(self):
        return self.en * self.uzun

    @property
    def perimetr(self):
        return 2 * (self.en + self.uzun)

r = Duzbucaqli(3, 4)
print(r.sahe, r.perimetr)
r.en = 10
print(r.sahe, r.perimetr)
try:
    r.sahe = 5
except AttributeError:
    print('sahe-ye yazmaq olmur')
print(vars(r))"""


"""class Telebe:
    def __init__(self, ad, bal):
        self.ad = ad
        self.bal = bal

    @property
    def bal(self):
        return self._bal

    @bal.setter
    def bal(self, yeni):
        if not isinstance(yeni, int) or not 0 <= yeni <= 100:
            raise ValueError('bal 0-100 arasi tam eded olmalidir')
        self._bal = yeni

t = Telebe('Aysel', 85)
print(t.bal)
t.bal = 90
print(t.bal)
for yeni in (150, -1, 'yuksek'):
    try:
        t.bal = yeni
    except ValueError as e:
        print('ValueError:', e)
try:
    Telebe('X', 200)
except ValueError as e:
    print('yaradilarken:', e)
print(vars(t))
t._bal = 999
print(t.bal)"""

"""
class Heyvan:
    say = 0

    def __init__(self , ad):
        self.ad = ad

        Heyvan.say += 1

    @classmethod
    def say_goster(cls):
        return f'{cls.say} heyvan yaradilib'

class It(Heyvan):
    pass

Heyvan('Tom'); It('Rex'); It('Max')
print(Heyvan.say_goster())
print(It.say_goster())
print(Heyvan.say, It.say)

print(It.__mro__)"""
"""
from abc import ABC, abstractmethod

class Odenis(ABC):
    def __init__(self , ad):
        self.ad = ad

    @abstractmethod
    def komissiya(self , mebleg):
        pass

    def ode(self , mebleg):
        k = self.komissiya(mebleg=mebleg)
        return f'{self.ad}: {mebleg} AZN, komissiya {k}, cemi {mebleg + k}'

class Kart(Odenis):
    def komissiya(self, mebleg):
        return mebleg * 0.02

class Nagd(Odenis):
    def komissiya(self, mebleg):
        return 0

for o in [Kart('Visa'), Nagd('Nagd')]:
    print(o.ode(100))
try:
    Odenis('X')
except TypeError:
    print('TypeError')

class Pis(Odenis):
    pass

try:
    Pis('Y')
except TypeError:
    print('TypeError')"""

from dataclasses import dataclass , field

"""@dataclass
class Mehsul:
    ad : str
    qiymet : float
    etiketler : list = field(default_factory=list)

@dataclass(frozen=True)
class Koordinat:
    x : float
    y : float

a = Mehsul('Alma', 2)
b = Mehsul('Alma', 2)
print(a)
print(a == b, a is b)
a.etiketler.append('meyve')
print(a.etiketler, b.etiketler)

k = Koordinat(1, 2)
try:
    k.x = 5
except Exception as e:
    print(type(e).__name__)
print(len({k, Koordinat(1, 2)}))"""


"""from dataclasses import dataclass, asdict, replace

@dataclass(order=True)
class Telebe:
    bal: int
    ad: str

    def __post_init__(self):
        if not 0 <= self.bal <= 100:
            raise ValueError('bal 0-100 arasi olmalidir')

siyahi = [Telebe(85, 'Aysel'), Telebe(72, 'Orxan'), Telebe(91, 'Leyla')]
print(sorted(siyahi)[0].ad)
print(max(siyahi).ad)
print(Telebe(72, 'Orxan') < Telebe(85, 'Aysel'))
try:
    Telebe(150, 'X')
except ValueError as e:
    print('ValueError:', e)
t = siyahi[0]
print(asdict(t))
print(replace(t, bal=95))
print(t)"""

"""from abc import ABC , abstractmethod

class Isci(ABC):
    def __init__(self , ad , maas):
        self.ad = ad
        self.maas = maas

    @property
    def maas(self):
        return self.__maas

    @maas.setter
    def maas(self , yeni):
        if not isinstance(yeni , (int , float)) or yeni <= 0:
            raise ValueError('maas 0-dan boyuk olmalidir')
        self.__maas = yeni

    @staticmethod
    def vergi(maas):
        return round(maas *0.14 , 2)

    @classmethod
    def from_string(cls , metn):
        ad , maas = metn.split('-')
        return cls(ad , float(maas))

    @abstractmethod
    def net_maas(self):
        pass

class SadeIsci(Isci):
    def net_maas(self):
        return self.maas - self.vergi(self.maas)

class Menecer(Isci):
    def __init__(self, ad, maas , bonus):
        super().__init__(ad, maas)
        self.bonus = bonus

    def net_maas(self):
        umumi = self.maas + self.bonus
        return umumi - self.vergi(umumi)

i = SadeIsci.from_string('Ali-1000')
print(i.ad, i.maas, i.net_maas())
m = Menecer('Veli', 2000, 500)
print(m.net_maas())
print(Isci.vergi(1000))
try:
    i.maas = -5
except ValueError as e:
    print('ValueError:', e)
try:
    Isci('X', 5)
except TypeError:
    print('TypeError')
try:
    print(i.__maas)
except AttributeError:
    print('AttributeError')
print(vars(i))"""

"""import json
from abc import ABC, abstractmethod
from dataclasses import dataclass, asdict

@dataclass
class Mehsul:
    ad : str
    qiymet : float
    say : int = 1

    @staticmethod
    def qiymet_duzgundur(q):
        if not isinstance(q , (int , float)) or q <= 0 :
            return False
        return True

    def __post_init__(self):
        if not self.qiymet_duzgundur(self.qiymet):
            raise ValueError('qiymet musbet olmalidir')

    @property
    def cem(self):
        return self.qiymet * self.say

    @classmethod
    def from_dict(cls , d):
        return cls(d['ad'] , d['qiymet'] , d['say'])

class Anbar(ABC):

    @abstractmethod
    def elave(self , mehsul):
        pass
    @abstractmethod
    def tap(self, ad):
        pass
    @abstractmethod
    def cem(self):
        pass

class YaddasAnbar(Anbar):
    def __init__(self):
        self.__mehsullar = []

    def elave(self, mehsul):
        return self.__mehsullar.append(mehsul)

    def tap(self , ad):
        for i in self.__mehsullar:
            if i.ad == ad:
                return i
        return None

    def cem(self):
        return sum(m.cem for m in self.__mehsullar)

    def __len__(self):
        return len(self.__mehsullar)

    def json_yaz(self , fayl):
        with open(fayl , mode='w' , encoding='utf-8') as f:
            json.dump([asdict(m) for m in self.__mehsullar] , f)

    @classmethod
    def json_oxu(cls, fayl):
        anbar = cls()
        with open(fayl, encoding='utf-8') as f:
            for d in json.load(f):
                anbar.elave(Mehsul.from_dict(d))
        return anbar

a = YaddasAnbar()
a.elave(Mehsul('Alma', 2, 5))
a.elave(Mehsul('Armud', 3, 2))
print(len(a))
print(a.tap('Armud'))
print(a.tap('Yoxdur'))
print(a.cem())
a.json_yaz('anbar.json')
b = YaddasAnbar.json_oxu('anbar.json')
print(b.cem() == a.cem(), len(b))
try:
    Anbar()
except TypeError:
    print('TypeError')
try:
    a.__mehsullar
except AttributeError:
    print('AttributeError')
try:
    Mehsul('Bos', -1)
except ValueError as e:
    print('ValueError:', e)
print(Mehsul.qiymet_duzgundur(5), Mehsul.qiymet_duzgundur(-5))"""