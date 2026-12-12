---
description: Bir kitabın Geniş Özetini Word (.docx), PDF ve TXT olarak üretir
argument-hint: <kitap dosyasının yolu>
---

# Kitap Geniş Özeti — Word, PDF ve TXT

Kaynak: $ARGUMENTS

Kullanıcının komutu (orijinal hâliyle):

> Geniş özet
>
> Kitabın özetini pdf, word ve txt bu üç formatta üret ve bu komutu Md dosyasına kaydet

## Yapılacaklar

1. `genis-ozet-aciklamali-metin` skill'ini çağır ve onun kilitli **Geniş Özet** formatını uygula
   (yalnızca Geniş Özet istendiği için Açıklamalı Tam Metin adımları atlanır).
2. Kaynağı `is/kaynak_ham.txt` olarak kopyala, temizle (sayfa başlıkları, sayfa numaraları,
   satır sonu tireleri) ve `is/kaynak_temiz.txt` olarak kaydet; uzun kitabı bölüm bölüm `is/bol/` altına böl.
3. Her bölüm için `is/icerik/ozet_NN.txt` yaz (H1/H2/INTRO/B1/B2, KURAN/HADIS/KAVRAM/SOZ kutuları, TABLE);
   âyetlerin Arapçası api.quran.com'dan, hadislerin Arapçası Şâmile aracından alınır, ezberden yazılmaz.
4. Her bölümden sonra `check.py is/kaynak_temiz.txt is/icerik` ile denetle; ilerlemeyi `is/ilerleme.md`'ye yaz.
5. Derle ve üç formatta teslim et:
   - **Word**: `build.js is/icerik is/cikti ozet`
   - **PDF**: `to_pdf.py is/cikti/*.docx --outdir is/pdf`
   - **TXT**: içerik satırlarını düz metne çevir (`is/cikti/*.txt`)
6. Üç dosyayı kullanıcıya gönder; sayfa sayıları ve sayımları kısaca bildir.
