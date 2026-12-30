# -*- coding: utf-8 -*-
"""YKS setinin plan verisi: üniteler, duraklar, öğrenme çıktıları, çıkmış soruların yeri ve kurallar (onaylı taslak, 29 Aralık 2026).

Sayfa, test ve soru sayısı burada YAZMAZ: scripts/plan.py kurallardan hesaplar. Bir kural ya da durak değişince yalnız bu dosya
değişir, sonra `python3 scripts/plan.py --denetle` çalıştırılır.
Program: Kimya Dersi Öğretim Programı (2028 sınavı için), 23 + 21 + 25 + 24 = 93 öğrenme çıktısı. Sınırları: plan/program.json
Çıkmış sorular: kitap-eki/cikmis_sorular.json (2018–2026, 63 TYT + 117 AYT; soru metni yok).
"""
# --- 93 öğrenme çıktısı, kısa adlarıyla (resmî metin değil, konu adı) -----------------
CIKTI = {
 "9.1.1": "Kimya ve günlük hayat", "9.1.2": "Kimyasal maddeler ve güvenlik", "9.1.3": "Atom teorileri, atomun yapısı",
 "9.1.4": "Orbitallerin bağıl enerjileri", "9.1.5": "Elektron dizilimi", "9.1.6": "Periyodik tabloda yer bulma",
 "9.1.7": "İyon oluşumu", "9.1.8": "Periyodik özellikler",
 "9.2.1": "Metalik bağ", "9.2.2": "İyonik bağ", "9.2.3": "Kovalent bağ", "9.2.4": "Lewis nokta yapısı",
 "9.2.5": "Molekül polarlığı", "9.2.6": "Bileşiklerin adlandırılması", "9.2.7": "Moleküller arası etkileşimler",
 "9.2.8": "Katılar", "9.2.9": "Buhar basıncı", "9.2.10": "Kaynama", "9.2.11": "Viskozite",
 "9.2.12": "Adezyon ve kohezyon", "9.2.13": "Yüzey gerilimi",
 "9.3.1": "Metal nanoparçacık", "9.3.2": "Metallerin ekosistemdeki etkisi",
 "10.1.1": "Kimyasal değişimin göstergeleri", "10.1.2": "Tepkimenin oluşumu", "10.1.3": "Tepkime türleri",
 "10.1.4": "Mol kavramı", "10.1.5": "Mol, kütle, tanecik ilişkisi", "10.1.6": "Denkleştirme", "10.1.7": "Stokiyometri",
 "10.1.8": "Gazların özellikleri", "10.1.9": "Gaz yasaları", "10.1.10": "İdeal gaz", "10.1.11": "Difüzyon ve efüzyon",
 "10.2.1": "Çözünme süreci", "10.2.2": "Kim kimde çözünür", "10.2.3": "Çözünme türleri", "10.2.4": "Çözünürlük",
 "10.2.5": "Çözünürlüğe etki edenler", "10.2.6": "Çözelti türleri", "10.2.7": "Derişim", "10.2.8": "Koligatif özellikler",
 "10.3.1": "Mikro ölçekli deney, yeşil kimya", "10.3.2": "Atmosferdeki tepkimeler",
 "11.1.1": "Tepkimede enerji değişimi", "11.1.2": "Maddelerin enerji kaynağı olması", "11.1.3": "Bağ enerjileri",
 "11.1.4": "Oluşum entalpisi", "11.1.5": "Tepkimenin gerçekleşme şartları", "11.1.6": "Hızın zamanla değişimi",
 "11.1.7": "Hıza etki edenler", "11.1.8": "Hız denklemi",
 "11.2.1": "Tersinir tepkimeler", "11.2.2": "Denge süreci", "11.2.3": "Denge sabiti", "11.2.4": "Tepkime oranı",
 "11.2.5": "Dengeye etki edenler", "11.2.6": "Suyun otoiyonizasyonu", "11.2.7": "Asit ve baz teorileri",
 "11.2.8": "Asit ve bazların kuvveti", "11.2.9": "pH hesapları", "11.2.10": "Nötralleşme", "11.2.11": "Titrasyon",
 "11.2.12": "Asidik ve bazik ürün seçimi", "11.2.13": "Çözünürlük çarpımı", "11.2.14": "Tuz çözünürlüğüne etki edenler",
 "11.3.1": "Yeşil hidrojen", "11.3.2": "Nanoteknolojik ürünler", "11.3.3": "Mikroplastik ve nanoplastik",
 "12.1.1": "Redoks tepkimeleri", "12.1.2": "Metallerin aktifliği", "12.1.3": "Galvanik hücre",
 "12.1.4": "Standart hücre potansiyeli", "12.1.5": "Hücre potansiyeline etki edenler", "12.1.6": "Elektrolitik hücre",
 "12.1.7": "Madde ve elektrik ilişkisi", "12.1.8": "Elektrolizle kaplama", "12.1.9": "Korozyon",
 "12.2.1": "Sigma ve pi bağları", "12.2.2": "Hibritleşme", "12.2.3": "Molekül geometrisi", "12.2.4": "Organik formüller",
 "12.2.5": "Hidrokarbon türleri", "12.2.6": "Hidrokarbon adlandırma", "12.2.7": "Hidrokarbon izomerliği",
 "12.2.8": "Hidrokarbonların özellikleri", "12.2.9": "Fonksiyonel gruplar", "12.2.10": "Fonksiyonel grup adlandırma",
 "12.2.11": "Fonksiyonel grup izomerliği", "12.2.12": "Karbon temelli yakıtlar",
 "12.3.1": "Boyaya duyarlı güneş pili", "12.3.2": "Biyobozunur polimer", "12.3.3": "Yapay zekâ ve sürdürülebilirlik",
}
CIKTI_SAYISI = {"9.1": 8, "9.2": 13, "9.3": 2, "10.1": 11, "10.2": 8, "10.3": 2,
                "11.1": 8, "11.2": 14, "11.3": 3, "12.1": 9, "12.2": 12, "12.3": 3}   # programdaki 1.3 tabloları

# --- Üniteler ve duraklar: (durak adı, [öğrenme çıktıları]) ----------------------------
# hazir: 2 = 9 ya da 10. sınıf kitabında yeni tasarımla hazır, 1 = metni hazır (klasik tasarım), 0 = yazılacak; kaynak: o kitaptaki ünite
# yeni: konu programa yeni girdi, çıkmış sorusu olamaz; payı ders saatinden gelir (KURAL["yeni"])
TYT = [
 dict(ad="Kimya Hayattır", hazir=2, kaynak="9/01, 9/02", duraklar=[
   ("Kimya her yerde", ["9.1.1"]), ("Evdeki kimyasallar", ["9.1.1"]),
   ("Uyarı işaretleri ve etiket", ["9.1.2"]), ("Laboratuvarda güvenlik", ["9.1.2"])]),
 dict(ad="Atom ve Yapısı", hazir=2, kaynak="9/03", duraklar=[
   ("Atom fikrinin yolculuğu", ["9.1.3"]), ("p, n, e ve izotoplar", ["9.1.3"]), ("Işık ve orbitaller", ["9.1.4"]),
   ("Elektron dizilimi", ["9.1.5"]), ("Değerlik ve küresel simetri", ["9.1.5"])]),
 dict(ad="Periyodik Tablo ve Özellikler", hazir=2, kaynak="9/04, 9/05", duraklar=[
   ("Dizilimden adrese", ["9.1.6"]), ("Metal mi, yarı metal mi?", ["9.1.6"]), ("Aileler ve iyonlar", ["9.1.7"]),
   ("Atom ve iyon yarıçapı", ["9.1.8"]), ("İyonlaşma enerjisi", ["9.1.8"]), ("Elektronegatiflik", ["9.1.8"])]),
 dict(ad="Kimyasal Bağlar", hazir=1, kaynak="9/06", duraklar=[
   ("Metalik bağ", ["9.2.1"]), ("İyonik bağ", ["9.2.2"]), ("Kovalent bağ", ["9.2.3"]),
   ("Lewis yapısı", ["9.2.4"]), ("Polar mı, apolar mı?", ["9.2.5"])]),
 dict(ad="Adlandırma", hazir=1, kaynak="9/07", duraklar=[
   ("İyonik bileşikler", ["9.2.6"]), ("Kovalent bileşikler, yaygın adlar", ["9.2.6"])]),
 dict(ad="Moleküller Arası Etkileşim, Katılar", hazir=1, kaynak="9/08, 9/09", duraklar=[
   ("Etkileşim türleri", ["9.2.7"]), ("Hidrojen bağı ve kaynama", ["9.2.7"]), ("Katı türleri", ["9.2.8"])]),
 dict(ad="Sıvılar", hazir=1, kaynak="9/10", duraklar=[
   ("Buhar basıncı", ["9.2.9"]), ("Kaynama", ["9.2.10"]), ("Viskozite", ["9.2.11"]),
   ("Yüzey gerilimi, kılcallık", ["9.2.12", "9.2.13"])]),
 dict(ad="Kimyasal Değişimler", hazir=2, kaynak="10/01", duraklar=[
   ("Ne değişti?", ["10.1.1", "10.1.2"]), ("Asit-baz ve çökelme", ["10.1.3"]), ("Yanma ve redoks", ["10.1.3"])]),
 dict(ad="Mol Kavramı", hazir=2, kaynak="10/02", duraklar=[
   ("Neden mol?", ["10.1.4"]), ("Atomun kütlesi", ["10.1.4"]), ("Mol ile tanecik", ["10.1.5"]),
   ("Mol ile kütle", ["10.1.5"]), ("Karışım problemleri", ["10.1.5"])]),
 dict(ad="Denklem ve Hesap", hazir=2, kaynak="10/03", duraklar=[
   ("Denkleştirme", ["10.1.6"]), ("Denklemden hesaba", ["10.1.7"]), ("Sınırlayıcı bileşen", ["10.1.7"]),
   ("Yüzde verim", ["10.1.7"])]),
 dict(ad="Gazlar", hazir=2, kaynak="10/04", duraklar=[
   ("Gaz ve basınç", ["10.1.8"]), ("Gaz yasaları", ["10.1.9"]), ("İdeal gaz", ["10.1.10"]),
   ("Difüzyon ve efüzyon", ["10.1.11"])]),
 dict(ad="Çözünme ve Çözünürlük", hazir=2, kaynak="10/05", duraklar=[
   ("Çözünme nasıl olur?", ["10.2.1", "10.2.2"]), ("İyonlar ve iletkenlik", ["10.2.3", "10.2.6"]),
   ("Çözünürlük ve etkenleri", ["10.2.4", "10.2.5"]), ("Doygunluk ve hesaplar", ["10.2.4", "10.2.6"])]),
 dict(ad="Derişim", hazir=2, kaynak="10/06", duraklar=[
   ("Yüzde ve ppm", ["10.2.7"]), ("Litrede kaç mol?", ["10.2.7"]), ("Su ekle, karıştır", ["10.2.7"]),
   ("Tuz, buzu neden eritir?", ["10.2.8"])]),
 dict(ad="Sürdürülebilir Kimya", hazir=0, kaynak="", yeni=True, duraklar=[
   ("Metaller ve nanoparçacıklar", ["9.3.1", "9.3.2"]), ("Yeşil kimya", ["10.3.1"]), ("Atmosferdeki tepkimeler", ["10.3.2"])]),
]
# AYT 0. ünite: programda 9–10'a inen ama AYT'de yıllardır sorulan konuların kısa hatırlatması
KOPRU = [("Mol ve denklem", ["T9", "T10"]), ("Elektron dizilimi", ["T2", "T3"]), ("Gazlar", ["T11"]), ("Çözünürlük ve derişim", ["T12", "T13"])]
AYT = [
 dict(ad="Tepkimelerde Enerji", hazir=0, kaynak="", duraklar=[
   ("Isı alan, ısı veren", ["11.1.1"]), ("Yakıtların enerjisi", ["11.1.2"]), ("Bağ enerjileri", ["11.1.3"]),
   ("Oluşum entalpisi", ["11.1.4"])]),
 dict(ad="Tepkimelerde Hız", hazir=0, kaynak="", duraklar=[
   ("Çarpışma ve eşik enerjisi", ["11.1.5"]), ("Ortalama hız", ["11.1.6"]), ("Hızı ne değiştirir?", ["11.1.7"]),
   ("Hız denklemi", ["11.1.8"])]),
 dict(ad="Kimyasal Denge", hazir=0, kaynak="", duraklar=[
   ("Geri dönen tepkimeler", ["11.2.1", "11.2.2"]), ("Denge sabiti", ["11.2.3"]), ("Dengede mi?", ["11.2.4"]),
   ("Le Chatelier ilkesi", ["11.2.5"])]),
 dict(ad="Asitler ve Bazlar", hazir=0, kaynak="", duraklar=[
   ("Suyun iyonları ve pH", ["11.2.6"]), ("Asit ve baz tanımları", ["11.2.7"]), ("Kuvvetli mi, zayıf mı?", ["11.2.8"]),
   ("pH hesapları", ["11.2.9"]), ("Nötralleşme, günlük ürünler", ["11.2.10", "11.2.12"]), ("Titrasyon", ["11.2.11"])]),
 dict(ad="Çözünürlük Dengesi", hazir=0, kaynak="", duraklar=[
   ("Çözünürlük çarpımı", ["11.2.13"]), ("Ortak iyon ve sıcaklık", ["11.2.14"])]),
 dict(ad="Redoks ve Galvanik Hücre", hazir=0, kaynak="", duraklar=[
   ("Elektron alan, elektron veren", ["12.1.1"]), ("Metallerin aktifliği", ["12.1.2"]), ("Galvanik hücre", ["12.1.3"]),
   ("Hücre potansiyeli", ["12.1.4"]), ("Potansiyeli ne değiştirir?", ["12.1.5"])]),
 dict(ad="Elektroliz ve Korozyon", hazir=0, kaynak="", duraklar=[
   ("Elektrolitik hücre", ["12.1.6"]), ("Akım, süre ve madde miktarı", ["12.1.7"]), ("Kaplama ve korozyon", ["12.1.8", "12.1.9"])]),
 dict(ad="Organik Kimyaya Giriş", hazir=0, kaynak="", duraklar=[
   ("Sigma ve pi bağları", ["12.2.1"]), ("Hibritleşme", ["12.2.2"]), ("Molekül geometrisi, allotroplar", ["12.2.3"]),
   ("Organik formüller", ["12.2.4"])]),
 dict(ad="Hidrokarbonlar", hazir=0, kaynak="", duraklar=[
   ("Hidrokarbon aileleri", ["12.2.5"]), ("Alkanların adı", ["12.2.6"]), ("Alken ve alkinlerin adı", ["12.2.6"]),
   ("İzomerlik", ["12.2.7"]), ("Özellikler ve tepkimeler", ["12.2.8"])]),
 dict(ad="Fonksiyonel Gruplar", hazir=0, kaynak="", duraklar=[
   ("Grupları tanı", ["12.2.9"]), ("Alkol ve eter", ["12.2.10", "12.2.11"]), ("Aldehit ve keton", ["12.2.10", "12.2.11"]),
   ("Karboksilik asit ve ester", ["12.2.10", "12.2.11"]), ("Karbon temelli yakıtlar", ["12.2.12"])]),
 dict(ad="Sürdürülebilir Kimya", hazir=0, kaynak="", yeni=True, duraklar=[
   ("Yeşil hidrojen, güneş pili", ["11.3.1", "12.3.1"]), ("Nanoteknoloji, mikroplastik", ["11.3.2", "11.3.3"]),
   ("Biyopolimer ve yapay zekâ", ["12.3.2", "12.3.3"])]),
]

# --- 180 çıkmış soru yeni programda hangi durağa düşer? ---------------------------------
# Bizim okumamızdır, ÖSYM'nin açıklaması değildir. T = TYT kitabı, A = AYT kitabı.
# Üç sınıf: tam    = programın işlediği bilgiyle çözülür (1 sayılır)
#           kısmen = konusu bir durakta var, ama istediği bilgi ya da hesap programda işlenmiyor (½ sayılır; KISMEN)
#           yok    = konusu hiçbir durakta yok (sayılmaz)
YER = """
T18-8 T2.1  T18-9 T3.6  T18-10 T4.3 T18-11 T7.1 T18-12 yok  T18-13 T12.1 T18-14 A9.1
T19-8 T5.1  T19-9 T2.2  T19-10 T6.1 T19-11 T3.6 T19-12 A6.2 T19-13 T13.1 T19-14 T1.2
T20-8 T1.3  T20-9 T3.1  T20-10 T4.3 T20-11 T7.3 T20-12 A6.2 T20-13 T8.2  T20-14 T13.4
T21-8 T5.2  T21-9 T3.1  T21-10 T4.1 T21-11 T7.1 T21-12 T10.3 T21-13 T13.4 T21-14 A6.2
T22-8 T1.1  T22-9 T3.1  T22-10 T4.4 T22-11 T7.3 T22-12 yok  T22-13 T13.1 T22-14 A4.2
T23-8 T5.2  T23-9 T2.2  T23-10 T8.1 T23-11 T7.2 T23-12 T9.4 T23-13 T12.1 T23-14 A4.2
T24-8 T1.4  T24-9 T2.1  T24-10 T6.1 T24-11 T7.1 T24-12 T9.3 T24-13 T13.1 T24-14 A4.3
T25-8 T8.1  T25-9 T3.2  T25-10 T6.2 T25-11 T7.3 T25-12 T10.4 T25-13 T13.4 T25-14 A6.2
T26-8 T4.3  T26-9 T2.2  T26-10 T4.4 T26-11 T7.1 T26-12 T10.3 T26-13 T13.1 T26-14 A6.2
A18-15 T3.4 A18-16 T10.2 A18-17 T11.4 A18-18 T13.3 A18-19 yok A18-20 A2.4 A18-21 A4.6 A18-22 A6.5 A18-23 A6.3 A18-24 A10.1 A18-25 A9.4 A18-26 yok A18-27 A9.3
A19-15 T2.4 A19-16 T11.4 A19-17 yok A19-18 T13.4 A19-19 A1.4 A19-20 A2.2 A19-21 A4.6 A19-22 A5.2 A19-23 A7.3 A19-24 A7.2 A19-25 A8.3 A19-26 A9.2 A19-27 A9.3
A20-15 T2.4 A20-16 T2.4 A20-17 T11.2 A20-18 T13.3 A20-19 T13.4 A20-20 A1.4 A20-21 A4.6 A20-22 A2.2 A20-23 A3.1 A20-24 A6.1 A20-25 A6.3 A20-26 A6.4 A20-27 A8.1
A21-15 A6.1 A21-16 T11.3 A21-17 T12.4 A21-18 T13.2 A21-19 A1.4 A21-20 A4.6 A21-21 A2.4 A21-22 A3.4 A21-23 A6.3 A21-24 A7.2 A21-25 A8.2 A21-26 A10.2 A21-27 A9.1
A22-15 T2.4 A22-16 T11.3 A22-17 T13.4 A22-18 T13.2 A22-19 A1.4 A22-20 A2.1 A22-21 A3.2 A22-22 A5.2 A22-23 A6.5 A22-24 A6.3 A22-25 A8.4 A22-26 A10.4 A22-27 A10.3
A23-15 T2.4 A23-16 T11.4 A23-17 T11.3 A23-18 T13.2 A23-19 T13.3 A23-20 A1.4 A23-21 A2.3 A23-22 A3.4 A23-23 A4.3 A23-24 A6.4 A23-25 A6.5 A23-26 A7.2 A23-27 A8.3
A24-15 T2.4 A24-16 T11.4 A24-17 T13.4 A24-18 T13.2 A24-19 A1.4 A24-20 A2.2 A24-21 A3.2 A24-22 A4.4 A24-23 A6.5 A24-24 A7.1 A24-25 A8.3 A24-26 A9.4 A24-27 A10.4
A25-15 T2.4 A25-16 T11.2 A25-17 T13.2 A25-18 A1.4 A25-19 A2.4 A25-20 A3.4 A25-21 A5.1 A25-22 A6.4 A25-23 A7.2 A25-24 A8.3 A25-25 A8.1 A25-26 A9.2 A25-27 A10.2
A26-15 T2.4 A26-16 T11.4 A26-17 T11.3 A26-18 T13.3 A26-19 A1.4 A26-20 A2.1 A26-21 A4.4 A26-22 A3.2 A26-23 A6.4 A26-24 A8.2 A26-25 A8.4 A26-26 A9.3 A26-27 A9.5
"""

# Kısmen: soruyu çözmek için gereken, ama yeni programın işlemediği bilgi. Program metninden tek tek bakıldı (29 Aralık 2026).
KISMEN = {
 "Ön bilgi sayılan": "T19-8 T25-8 T19-9 T23-9 T26-9 T21-8 T23-8 T23-11 T23-13",   # sembol, element-bileşik, p-n-e, yaygın ad, erime-kaynama, ayırma
 "Kuantum sayıları": "A19-15 A20-15 A22-15 A23-15 A24-15 A25-15 A26-15",
 "Gaz hesabı": "A20-17 A25-16 A21-16 A22-16 A23-17 A26-17",                        # 10.1.9 ve 10.1.10: "hesaplamalara girilmez"
 "Molalite": "A21-18 A23-18 A24-18 A19-18 A20-19 A22-17",
 "Nernst eşitliği": "A18-22 A22-23 A23-25 A24-23",
 "Faraday hesabı": "A19-24 A21-24 A23-26 A25-23",                                   # 12.1.7: "matematiksel hesaplamalar yapmadan"
 "Amfoter ve soy metal": "T20-12 T21-14 T25-14 T26-14",
 "Yüzde derişim": "T22-13 T24-13 T26-13",
 "Kp, denge sabitlerini birleştirme": "A22-21 A24-21 A26-22",
 "Öteki": "T18-8 T24-8 A21-15 A22-25 A26-25 A18-25 T19-14 A22-27",                  # temel kanunlar, cam malzeme, yükseltgenme basamağı, yanma verisi, anorganik, optik izomer, polimer, Tollens
}

# --- Kurallar: hepsi tek yerde, değişince bütün sayılar değişir -------------------------
KURAL = dict(
  seviye={"TYT": (4, 5, 3), "AYT": (3, 4, 3)},     # durak testinde Çırak, Kalfa, Usta; test bu sırayla dizilir
  # Durak testinde kaç öncüllü (I, II, III), kaç işlemli soru: durağın programdaki hesap durumuna göre (program.json "hesap").
  # Kitabın ortalaması sınavın kendi oranına yakın kalır (TYT 63 soruda 23 öncüllü, 13 işlemli; AYT 117 soruda 32 ve 58); plan.py --denetle ölçer
  oncullu={"TYT": {"var": 3, "temel": 4, "nitel": 5, "yasak": 5, "-": 5}, "AYT": {"var": 2, "temel": 3, "nitel": 3, "yasak": 3, "-": 4}},
  islemli={"TYT": {"var": 8, "temel": 5, "nitel": 2, "yasak": 2, "-": 0}, "AYT": {"var": 8, "temel": 6, "nitel": 4, "yasak": 4, "-": 2}},
  sapma=1,                                          # yazılan testte hedeften en çok bu kadar az ya da çok
  kismen=.5,             # "kısmen" sınıfındaki soru yarım sayılır
  cift_kanat=4,          # dokuz yılda bu kadar ve üstü soru: durak 4 sayfa (iki kanat), altı 2 sayfa
  test_esik=(3, 6),      # 3'ten az: 1 test, 3 ve üstü: 2 test, 6 ve üstü: 3 test
  yeni=dict(sayfa=4, test=2),   # sürdürülebilirlik: ders saatinin 58/412'si (yedide bir), ama hiç soru çıkmadı
  forma=16,
  # on=9: ilk ünite 10. sayfada, yani solda başlar (çift sayfa soldadır); kanatlar ancak böyle karşı karşıya gelir
  konu=dict(acilis=2, son={"TYT": 6, "AYT": 8}, on=9, arka={"TYT": 14, "AYT": 16},
            kopru=dict(acilis=2, son=2), talim=8, mini={"TYT": 7, "AYT": 13}),
  soru=dict(acilis=2, durak_testi={"TYT": 12, "AYT": 10}, baglam=8, sarmal={"TYT": 12, "AYT": 10}, sayfa_test=2,
            # sarmal: bu ünite / önceki / daha eski. TYT 1. ünite 12+0+0, 2. ünite 8+4+0. AYT ilk iki ünitede eksik kalan soru köprüden
            sarmal_dagilim={"TYT": (6, 4, 2), "AYT": (5, 3, 2)},
            deneme={"TYT": (10, 7, 1), "AYT": (8, 13, 2)}, on=9, anahtar=2,
            cozum_sayfada={"TYT": 30, "AYT": 24},      # ölçüldü: 8,8 punto, 3 sütun; örnekle 36 ve 34, gerçek TYT çözümleriyle (20 soru) 33 sığdı; pay bırakıldı
            usta={"TYT": 3, "AYT": 3}),                # her durak testinin son 3 sorusu kısa bağlamlı
  sure={"TYT": 165 / 120, "AYT": 180 / 80},      # dakika / soru, 2026-YKS kılavuzu
)
