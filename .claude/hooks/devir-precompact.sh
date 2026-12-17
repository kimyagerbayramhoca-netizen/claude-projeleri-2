#!/usr/bin/env bash
# DEVİR MODU — PreCompact
# Sıkıştırma (bağlam sıfırlama) başlamadan önce çalışır. Düz metin çıktısı,
# sıkıştırma özetine ek talimat olarak verilir: özet bir "devir belgesi" olur.
cat <<'TXT'
DEVİR MODU: Bu özeti, işi sıfırdan devralacak bir oturum için eksiksiz bir DEVİR BELGESİ olarak Türkçe yaz. Şu başlıkları kullan:
## 1. Amaç — kullanıcının asıl isteği ve başarı ölçütü
## 2. Yapılanlar — tamamlanan işler (dosya yolları, commit'ler, komutlar)
## 3. Şu anki durum — tam olarak nerede kalındı, yarım kalan adım
## 4. Sıradaki adımlar — numaralı, uygulanabilir yapılacaklar listesi
## 5. Kararlar ve gerekçeleri — seçilen yaklaşımlar, reddedilen alternatifler
## 6. Önemli bağlam — dosya yolları, fonksiyon adları, hatalar ve çözümleri, kullanıcı tercihleri/kısıtları
## 7. Açık sorular — kullanıcıya sorulması gerekenler
Kısa ama eksiksiz ol; bağlamı hiç görmemiş biri yalnızca bu belgeyle işe devam edebilmeli.
TXT
