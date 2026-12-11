# Arkadaşlı Flappy

Python ve **pygame** ile yaptığım, Flappy Bird tarzı bir oyun. Karakterler arkadaşlarımın adını taşıyor ve her biri farklı renkte bir kuş. Arka plandaki binaların üstünde okuldaki yerlerin adı yazıyor (Yemekhane, Kütüphane, Cadde54, Mavi Durak, Luna, Lost).

## Ne yapar?

- Başlangıçta oklarla bir arkadaş (karakter) seçilir.
- Ekrana tıklayarak ya da boşluk tuşuyla kuş zıplatılır, borulara çarpmadan geçilir. Her boru 1 puan.
- Oyun duraklatılabilir, baştan başlatılabilir, oyun ortasında karakter değiştirilebilir. Duraklatmadan devam ederken 3 saniyelik geri sayım olur.
- Kaybedince kuş aşağı düşer, sonra skor ve "Tekrar oyna" butonu çıkar.
- Rekor kırılınca ekranda konfeti patlar.

## Nasıl çalıştırılır?

Bilgisayarda **Python 3.10 veya üstü** kurulu olmalı (python.org; kurulumda **Add Python to PATH** kutusunu işaretle). İlk çalıştırmada internet gerekir, çünkü `pygame-ce` kütüphanesi indirilir. ZIP olarak indirdiysen önce klasöre çıkar (sağ tık, Tümünü ayıkla).

**Windows:** `calistir.bat` dosyasına çift tıkla. Gerekli kütüphaneyi kendisi kurar ve oyunu açar.

**Elle çalıştırmak için** (Windows, Mac, Linux), proje klasöründe terminal açıp:

```
pip install -r requirements.txt
python main.py
```

Yönetici izni yoksa: `pip install --user pygame`

## Kontroller

| Tuş / Dokunuş | Görevi |
|---|---|
| Boşluk, yukarı ok, fare tıklaması | Zıpla / başlat |
| Sağ üstteki ⏸ ya da P / Esc | Duraklat |
| Sol / sağ ok | Karakter seç |
| Enter | Seçimi onayla |

## Kod nasıl çalışıyor?

Kod tek dosyada (`main.py`) ve sınıflarla düzenlendi:

- `Kus`: kuşun konumu, hızı, zıplaması ve çizimi. Her karede yer çekimi hızı artırır.
- `Boru`: boruların konumu, boşluğun yeri ve çizimi. Boşluk her boruda rastgele seçilir.
- `Bina`: arka plandaki binalar. Her 3 binadan birine yer adı yazılır.
- `Konfeti`: rekor kırınca patlayan renkli parçacıklar.
- `Oyun`: ana sınıf. Oyunun durumunu (`secim`, `bekle`, `oyun`, `dusme`, `bitti`, `durdu`) tutar ve her karede şu sırayı izler: girdileri al, oyunu güncelle, ekrana çiz.

Çarpışma kontrolü için kuşun etrafında bir kare (`pygame.Rect`) var. Bu kare borunun üst ya da alt dikdörtgenine değerse kaybedilir.

## Yapay zeka kullanımı

> Bu bölümü kendi cümlelerinle düzenle: hangi aracı, hangi iş için, nasıl kullandığını yaz.

- Kullanılan araç: Claude (Anthropic)
- Oyun fikri, karakterler, yer adları, renk ve tasarım tercihleri bana ait. Kodun yazımında ve düzenlenmesinde Claude'dan yardım aldım.
- Yazılan kodu derste öğrendiklerimle (fonksiyonlar, listeler, sınıflar) okuyup anladım ve sunumda anlatacağım.
