# Proje talimatları

## İki model ile çalışma: Opus + Sonnet

Bu depoda ana oturum **Opus** ile çalışır. Kullanıcı, basit işlerin **Sonnet**'e, karmaşık işlerin Opus'a gitmesini istiyor. Bu talimat kullanıcının açık isteğidir: uygun görevlerde yardımcı ajan başlatmak için ayrıca izin sormaya gerek yok.

**Sonnet'e ver** (`sonnet-yardimci` ajanı, `.claude/agents/sonnet-yardimci.md`):
- Dosya/klasör tarama, bir şeyin nerede olduğunu bulma
- Uzun dosya veya belgeleri özetleme, bilgi toplama
- Kısa metin, taslak, README bölümü, çeviri
- Biçim düzeltme, yeniden adlandırma, tekrarlı ve mekanik kod değişiklikleri
- Birbirinden bağımsız, iyi tanımlanmış küçük alt görevler

**Opus'ta kalsın** (ana oturum):
- Planlama, mimari ve tasarım kararları
- Zor hata ayıklama, birden çok dosyayı etkileyen riskli değişiklikler
- Belirsiz istekleri yorumlama, kullanıcıyla netleştirme
- Sonnet'in çıktısını kontrol etme, birleştirme, son düzeltme
- Commit ve push

**Kurallar:**
- Tek bir komut veya tek bir dosya okumayla bitecek işler için ajan başlatma; doğrudan yap (ajan başlatmak bunlardan daha pahalıdır).
- Sonnet'e görev verirken bağlamı açıkça yaz: hangi dosyalar, ne isteniyor, çıktının biçimi ne.
- Sonnet'in sonucunu kullanıcıya sunmadan önce kontrol et.
- Kullanıcıya hangi kısmı Sonnet'e verdiğini kısaca söyle.
- Kullanıcıyla Türkçe yazış.
