# AOL Captcha Solver (Eğitim Amaçlı)

Bu proje, Açık Öğretim Lisesi (AOL) giriş sayfasındaki Captcha görsellerini otomatik olarak çözmek için geliştirilmiş **eğitim amaçlı** bir otomasyon botudur.

### Önemli Uyarı (Disclaimer)

**Bu proje sadece teknik öğrenme (Python, AI, Otomasyon) amacıyla geliştirilmiştir.** Hizmet şartlarını ihlal edebileceği için gerçek bir sistem üzerinde kullanılması risk taşır. Yasal sorumluluk tamamen kullanıcıya aittir.

### Nasıl Çalışır?

1.  `requests` kütüphanesi ile giriş sayfasından Captcha görseli indirilir.
2.  Görsel `base64` formatına çevrilir.
3.  OpenAI uyumlu (Proxy üzerinden) API kullanılarak Claude AI modeline görsel gönderilir.
4.  AI'dan gelen rakamlar alınır ve otomasyon devam ettirilir.
