"""Arkadaşlı Flappy
Python ve pygame ile yapılmış, Flappy Bird tarzı bir oyun.
Karakterler arkadaşlarımızın adını taşır, arka plandaki binalarda okuldaki yerlerin adı yazar.
"""
import math
import random
import sys

import pygame

# ====================== AYARLAR ======================
GENISLIK, YUKSEKLIK = 400, 600
FPS = 60
YERCEKIMI = 0.42        # kuş her karede bu kadar hızlanarak düşer
ZIPLAMA = -6.4          # zıplayınca kuşa verilen yukarı hız
MAX_DUSME_HIZI = 8
BORU_GENISLIK = 60
BOSLUK = 160            # alt ve üst boru arasındaki boşluk
BORU_HIZI = 3
KUS_X = 100             # kuş hep bu x konumunda durur

ARKADASLAR = ["Beyza", "Miray", "Zeynep", "Ayşe", "Elif", "Rabia"]
YERLER = ["Yemekhane", "Kütüphane", "Cadde54", "Mavi Durak", "Luna", "Lost"]

# ====================== RENKLER (pastel) ======================
GOKYUZU_UST = (207, 232, 247)
GOKYUZU_ALT = (246, 233, 242)
BORU_ACIK = (230, 180, 196)
BORU_KOYU = (150, 95, 115)
BORU_YANSIMA = (245, 210, 222)
YAZI = (68, 80, 92)
BEYAZ = (255, 255, 255)
PEMBE = (230, 179, 193)
BINA_RENKLERI = [(185, 201, 221), (200, 191, 220), (214, 196, 208), (181, 208, 207)]
KUS_RENKLERI = [
    (236, 182, 198),  # pembe
    (168, 216, 240),  # mavi
    (255, 224, 138),  # sarı
    (185, 228, 181),  # yeşil
    (211, 193, 240),  # mor
    (255, 207, 159),  # turuncu
]

# ====================== TIKLANABİLİR ALANLAR ======================
DURAKLAT_ALANI = pygame.Rect(340, 14, 48, 48)
SOL_OK = pygame.Rect(20, 250, 64, 90)
SAG_OK = pygame.Rect(316, 250, 64, 90)
BASLA_DUGME = pygame.Rect(110, 440, 180, 56)
DEVAM_DUGME = pygame.Rect(110, 290, 180, 50)
BASTAN_DUGME = pygame.Rect(110, 355, 180, 50)
KARAKTER_DUGME = pygame.Rect(90, 420, 220, 50)
TEKRAR_DUGME = pygame.Rect(110, 340, 180, 48)


def koyulastir(renk, miktar):
    """Bir rengin daha koyu halini döndürür (yazı ve kanat için)."""
    return tuple(max(c - miktar, 0) for c in renk)


# ====================== KUŞ ======================
class Kus:
    def __init__(self, isim, renk):
        self.isim = isim
        self.renk = renk
        self.x = KUS_X
        self.y = 300
        self.hiz = 0

    def zipla(self):
        self.hiz = ZIPLAMA

    def guncelle(self):
        self.hiz = min(self.hiz + YERCEKIMI, MAX_DUSME_HIZI)
        self.y += self.hiz

    def kutu(self):
        """Çarpışma kontrolü için kuşun etrafındaki kare."""
        return pygame.Rect(self.x - 15, int(self.y) - 15, 30, 30)

    def ciz(self, ekran, cx=None, cy=None, olcek=1):
        cx = self.x if cx is None else cx
        cy = self.y if cy is None else cy
        o = olcek
        koyu = koyulastir(self.renk, 25)
        # kuyruk
        pygame.draw.polygon(ekran, koyu, [
            (int(cx - 14 * o), int(cy - 2 * o)),
            (int(cx - 27 * o), int(cy - 9 * o)),
            (int(cx - 25 * o), int(cy + 5 * o))])
        # gövde
        pygame.draw.ellipse(ekran, self.renk, pygame.Rect(
            int(cx - 18 * o), int(cy - 14 * o), int(36 * o), int(28 * o)))
        # kanat
        pygame.draw.ellipse(ekran, koyu, pygame.Rect(
            int(cx - 13 * o), int(cy - 2 * o), int(18 * o), int(10 * o)))
        # gaga
        pygame.draw.polygon(ekran, (244, 165, 165), [
            (int(cx + 15 * o), int(cy - 2 * o)),
            (int(cx + 27 * o), int(cy + 2 * o)),
            (int(cx + 15 * o), int(cy + 6 * o))])
        # göz
        pygame.draw.circle(ekran, BEYAZ, (int(cx + 8 * o), int(cy - 5 * o)), int(4.5 * o))
        pygame.draw.circle(ekran, YAZI, (int(cx + 9.5 * o), int(cy - 5 * o)), int(2 * o))


# ====================== BORU ======================
class Boru:
    def __init__(self, x):
        self.x = x
        self.bosluk_y = random.randint(100, YUKSEKLIK - 100 - BOSLUK)  # boşluğun üst kenarı
        self.gecildi = False

    def guncelle(self):
        self.x -= BORU_HIZI

    def kutular(self):
        """Üst ve alt borunun dikdörtgenleri."""
        ust = pygame.Rect(self.x, 0, BORU_GENISLIK, self.bosluk_y)
        alt = pygame.Rect(self.x, self.bosluk_y + BOSLUK, BORU_GENISLIK, YUKSEKLIK)
        return ust, alt

    def _parca_ciz(self, ekran, kutu):
        pygame.draw.rect(ekran, BORU_ACIK, kutu)
        pygame.draw.rect(ekran, BORU_YANSIMA, (kutu.x + 8, kutu.y, 6, kutu.height))   # parlak şerit
        pygame.draw.rect(ekran, BORU_KOYU, (kutu.right - 10, kutu.y, 10, kutu.height))  # gölge şeridi
        pygame.draw.rect(ekran, BORU_KOYU, kutu, 2)                                   # kenar çizgisi

    def ciz(self, ekran):
        ust, alt = self.kutular()
        self._parca_ciz(ekran, ust)
        self._parca_ciz(ekran, alt)
        # boru ağızları (biraz daha geniş)
        self._parca_ciz(ekran, pygame.Rect(self.x - 6, ust.bottom - 26, BORU_GENISLIK + 12, 26))
        self._parca_ciz(ekran, pygame.Rect(self.x - 6, alt.top, BORU_GENISLIK + 12, 26))


# ====================== BİNA ======================
class Bina:
    def __init__(self, x, isim=""):
        self.x = x
        self.isim = isim
        # isimli binalar tabela sığsın diye daha geniş ve uzun
        if isim:
            self.genislik = random.randint(78, 90)
            self.yukseklik = random.randint(140, 260)
        else:
            self.genislik = random.randint(40, 80)
            self.yukseklik = random.randint(80, 300)
        self.renk = random.choice(BINA_RENKLERI)

    def ciz(self, ekran, font):
        ust = YUKSEKLIK - self.yukseklik
        pygame.draw.rect(ekran, self.renk, (self.x, ust, self.genislik, self.yukseklik))
        # pencereler
        for wy in range(ust + 10, YUKSEKLIK - 14, 18):
            for wx in range(self.x + 8, self.x + self.genislik - 10, 14):
                pygame.draw.rect(ekran, (255, 248, 214), (wx, wy, 6, 9))
        # tabela
        if self.isim:
            tabela = pygame.Rect(self.x + 5, ust + 16, self.genislik - 10, 18)
            pygame.draw.rect(ekran, (250, 244, 247), tabela, border_radius=9)
            yazi = font.render(self.isim, True, (125, 95, 115))
            ekran.blit(yazi, yazi.get_rect(center=tabela.center))


# ====================== KONFETİ ======================
class Konfeti:
    def __init__(self, x, y):
        aci = -math.pi / 2 + random.uniform(-1.2, 1.2)   # yukarı doğru, yelpaze gibi
        hiz = random.uniform(6, 14)
        self.x, self.y = x, y
        self.vx = math.cos(aci) * hiz
        self.vy = math.sin(aci) * hiz
        self.renk = random.choice(KUS_RENKLERI)
        self.omur = 150

    def guncelle(self):
        self.vy += 0.25
        self.x += self.vx
        self.y += self.vy
        self.omur -= 1

    def ciz(self, ekran):
        pygame.draw.rect(ekran, self.renk, (int(self.x), int(self.y), 7, 10))


# ====================== OYUN ======================
class Oyun:
    def __init__(self):
        pygame.init()
        self.ekran = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
        pygame.display.set_caption("Arkadaşlı Flappy")
        self.saat = pygame.time.Clock()
        self.font_kucuk = pygame.font.Font(None, 16)
        self.font = pygame.font.Font(None, 28)
        self.font_buyuk = pygame.font.Font(None, 48)
        self.arka_plan = self.gokyuzu_olustur()
        self.bulutlar = [(40, 150, 1.0), (200, 90, 1.3), (330, 210, 0.9), (120, 260, 0.8)]
        self.secili = 0          # seçili karakterin sırası
        self.rekor = 0
        self.ortada = False      # True ise oyun ortasında karakter seçiyoruz
        self.durum = "secim"     # secim, bekle, oyun, dusme, bitti, durdu
        self.geri_sayim_bitis = 0
        self.rekor_zamani = 0
        self.sifirla()

    # ---------- hazırlık ----------
    def gokyuzu_olustur(self):
        """Üstten alta pastel renk geçişli gökyüzünü bir kez çizer."""
        yuzey = pygame.Surface((GENISLIK, YUKSEKLIK))
        for y in range(YUKSEKLIK):
            t = y / YUKSEKLIK
            renk = tuple(int(GOKYUZU_UST[i] + (GOKYUZU_ALT[i] - GOKYUZU_UST[i]) * t) for i in range(3))
            pygame.draw.line(yuzey, renk, (0, y), (GENISLIK, y))
        return yuzey

    def sifirla(self):
        """Oyunu başa sarar (aynı karakterle)."""
        self.kus = Kus(ARKADASLAR[self.secili], KUS_RENKLERI[self.secili % len(KUS_RENKLERI)])
        self.borular = []
        self.skor = 0
        self.sayac = 0
        self.kayma = 0
        self.kirildi = False
        self.konfeti = []
        self.ortada = False
        self.binalar = []
        self.bina_sayac = 0
        while not self.binalar or self.binalar[-1].x < GENISLIK + 100:
            self.bina_ekle()

    def bina_ekle(self):
        x = self.binalar[-1].x + self.binalar[-1].genislik + 2 if self.binalar else 0
        isim = ""
        if self.bina_sayac % 3 == 1:   # her 3 binadan birine yer adı
            isim = YERLER[(self.bina_sayac // 3) % len(YERLER)]
        self.binalar.append(Bina(x, isim))
        self.bina_sayac += 1

    def karakteri_uygula(self):
        """Seçilen karakterin adını ve rengini kuşa verir."""
        self.kus.isim = ARKADASLAR[self.secili]
        self.kus.renk = KUS_RENKLERI[self.secili % len(KUS_RENKLERI)]

    def geri_sayim_baslat(self):
        self.geri_sayim_bitis = pygame.time.get_ticks() + 3000

    def geri_sayim_aktif(self):
        return pygame.time.get_ticks() < self.geri_sayim_bitis

    # ---------- girdi ----------
    def olaylari_isle(self):
        for olay in pygame.event.get():
            if olay.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif olay.type == pygame.KEYDOWN:
                self.tus_basildi(olay.key)
            elif olay.type == pygame.MOUSEBUTTONDOWN:
                self.tiklandi(olay.pos)

    def tus_basildi(self, tus):
        if tus in (pygame.K_p, pygame.K_ESCAPE):
            if self.durum == "oyun":
                self.durum = "durdu"
            elif self.durum == "durdu":
                self.devam_et()
        elif self.durum == "secim":
            if tus == pygame.K_LEFT:
                self.secili = (self.secili - 1) % len(ARKADASLAR)
                self.karakteri_uygula()
            elif tus == pygame.K_RIGHT:
                self.secili = (self.secili + 1) % len(ARKADASLAR)
                self.karakteri_uygula()
            elif tus in (pygame.K_RETURN, pygame.K_SPACE):
                self.secimi_onayla()
        elif tus in (pygame.K_SPACE, pygame.K_UP):
            self.ana_eylem()

    def tiklandi(self, konum):
        if self.durum == "secim":
            if SOL_OK.collidepoint(konum):
                self.secili = (self.secili - 1) % len(ARKADASLAR)
                self.karakteri_uygula()
            elif SAG_OK.collidepoint(konum):
                self.secili = (self.secili + 1) % len(ARKADASLAR)
                self.karakteri_uygula()
            elif BASLA_DUGME.collidepoint(konum):
                self.secimi_onayla()
        elif self.durum == "durdu":
            if DEVAM_DUGME.collidepoint(konum):
                self.devam_et()
            elif BASTAN_DUGME.collidepoint(konum):
                self.sifirla()
                self.durum = "bekle"
            elif KARAKTER_DUGME.collidepoint(konum):
                self.ortada = True
                self.durum = "secim"
        elif self.durum == "bitti":
            if TEKRAR_DUGME.collidepoint(konum):
                self.sifirla()
                self.durum = "bekle"
        elif self.durum == "oyun" and DURAKLAT_ALANI.collidepoint(konum):
            self.durum = "durdu"
        else:
            self.ana_eylem()

    def ana_eylem(self):
        """Boşluk tuşu / ekrana tıklama: duruma göre başlat, zıplat ya da yeniden başlat."""
        if self.durum == "bekle":
            self.durum = "oyun"
            self.kus.zipla()
        elif self.durum == "oyun" and not self.geri_sayim_aktif():
            self.kus.zipla()
        elif self.durum == "bitti":
            self.sifirla()
            self.durum = "bekle"

    def secimi_onayla(self):
        if self.ortada:            # oyun ortasındaydık: kaldığımız yerden devam
            self.ortada = False
            self.durum = "oyun"
            self.geri_sayim_baslat()
        else:                      # yeni oyun
            self.sifirla()
            self.durum = "bekle"

    def devam_et(self):
        self.durum = "oyun"
        self.geri_sayim_baslat()

    # ---------- oyun mantığı ----------
    def guncelle(self):
        if self.durum == "dusme":   # kaybettik: kuş ekrandan düşüp kaybolana kadar bekle
            self.kus.hiz = min(self.kus.hiz + YERCEKIMI, MAX_DUSME_HIZI)
            self.kus.y += self.kus.hiz
            if self.kus.y > YUKSEKLIK + 60:
                self.durum = "bitti"
        elif self.durum == "oyun" and not self.geri_sayim_aktif():
            self.oyun_adimi()
        if self.durum != "durdu":
            for k in self.konfeti:
                k.guncelle()
            self.konfeti = [k for k in self.konfeti if k.omur > 0]

    def oyun_adimi(self):
        self.kus.guncelle()
        self.sayac += 1
        self.kayma += 1

        # yeni boru ekle
        if self.sayac > 40 and (not self.borular or self.borular[-1].x < GENISLIK - 230):
            self.borular.append(Boru(GENISLIK))
        for boru in self.borular:
            boru.guncelle()
        self.borular = [b for b in self.borular if b.x > -BORU_GENISLIK - 10]

        # binaları yavaşça kaydır
        for bina in self.binalar:
            bina.x -= 1
        if self.binalar[0].x + self.binalar[0].genislik < 0:
            self.binalar.pop(0)
        while self.binalar[-1].x < GENISLIK + 100:
            self.bina_ekle()

        # çarpışma ve skor
        kutu = self.kus.kutu()
        carpti = self.kus.y < 0 or self.kus.y > YUKSEKLIK
        for boru in self.borular:
            ust, alt = boru.kutular()
            if kutu.colliderect(ust) or kutu.colliderect(alt):
                carpti = True
            if not boru.gecildi and boru.x + BORU_GENISLIK < KUS_X:
                boru.gecildi = True
                self.skor += 1
                self.rekor_kontrol()
        if carpti:
            self.durum = "dusme"
            self.rekor = max(self.rekor, self.skor)

    def rekor_kontrol(self):
        """Önceki rekoru geçtiysek konfeti patlat."""
        if self.rekor > 0 and self.skor > self.rekor and not self.kirildi:
            self.kirildi = True
            self.rekor_zamani = pygame.time.get_ticks()
            self.konfeti = [Konfeti(GENISLIK // 2, 260) for _ in range(110)]

    # ---------- çizim yardımcıları ----------
    def yazi_ciz(self, metin, x, y, font, renk, kontur=None):
        if kontur:
            for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
                yazi = font.render(metin, True, kontur)
                self.ekran.blit(yazi, yazi.get_rect(center=(x + dx, y + dy)))
        yazi = font.render(metin, True, renk)
        self.ekran.blit(yazi, yazi.get_rect(center=(x, y)))

    def dugme(self, alan, metin):
        pygame.draw.rect(self.ekran, PEMBE, alan, border_radius=alan.height // 2)
        self.yazi_ciz(metin, alan.centerx, alan.centery, self.font, BEYAZ)

    def perde(self, renk):
        """Ekranın üstüne yarı saydam bir tabaka çeker."""
        tabaka = pygame.Surface((GENISLIK, YUKSEKLIK), pygame.SRCALPHA)
        tabaka.fill(renk)
        self.ekran.blit(tabaka, (0, 0))

    def manzara_ciz(self):
        # güneş
        pygame.draw.circle(self.ekran, (253, 240, 214), (80, 110), 40)
        pygame.draw.circle(self.ekran, (255, 233, 184), (80, 110), 26)
        # bulutlar (yavaşça kayar)
        for bx, by, boyut in self.bulutlar:
            x = (bx - self.kayma * 0.25) % (GENISLIK + 120) - 80
            for dx, dy, r in ((0, 0, 16), (20, -9, 20), (42, 0, 15)):
                pygame.draw.circle(self.ekran, BEYAZ, (int(x + dx * boyut), int(by + dy * boyut)), int(r * boyut))

    # ---------- çizim ----------
    def ciz(self):
        self.ekran.blit(self.arka_plan, (0, 0))
        self.manzara_ciz()
        for bina in self.binalar:
            bina.ciz(self.ekran, self.font_kucuk)
        for boru in self.borular:
            boru.ciz(self.ekran)
        self.kus.ciz(self.ekran)
        isim_rengi = koyulastir(self.kus.renk, 70)
        self.yazi_ciz(self.kus.isim, self.kus.x, int(self.kus.y) - 30, self.font, isim_rengi, BEYAZ)
        self.yazi_ciz(str(self.skor), GENISLIK // 2, 50, self.font_buyuk, BEYAZ, YAZI)

        if self.durum == "oyun":
            pygame.draw.circle(self.ekran, BEYAZ, DURAKLAT_ALANI.center, 24)
            pygame.draw.rect(self.ekran, PEMBE, (355, 27, 6, 22))
            pygame.draw.rect(self.ekran, PEMBE, (367, 27, 6, 22))
            if self.geri_sayim_aktif():
                kalan = (self.geri_sayim_bitis - pygame.time.get_ticks()) // 1000 + 1
                self.yazi_ciz(str(kalan), GENISLIK // 2, 300, self.font_buyuk, PEMBE, BEYAZ)
        elif self.durum == "bekle":
            self.yazi_ciz(self.kus.isim + " hazır!", GENISLIK // 2, 170, self.font_buyuk, isim_rengi, BEYAZ)
            self.yazi_ciz("Başlamak için dokun", GENISLIK // 2, 205, self.font, YAZI)
        elif self.durum == "durdu":
            self.perde((255, 255, 255, 150))
            self.yazi_ciz("Duraklatıldı", GENISLIK // 2, 240, self.font_buyuk, YAZI)
            self.dugme(DEVAM_DUGME, "Devam")
            self.dugme(BASTAN_DUGME, "Baştan başla")
            self.dugme(KARAKTER_DUGME, "Karakter değiştir")
        elif self.durum == "secim":
            self.secim_ciz()
        elif self.durum == "bitti":
            self.bitti_ciz()

        for k in self.konfeti:
            k.ciz(self.ekran)
        if self.rekor_zamani and pygame.time.get_ticks() - self.rekor_zamani < 1800 and self.kirildi:
            self.yazi_ciz("Yeni rekor!", GENISLIK // 2, 130, self.font_buyuk, (217, 112, 127), BEYAZ)

    def secim_ciz(self):
        self.perde((255, 255, 255, 200))
        self.yazi_ciz("Karakterini seç", GENISLIK // 2, 90, self.font_buyuk, YAZI)
        self.kus.ciz(self.ekran, GENISLIK // 2, 290, 3)
        self.yazi_ciz(self.kus.isim, GENISLIK // 2, 385, self.font_buyuk, koyulastir(self.kus.renk, 70), BEYAZ)
        self.yazi_ciz(f"{self.secili + 1} / {len(ARKADASLAR)}", GENISLIK // 2, 415, self.font, YAZI)
        # oklar
        pygame.draw.circle(self.ekran, PEMBE, (52, 295), 30)
        pygame.draw.circle(self.ekran, PEMBE, (348, 295), 30)
        pygame.draw.polygon(self.ekran, BEYAZ, [(60, 280), (60, 310), (42, 295)])
        pygame.draw.polygon(self.ekran, BEYAZ, [(340, 280), (340, 310), (358, 295)])
        self.dugme(BASLA_DUGME, "Devam" if self.ortada else "Başla")

    def bitti_ciz(self):
        panel = pygame.Rect(40, 195, 320, 205)
        pygame.draw.rect(self.ekran, (252, 247, 249), panel, border_radius=24)
        pygame.draw.rect(self.ekran, PEMBE, panel, 3, border_radius=24)
        self.yazi_ciz("GAME OVER", GENISLIK // 2, 240, self.font_buyuk, (217, 112, 127))
        self.yazi_ciz("Skor: " + str(self.skor), GENISLIK // 2, 292, self.font_buyuk, YAZI)
        if self.kirildi:
            self.yazi_ciz("Yeni rekor!", GENISLIK // 2, 322, self.font, (217, 112, 127))
        else:
            self.yazi_ciz("Rekor: " + str(self.rekor), GENISLIK // 2, 322, self.font, YAZI)
        self.dugme(TEKRAR_DUGME, "Tekrar oyna")

    # ---------- ana döngü ----------
    def calistir(self):
        while True:
            self.olaylari_isle()
            self.guncelle()
            self.ciz()
            pygame.display.flip()
            self.saat.tick(FPS)


if __name__ == "__main__":
    Oyun().calistir()
