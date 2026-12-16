"""
Kraliçenin Renkleri (@kraliceninrenkleri) canlı denetim verileri (15 Aralık 2026),
80 videonun analizi, 10 mevcut uzun video + 3 yemek Shorts'u için
YouTube Studio'ya birebir kopyala-yapıştır yenileme paketi ve vitrin temizlik rehberi.
"""

from typing import Dict, Any, List

CHANNEL_PROFILE: Dict[str, Any] = {
    "title": "Kraliçenin Renkleri",
    "handle": "@kraliceninrenkleri",
    "url": "https://www.youtube.com/@kraliceninrenkleri",
    "instagram": "https://www.instagram.com/kraliceninrenkleri",
    "persona": "Gastrobiyolog",
    "subscribers": 914,
    "target_subscribers": 1000,
    "remaining_for_monetization_milestone": 86,
    "total_videos": 80,
    "long_videos_count": 44,
    "shorts_count": 36,
    "total_views": 227892,
    "views_15d_gain": 1417,
    "playlists_count": 27,
    "joined_date": "14 Haziran 2020",
    "country": "Türkiye",
    "bio": (
        "Gastrobiyolog... Kanalımda sizlerle daha çok yemek içerikleri paylaşmakla birlikte "
        "yemek, yeme-içme, gezi ve tabii olmazsa olmazım Mülayim... Yemek videolarımın içeriklerini "
        "mümkün olduğunca basit, herkesin yapabileceği ve ulaşabileceği ürünlerden oluşturmak istiyorum. "
        "Evinde yemek yapmayan kalmayacak diyorum :))"
    ),
    "top_pillars": [
        {
            "name": "Sebze Ayıklama & Kışlık Dondurucu Hazırlığı",
            "share_percent": 58,
            "avg_views": 32400,
            "badge": "Arama Mıknatısı (Evergreen)",
            "insight": "Büyük ve küçük dolmalık enginar temizleme videoları tek başına 127.000+ izlenme getirdi. İzleyici 'Nasıl ayıklanır, kararmadan nasıl saklanır?' sorularında Gastrobiyolog uzmanlığına güveniyor."
        },
        {
            "name": "Pirinç & Tane Tane Pilav Teknikleri",
            "share_percent": 19,
            "avg_views": 11600,
            "badge": "Temel Mutfak Rehberi",
            "insight": "Tosya Sarıkılçık pirinci (21.3B — 3 hafta önce bile yeni yorum aldı!), Pirinç Türlerini Tanıyalım (10B) ve 8 Dakikada Düdüklüde Pilav (3.4B) videoları teknik anlatımın çok sevildiğini kanıtlıyor."
        },
        {
            "name": "Sakatat, Et & Yöresel Lezzetler",
            "share_percent": 16,
            "avg_views": 6300,
            "badge": "Yüksek Etkileşim & Sadık Kitle",
            "insight": "İç Pilavlı Ciğer/Gömlek Sarma (21.1B), Pirpirim Aşı (3.3B), Et Kavurma (2.8B), Sakatat Kavurma (2.8B) ve Dar Hane Çorbası (1.6B) rakiplerin az girdiği ama araması yüksek niş konular."
        },
        {
            "name": "Shorts & Mutfak Püf Noktaları (Mülayim & Günlük Kesitler)",
            "share_percent": 7,
            "avg_views": 780,
            "badge": "Hızlı Abone Kazanım Motoru",
            "insight": "Mevcut 36 Shorts videosunun çoğunda sadece #etiket başlığı var ve açıklamaları boş. Yemek Shorts'larını arama odaklı başlıklarla güncelleyip uzun videolara 'İlgili Video' bağladığımızda kalan 86 abone hızla tamamlanır."
        }
    ]
}

TOP_VIDEOS: List[Dict[str, Any]] = [
    {
        "id": "StDXPcAQkF0",
        "title": "Büyük Dolmalık Enginar Nasıl Ayıklanır/Temizlenir",
        "type": "Uzun Video",
        "views": 90805,
        "duration": "21:00",
        "uploaded": "26 Haz 2022",
        "category": "Sebze Ayıklama & Hazırlık",
        "status": "Kanal Şampiyonu",
        "shorts_opportunity": "Bu videodan 45 sn'lik 'Enginarı Karartmadan Ayıklamanın 3 Altın Kuralı' Shorts çıkarıp İlgili Video olarak bağlayın."
    },
    {
        "id": "MLjxeOjuAaQ",
        "title": "Küçük Dolmalık Enginar nasıl temizlenir/ayıklanır-Tam Mevsimiyken Alın -Kışa Hazırlık",
        "type": "Uzun Video",
        "views": 36200,
        "duration": "19:15",
        "uploaded": "4 yıl önce",
        "category": "Kışlık Hazırlık",
        "status": "Yüksek Arama Trafiği",
        "shorts_opportunity": "Kışlık enginar buzluğa limonlu mu çiğ mi atılır? 30 sn Gastrobiyolog cevabı."
    },
    {
        "id": "mSVKbKxLlIA",
        "title": "Tosya Sarıkılçık Pirinci ile Kavurma Pilav nasıl Tane Tane yapılır, tüm ayrıntılarıyla...",
        "type": "Uzun Video",
        "views": 21343,
        "duration": "11:04",
        "uploaded": "2 Nis 2022",
        "category": "Pilav & Pirinç",
        "status": "Evergreen Klasik",
        "shorts_opportunity": "Pilavın lapa olmaması için ılık tuzlu suda 20 dk ıslatma ve kavurma sırrı (40 sn Shorts)."
    },
    {
        "id": "3UVa-sbOXwA",
        "title": "İç Pilavlı Ciğer Sarma / Gömlek Sarma / Çöz Sarma",
        "type": "Uzun Video",
        "views": 21174,
        "duration": "11:29",
        "uploaded": "16 Haz 2023",
        "category": "Sakatat & Yöresel",
        "status": "Yüksek İzlenme Süresi",
        "shorts_opportunity": "Gömlek yağı dağılmadan ciğer sarma nasıl sarılır? Yakın çekim 35 sn kesit."
    },
    {
        "id": "axqJCFiFON4",
        "title": "Pirinç Türlerini Tanıyalım",
        "type": "Uzun Video",
        "views": 10200,
        "duration": "10:27",
        "uploaded": "4 yıl önce",
        "category": "Gastrobiyolog Rehberi",
        "status": "Eğitici Otorite",
        "shorts_opportunity": "Hangi yemeğe hangi pirinç? Baldo vs Osmancık vs Tosya Sarıkılçık (45 sn tablo)."
    },
    {
        "id": "fpbbJ20BMG4",
        "title": "8 dakikada Baldo Pirincinden Düdüklüde Pilav",
        "type": "Uzun Video",
        "views": 3400,
        "duration": "06:45",
        "uploaded": "4 yıl önce",
        "category": "Pratik Teknik",
        "status": "Yüksek Potansiyel",
        "shorts_opportunity": "Düdüklüde 8 dakikada tane tane pilav ölçüsü (bire bir su oranı)."
    },
    {
        "id": "ih_hECOxMs0",
        "title": "Pirpirim Aşı",
        "type": "Uzun Video",
        "views": 3310,
        "duration": "09:48",
        "uploaded": "3 yıl önce",
        "category": "Yöresel Lezzetler",
        "status": "Organik Arama",
        "shorts_opportunity": "Semizotunun (Pirpirim) Anadolu usulü en doyurucu hali."
    },
    {
        "id": "Mny1SZLkqzA",
        "title": "Et Kavurma/ Kurban Kavurma",
        "type": "Uzun Video",
        "views": 2840,
        "duration": "09:09",
        "uploaded": "4 yıl önce",
        "category": "Et & Sakatat",
        "status": "Mevsimsel Zirve",
        "shorts_opportunity": "Lokum gibi yumuşacık kavurmanın sırrı: Tuz ne zaman atılır?"
    },
    {
        "id": "W9HL8tjShB8",
        "title": "Sakatat Kavurma / Ciğer-Dalak-Yürek",
        "type": "Uzun Video",
        "views": 2800,
        "duration": "07:28",
        "uploaded": "3 yıl önce",
        "category": "Et & Sakatat",
        "status": "Son Yüklenen Uzun Video",
        "shorts_opportunity": "Ciğerin sertleşmemesi ve kokmaması için zar soyma ve pişirme sırası."
    },
    {
        "id": "4Rrtf8lvjUM",
        "title": "Mevsiminde Her Sene Mutlaka Yaparım Sultani /Yaprak Bezelye (nasıl ayıklanır, nasıl pişirilir ?)",
        "type": "Uzun Video",
        "views": 1820,
        "duration": "13:49",
        "uploaded": "4 yıl önce",
        "category": "Sebze Ayıklama & Hazırlık",
        "status": "Niş Arama",
        "shorts_opportunity": "Yaprak bezelyenin kılçığı tek harekette nasıl alınır?"
    }
]

# ==============================================================================
# GERÇEK YOUTUBE LİNKLERİYLE 10 UZUN VİDEO + 3 SHORTS KOPYALA-YAPIŞTIR PAKETİ
# ==============================================================================
EXISTING_VIDEO_UPGRADE_PACK: List[Dict[str, Any]] = [
    {
        "video_id": "StDXPcAQkF0",
        "type": "Uzun Video",
        "priority": "1. ÖNCELİK (90.8B İzlenme — Trafik Motoru)",
        "current_views": "90.805",
        "duration": "21:00",
        "current_title": "Büyük Dolmalık Enginar Nasıl Ayıklanır/Temizlenir",
        "studio_edit_url": "https://studio.youtube.com/video/StDXPcAQkF0/edit",
        "youtube_url": "https://youtu.be/StDXPcAQkF0",
        "issues": [
            "Açıklamada 'Ege Usulü Enginar Dolma' videosundan bahsediliyor ama LİNK YOK! Bu yüzden diğer enginar tarifleriniz sadece 316 - 1.4B izlenmede kalmış.",
            "21 dakikalık rehberde Bölüm/Zaman Damgası (Chapters) yok; yorumlarda izleyiciler uzunluktan şikayet ediyor.",
            "Kapak fotoğrafı düz kare, üzerinde okunaklı başlık yok. Sabit yorumda kanal linki yerine izleyici yorumu duruyor."
        ],
        "recommended_title": "Büyük Dolmalık Enginar Nasıl Ayıklanır & Temizlenir? (Karartmadan Adım Adım Tam Rehber)",
        "recommended_description": (
            "Büyük dolmalık enginar nasıl ayıklanır, yaprakları kopmadan ve kararmadan içi nasıl oyulur? "
            "Bir Gastrobiyolog gözüyle adım adım büyük dolmalık enginar temizleme tekniğini bu videoda tüm detaylarıyla gösteriyorum.\n\n"
            "🍽️ BU VİDEODAKİ ENGİNARLARLA YAPTIĞIM TARİFLER (Mutlaka İzleyin!):\n"
            "👉 Ege / İzmir Usulü Enginar Dolma Tarifi: https://youtu.be/JjIP4pys9vw\n"
            "👉 Kararmayan Zeytinyağlı Çanak Enginar Tarifi: https://youtu.be/BhPhl8C2vlY\n"
            "👉 Etli Enginar ve Kırmızı Biber Dolması: https://youtu.be/AE75VGBsyz0\n"
            "👉 Küçük Dolmalık Enginar Temizleme & Kışa Hazırlık: https://youtu.be/MLjxeOjuAaQ\n\n"
            "🧰 GEREKLİ MALZEMELER:\n"
            "• Büyük dolmalık enginar\n"
            "• Limonlu su (kararmayı önlemek için)\n"
            "• Keskin bıçak ve oyma kaşığı\n\n"
            "⏱️ VİDEO BÖLÜMLERİ (YouTube Studio'da saniyeleri kontrol edip kaydedin):\n"
            "00:00 Giriş ve Dolmalık Enginar Seçimi\n"
            "02:30 Dış Kart Yaprakların Temizlenmesi\n"
            "07:00 Sap Kısmının Kesilmesi ve Düzeltilmesi\n"
            "11:30 Enginarın İç Tüylerinin (Kılçığının) Oyulması\n"
            "17:30 Kararmadan Limonlu Suda Bekletme ve Dolmaya Hazırlık\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olmak İçin: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "📸 Instagram: https://www.instagram.com/kraliceninrenkleri\n\n"
            "#enginar #enginarnasılayıklanır #dolmalıkenginar #enginartemizleme #kraliceninrenkleri #gastrobiyolog"
        ),
        "recommended_pinned_comment": (
            "🌿 90 binden fazla izlenme ve güzel yorumlarınız için çok teşekkür ederim! ❤️\n"
            "Bu videoda temizlediğimiz enginarlarla yaptığım tariflere buradan hemen ulaşabilirsiniz:\n"
            "👉 Ege / İzmir Usulü Enginar Dolma (Midye Dolma Lezzetinde!): https://youtu.be/JjIP4pys9vw\n"
            "👉 Zeytinyağlı Çanak Enginar Tarifi: https://youtu.be/BhPhl8C2vlY\n"
            "👉 Küçük Enginar Kışlık Hazırlık: https://youtu.be/MLjxeOjuAaQ\n"
            "Ailemizin 1.000 aboneye ulaşması için kanalıma ücretsiz abone olmayı unutmayın! 👑"
        ),
        "end_screen_tip": "Bitiş Ekranına (Son 20 sn): 1) Ege Usulü Enginar Dolma (JjIP4pys9vw) + 2) Zeytinyağlı Çanak Enginar (BhPhl8C2vlY) + Abone Ol butonunu ekleyin.",
        "thumbnail_config": {
            "dish_ribbon": "DOLMALIK ENGİNAR TEMİZLEME",
            "main_badge": "KARARMADAN OYMA!",
            "sub_badge": "🔬 ADIM ADIM TAM REHBER",
            "color_theme": "emerald_gold"
        }
    },
    {
        "video_id": "MLjxeOjuAaQ",
        "type": "Uzun Video",
        "priority": "2. ÖNCELİK (36.2B İzlenme — Kışlık Arama Zirvesi)",
        "current_views": "36.200",
        "duration": "19:15",
        "current_title": "Küçük Dolmalık Enginar nasıl temizlenir/ayıklanır-Tam Mevsimiyken Alın -Kışa Hazırlık",
        "studio_edit_url": "https://studio.youtube.com/video/MLjxeOjuAaQ/edit",
        "youtube_url": "https://youtu.be/MLjxeOjuAaQ",
        "issues": [
            "Başlık çok uzun ve küçük harf/tire kullanımı zayıf; mobilde son kısmı kesiliyor.",
            "19:15 dakikalık videoda bölüm zaman damgası ve diğer enginar/kışlık hazırlık videolarına link yok.",
            "Kapak fotoğrafı sade ham kare, tıklanma oranını artıracak net manşet yok."
        ],
        "recommended_title": "Küçük Dolmalık Enginar Nasıl Temizlenir? (Kararmadan Buzluk & Kışlık Hazırlık Sırrı)",
        "recommended_description": (
            "Küçük dolmalık enginar nasıl ayıklanır, kararmadan derin dondurucuya / kışa nasıl hazırlanır ve enginar yapraklarından şifalı enginar çayı nasıl yapılır? "
            "Mevsimi geçmeden küçük enginarları sıfır ziyanla temizleme ve saklama püf noktaları bu videoda!\n\n"
            "🔬 GASTROBİYOLOG NOTU: Enginar sebze midir yoksa meyve midir tartışması hep sürer ama aslında yenilebilir bir çiçek tomurcuğudur!\n\n"
            "🍽️ DİĞER ENGİNAR & KIŞLIK HAZIRLIK REHBERLERİM:\n"
            "👉 Büyük Dolmalık Enginar Nasıl Ayıklanır (90B+ İzlenme): https://youtu.be/StDXPcAQkF0\n"
            "👉 Ege / İzmir Usulü Enginar Dolma Tarifi: https://youtu.be/JjIP4pys9vw\n"
            "👉 Zeytinyağlı Çanak Enginar Tarifi: https://youtu.be/BhPhl8C2vlY\n"
            "👉 Etli Enginar ve Kırmızı Biber Dolması: https://youtu.be/AE75VGBsyz0\n"
            "👉 Pırasa Ayıklama ve Derin Dondurucu Hazırlığı: https://youtu.be/YXLYIEwSBoU\n\n"
            "⏱️ VİDEO BÖLÜMLERİ:\n"
            "00:00 Küçük Dolmalık Enginar Seçimi ve Ön Hazırlık\n"
            "03:00 Dış Yaprakların Temizlenmesi (Enginar Çayı İçin Ayırma)\n"
            "08:30 İç Kısmın Oyulması ve Kararmayı Önleme\n"
            "14:30 Kışlık / Derin Dondurucu İçin Paketleme\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "📸 Instagram: https://www.instagram.com/kraliceninrenkleri\n\n"
            "#kışlıkhazırlık #küçükenginar #enginarnasıltemizlenir #enginarçayı #buzlukhazırlığı #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "❄️ Enginarları kışa bu yöntemle hazırlayanlar sonuçtan çok memnun kalıyor! "
            "Büyük dolmalık enginar temizleme rehberim (90B+ izlenme) 👉 https://youtu.be/StDXPcAQkF0\n"
            "Ege usulü enginar dolma tarifim 👉 https://youtu.be/JjIP4pys9vw\n"
            "Sorularınızı aşağıya yazabilirsiniz, kanalıma abone olmayı unutmayın! ❤️"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) Büyük Dolmalık Enginar (StDXPcAQkF0) + 2) Pırasa Dondurucu Hazırlığı (YXLYIEwSBoU).",
        "thumbnail_config": {
            "dish_ribbon": "KÜÇÜK ENGİNAR KIŞLIK HAZIRLIK",
            "main_badge": "BUZLUKTA KARARMAZ!",
            "sub_badge": "❄️ KIŞA HAZIRLIK SIRRI",
            "color_theme": "emerald_gold"
        }
    },
    {
        "video_id": "mSVKbKxLlIA",
        "type": "Uzun Video",
        "priority": "3. ÖNCELİK (21.3B İzlenme — Hâlâ Yeni Yorum Alıyor!)",
        "current_views": "21.343",
        "duration": "11:04",
        "current_title": "Tosya Sarıkılçık Pirinci ile Kavurma Pilav nasıl Tane Tane yapılır, tüm ayrıntılarıyla...",
        "studio_edit_url": "https://studio.youtube.com/video/mSVKbKxLlIA/edit",
        "youtube_url": "https://youtu.be/mSVKbKxLlIA",
        "issues": [
            "3 hafta önce bile yeni yorum gelmiş ama videoda HİÇ SABİT YORUM YOK ve abone ol çağrısı yok.",
            "Açıklamada 'Pirinç Türlerini Tanıyalım' (10B) ve '8 Dakikada Düdüklüde Pilav' (3.4B) videolarına link yok.",
            "Kapak fotoğrafında hiç yazı yok; 'TANE TANE SIRRI' yazılı yeni kapakla arama tıklanması fırlar."
        ],
        "recommended_title": "Tosya Sarıkılçık Pirinci ile Tane Tane Pilav Nasıl Yapılır? (Asla Lapa Olmayan Tam Ölçü)",
        "recommended_description": (
            "Ata tohumu Tosya Sarıkılçık pirinci ile tane tane, parlak ve lokum gibi kavurma pilav nasıl yapılır? "
            "Ilık tuzlu suda 20 dakika ıslatma süresi, bire bir buçuk su ölçüsü ve tüm Gastrobiyolog püf noktaları bu videoda!\n\n"
            "📋 MALZEMELER:\n"
            "• 2 su bardağı Tosya Sarıkılçık pirinci (ılık ve tuzlu suda 20 dk bekletilmiş)\n"
            "• 3 su bardağı sıcak su (1'e 1.5 ölçü)\n"
            "• Sıvı yağ + tereyağı\n"
            "• Kaya tuzu\n\n"
            "🍚 DİĞER PİLAV & PİRİNÇ REHBERLERİM:\n"
            "👉 Pirinç Türlerini Tanıyalım (Hangi Yemeğe Hangi Pirinç?): https://youtu.be/axqJCFiFON4\n"
            "👉 8 Dakikada Baldo Pirincinden Düdüklüde Tane Tane Pilav: https://youtu.be/fpbbJ20BMG4\n"
            "👉 İç Pilavlı Ciğer Sarma / Gömlek Sarma: https://youtu.be/3UVa-sbOXwA\n\n"
            "⏱️ VİDEO BÖLÜMLERİ:\n"
            "00:00 Tosya Sarıkılçık Pirincinin Özelliği ve Islatma\n"
            "02:45 Pirinci Kırmadan Kavurma Tekniği\n"
            "06:15 Sıcak Su Ölçüsü ve Pişirme\n"
            "09:00 Demlendirme ve Tane Tane Kıvam Testi\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#tosyapirinci #sarıkılçıkpirinci #tanetanepilav #pirinçpilavı #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🍚 Ata tohumu Tosya Sarıkılçık pirincini deneyen herkesin pilavı bu ölçüyle tane tane oluyor! "
            "Hangi yemeğe hangi pirinç gider merak ediyorsanız 'Pirinç Türlerini Tanıyalım' videoma mutlaka göz atın 👉 https://youtu.be/axqJCFiFON4\n"
            "8 Dakikada Düdüklüde Pilav tarifim 👉 https://youtu.be/fpbbJ20BMG4\n"
            "Siz pilav yaparken hangi pirinci tercih ediyorsunuz? Yorumlara yazın, kanalıma abone olmayı unutmayın! ❤️"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) Pirinç Türlerini Tanıyalım (axqJCFiFON4) + 2) 8 Dakikada Düdüklüde Pilav (fpbbJ20BMG4).",
        "thumbnail_config": {
            "dish_ribbon": "TOSYA SARIKILÇIK PİLAVI",
            "main_badge": "TANE TANE SIRRI!",
            "sub_badge": "🍚 ASLA LAPA OLMUYOR",
            "color_theme": "emerald_gold"
        }
    },
    {
        "video_id": "3UVa-sbOXwA",
        "type": "Uzun Video",
        "priority": "4. ÖNCELİK (21.1B İzlenme — Çok Sevilen Yöresel Tarif)",
        "current_views": "21.174",
        "duration": "11:29",
        "current_title": "İç Pilavlı Ciğer Sarma / Gömlek Sarma / Çöz Sarma",
        "studio_edit_url": "https://studio.youtube.com/video/3UVa-sbOXwA/edit",
        "youtube_url": "https://youtu.be/3UVa-sbOXwA",
        "issues": [
            "Sabit yorum yok, abone ol bağlantısı yok, diğer sakatat/et videolarına (Et Kavurma, Sakatat Kavurma) link verilmemiş.",
            "Açıklamada fırın derecesi, pişirme süresi özeti ve bölüm zaman damgaları eksik.",
            "Kapak görselinde yazı yok; 'GÖMLEK YAĞI DAĞILMADAN!' vurgusu tıklanmayı ciddi artırır."
        ],
        "recommended_title": "İç Pilavlı Ciğer Sarma Tarifi (Gömlek / Çöz Sarma — Kuzu Gömleği Dağılmadan Tam Ölçü!)",
        "recommended_description": (
            "Bayram ve özel davet sofralarının şahı İç Pilavlı Ciğer Sarma (Gömlek Sarma / Çöz Sarma) nasıl yapılır? "
            "Kuzu gömleğini yırtmadan hazırlama, mis kokulu baharatlı iç pilavı ve nar gibi kızaran fırın kıvamının tüm püf noktaları bu videoda!\n\n"
            "🍖 DİĞER ET & SAKATAT TARİFLERİM:\n"
            "👉 Sakatat Kavurma (Ciğer-Dalak-Yürek): https://youtu.be/W9HL8tjShB8\n"
            "👉 Lokum Gibi Et / Kurban Kavurma: https://youtu.be/Mny1SZLkqzA\n"
            "👉 Efsane Kuzu Etli Elbasan Tava: https://youtu.be/RpZgelewkLc\n"
            "👉 Tane Tane Kavurma Pilav Sırrı: https://youtu.be/mSVKbKxLlIA\n\n"
            "⏱️ VİDEO BÖLÜMLERİ:\n"
            "00:00 Malzemeler ve Kuzu Gömleği Hazırlığı\n"
            "02:30 Baharatlı Ciğerli İç Pilav Yapımı\n"
            "06:30 Gömlek Yağına Yırtmadan Sarma Tekniği\n"
            "09:30 Fırınlama ve Nar Gibi Final Sunumu\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#ciğersarma #gömleksarma #çözsarma #kuzuciğeri #sakatattarifleri #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🍖 Deneyip 'müthiş oldu' yazan herkese afiyet şifa olsun! ❤️ "
            "Sakatat sevenler için diğer iki tarifimi de buraya bırakıyorum:\n"
            "👉 Sakatat Kavurma (Ciğer-Dalak-Yürek): https://youtu.be/W9HL8tjShB8\n"
            "👉 Lokum Gibi Et Kavurma: https://youtu.be/Mny1SZLkqzA\n"
            "Yeni tarifler için kanalıma ücretsiz abone olmayı unutmayın! 👑"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) Sakatat Kavurma (W9HL8tjShB8) + 2) Et Kavurma (Mny1SZLkqzA).",
        "thumbnail_config": {
            "dish_ribbon": "İÇ PİLAVLI CİĞER SARMA",
            "main_badge": "NAR GİBİ GÖMLEK SARMA!",
            "sub_badge": "🔥 YIRTILMADAN TAM ÖLÇÜ",
            "color_theme": "crimson_gold"
        }
    },
    {
        "video_id": "axqJCFiFON4",
        "type": "Uzun Video",
        "priority": "5. ÖNCELİK (10.2B İzlenme — Gastrobiyolog Otorite Videosu)",
        "current_views": "10.200",
        "duration": "10:27",
        "current_title": "Pirinç Türlerini Tanıyalım",
        "studio_edit_url": "https://studio.youtube.com/video/axqJCFiFON4/edit",
        "youtube_url": "https://youtu.be/axqJCFiFON4",
        "issues": [
            "Başlık çok kısa ('Pirinç Türlerini Tanıyalım'); kullanıcılar 'Hangi pilava hangi pirinç' diye arıyor.",
            "21B izlenen Tosya Pilavı ve 3.4B izlenen Düdüklüde Pilav videolarına köprü kurulmamış.",
            "Kapakta metin yok."
        ],
        "recommended_title": "Pirinç Türlerini Tanıyalım: Hangi Yemeğe Hangi Pirinç? (Baldo, Osmancık, Tosya, Basmati)",
        "recommended_description": (
            "Pilavınız neden lapa oluyor? Hangi yemeğe, dolmaya ve pilava hangi pirinç kullanılır? "
            "Bir Gastrobiyolog olarak Baldo, Osmancık, Tosya Sarıkılçık, Yasemin ve Basmati pirinçlerinin nişasta farklarını ve su çekme oranlarını anlatıyorum.\n\n"
            "🍚 BU REHBERDEN SONRA MUTLAKA İZLEYİN:\n"
            "👉 Tosya Sarıkılçık Pirinci ile Tane Tane Pilav (21B+ İzlenme): https://youtu.be/mSVKbKxLlIA\n"
            "👉 8 Dakikada Baldo Pirincinden Düdüklüde Pilav: https://youtu.be/fpbbJ20BMG4\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#pirinçtürleri #hangipirinç #baldopirinç #gastrobiyolog #mutfakbilgileri #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🔬 Pirinç seçimini çözdüyseniz şimdi uygulama zamanı!\n"
            "👉 Tosya Sarıkılçık ile Tane Tane Pilav: https://youtu.be/mSVKbKxLlIA\n"
            "👉 8 Dakikada Düdüklüde Baldo Pilav: https://youtu.be/fpbbJ20BMG4\n"
            "Sizin mutfağınızın vazgeçilmez pirinci hangisi? Yorumda buluşalım! 👇"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) Tosya Sarıkılçık Pilav (mSVKbKxLlIA) + 2) Düdüklüde Pilav (fpbbJ20BMG4).",
        "thumbnail_config": {
            "dish_ribbon": "PİRİNÇ TÜRLERİ REHBERİ",
            "main_badge": "HANGİ PİRİNÇ NEYE?",
            "sub_badge": "🔬 GASTROBİYOLOG ANLATIMI",
            "color_theme": "emerald_gold"
        }
    },
    {
        "video_id": "BhPhl8C2vlY",
        "type": "Uzun Video",
        "priority": "6. ÖNCELİK (316 İzlenme — 90B Enginar'dan Trafik Bekleyen Hazine!)",
        "current_views": "316",
        "duration": "04:44",
        "current_title": "Zeytinyağlı Çanak Enginar",
        "studio_edit_url": "https://studio.youtube.com/video/BhPhl8C2vlY/edit",
        "youtube_url": "https://youtu.be/BhPhl8C2vlY",
        "issues": [
            "Kanalda 127.000 izlenen iki enginar videosu varken bu kısa ve harika tarif (4:44) sadece 316 izlenmede kalmış!",
            "Başlık çok kısa ('Zeytinyağlı Çanak Enginar') ve arama kelimeleri ('Kararmayan', 'Lokanta Usulü', 'Tam Ölçü') yok."
        ],
        "recommended_title": "Kararmayan Zeytinyağlı Çanak Enginar Tarifi (5 Dakikada Lokanta Usulü Tam Ölçü!)",
        "recommended_description": (
            "Sadece 5 dakikada tüm püf noktalarıyla kararmayan, lokum gibi pişen Zeytinyağlı Çanak Enginar tarifi! "
            "Zeytinyağlı enginarın kararmaması ve sosunun parlaması için tüm sırlar bu videoda.\n\n"
            "🌿 DİĞER ENGİNAR VİDEOLARIM:\n"
            "👉 Büyük Dolmalık Enginar Nasıl Ayıklanır (90B+ İzlenme): https://youtu.be/StDXPcAQkF0\n"
            "👉 Küçük Enginar Kışlık Hazırlık (36B+ İzlenme): https://youtu.be/MLjxeOjuAaQ\n"
            "👉 Ege / İzmir Usulü Enginar Dolma Tarifi: https://youtu.be/JjIP4pys9vw\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#zeytinyağlıenginar #çanakenginar #enginartarifi #zeytinyağlılar #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🌿 Enginarı kendiniz temizlemek isterseniz 90 bin izlenen rehber videomu buraya bıraktım 👉 https://youtu.be/StDXPcAQkF0\n"
            "Ege usulü enginar dolma tarifim 👉 https://youtu.be/JjIP4pys9vw\n"
            "Tarifi deneyeceklere şimdiden afiyet olsun, abone olmayı unutmayın! ❤️"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) Büyük Dolmalık Enginar (StDXPcAQkF0) + 2) Ege Usulü Enginar Dolma (JjIP4pys9vw).",
        "thumbnail_config": {
            "dish_ribbon": "ZEYTİNYAĞLI ÇANAK ENGİNAR",
            "main_badge": "ASLA KARARMIYOR!",
            "sub_badge": "🌿 LOKANTA USULÜ TAM ÖLÇÜ",
            "color_theme": "emerald_gold"
        }
    },
    {
        "video_id": "AE75VGBsyz0",
        "type": "Uzun Video",
        "priority": "7. ÖNCELİK (1.3B İzlenme — Başlıkta Yazım Hatası Var!)",
        "current_views": "1.300",
        "duration": "11:31",
        "current_title": "Etli Enginar ve Kırmızı Biber Dolması -Mutlaka Denenmesi Geren Bir Lezzet",
        "studio_edit_url": "https://studio.youtube.com/video/AE75VGBsyz0/edit",
        "youtube_url": "https://youtu.be/AE75VGBsyz0",
        "issues": [
            "Başlıkta 'Geren' yazım hatası var ('Gereken' olmalı) — arama güvenilirliğini ve tıklamayı düşürüyor.",
            "Diğer enginar videolarına iç link yok."
        ],
        "recommended_title": "Etli Enginar ve Kırmızı Biber Dolması Tarifi (Mutlaka Denenmesi Gereken Efsane Lezzet!)",
        "recommended_description": (
            "Etli enginar dolması ve kırmızı kapya biber dolması bir tencerede buluştu! "
            "Zeytinyağlısından farklı olarak etli enginar dolması denemek isteyenler için tam ölçülü ve garantili tarif.\n\n"
            "🌿 DİĞER ENGİNAR VİDEOLARIM:\n"
            "👉 Büyük Dolmalık Enginar Nasıl Ayıklanır (90B+ İzlenme): https://youtu.be/StDXPcAQkF0\n"
            "👉 Ege / İzmir Usulü Zeytinyağlı Enginar Dolma: https://youtu.be/JjIP4pys9vw\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#etlienginar #enginardolması #biberdolması #tencereyemekleri #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🍲 Enginarı etli mi yoksa zeytinyağlı mı daha çok seviyorsunuz? Yorumlara yazın! 👇\n"
            "Dolmalık enginar ayıklama rehberim 👉 https://youtu.be/StDXPcAQkF0"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) Ege Usulü Enginar Dolma (JjIP4pys9vw) + 2) Büyük Dolmalık Enginar (StDXPcAQkF0).",
        "thumbnail_config": {
            "dish_ribbon": "ETLİ ENGİNAR & BİBER DOLMASI",
            "main_badge": "EFSANE LEZZET!",
            "sub_badge": "🍲 TEK TENCEREDE ZİYAFET",
            "color_theme": "crimson_gold"
        }
    },
    {
        "video_id": "WWtM1md5oOM",
        "type": "Uzun Video",
        "priority": "8. ÖNCELİK (355 İzlenme — Yüksek Arama Hacimli Tarif)",
        "current_views": "355",
        "duration": "06:41",
        "current_title": "Ananelerimizin Yaptığı Şekliyle Kabak Mücver",
        "studio_edit_url": "https://studio.youtube.com/video/WWtM1md5oOM/edit",
        "youtube_url": "https://youtu.be/WWtM1md5oOM",
        "issues": [
            "Kullanıcılar 'yağ çekmeyen kabak mücver' veya 'çıtır kabak mücver tarifi' diye arıyor; başlıkta 'tarifi' ve 'yağ çekmeyen' yok.",
            "Kapak karesinde yazı yok."
        ],
        "recommended_title": "Asla Yağ Çekmeyen Anneanne Usulü Kabak Mücver Tarifi (İçi Pişen Çıtır Kıvam Sırrı!)",
        "recommended_description": (
            "Dışı çıtır çıtır, içi tam pişmiş ve asla yağ çekmeyen anneanne usulü gerçek Kabak Mücver tarifi! "
            "Kabağın suyunu doğru sıkma ve tavada dağılmadan kızartma püf noktaları bu videoda.\n\n"
            "🥒 DİĞER SEBZE & YÖRESEL TARİFLERİM:\n"
            "👉 Pirpirim Aşı (Yöresel Semizotu): https://youtu.be/ih_hECOxMs0\n"
            "👉 Dar Hane Çorbası (Ekşi Muhacir Tarhanası): https://youtu.be/YxzkCYF8iAA\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#kabakmücver #mücvertarifi #yağçekmeyenmücver #pratiktarifler #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🥒 Mücverin yağ çekmemesi için kabağın suyunu iyice sıkmak en büyük sır! "
            "Tarifi deneyenler yorumlara yazabilir mi? Kanalıma ücretsiz abone olmayı unutmayın! ❤️"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) Pirpirim Aşı (ih_hECOxMs0) + 2) Yoğurtlu Turp Salatası (pHx4uNlIA6o).",
        "thumbnail_config": {
            "dish_ribbon": "ANNEANNE USULÜ KABAK MÜCVER",
            "main_badge": "YAĞ ÇEKMİYOR!",
            "sub_badge": "✨ ÇITIR KIVAM SIRRI",
            "color_theme": "emerald_gold"
        }
    },
    {
        "video_id": "W9HL8tjShB8",
        "type": "Uzun Video",
        "priority": "9. ÖNCELİK (2.8B İzlenme — Kanalın Son Uzun Videosu)",
        "current_views": "2.800",
        "duration": "07:28",
        "current_title": "Sakatat Kavurma / Ciğer-Dalak-Yürek",
        "studio_edit_url": "https://studio.youtube.com/video/W9HL8tjShB8/edit",
        "youtube_url": "https://youtu.be/W9HL8tjShB8",
        "issues": [
            "21B izlenen Ciğer Sarma ve 2.8B izlenen Et Kavurma ile karşılıklı köprü kurulmamış.",
            "Kapak karesinde dikkat çekici yazı yok."
        ],
        "recommended_title": "Kokmayan Lokum Gibi Sakatat Kavurma Tarifi (Ciğer, Dalak, Yürek — Pişirme Sırası Sırrıyla!)",
        "recommended_description": (
            "Ciğer, dalak ve yürek sertleşmeden ve kokmadan aynı tavada nasıl lokum gibi kavrulur? "
            "Hangi sakatat tavaya önce girer, tuz ne zaman atılır tüm Gastrobiyolog püf noktalarıyla bu videoda!\n\n"
            "🍖 DİĞER ET & SAKATAT TARİFLERİM:\n"
            "👉 İç Pilavlı Ciğer Sarma / Gömlek Sarma (21B+ İzlenme): https://youtu.be/3UVa-sbOXwA\n"
            "👉 Lokum Gibi Et / Kurban Kavurma: https://youtu.be/Mny1SZLkqzA\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#sakatatkavurma #ciğerkavurma #yürekkavurma #kurbankavurması #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🍖 Sakatat kavurmada en kritik sır pişirme sırası! "
            "21 binden fazla izlenen İç Pilavlı Ciğer Sarma tarifime de mutlaka göz atın 👉 https://youtu.be/3UVa-sbOXwA"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) İç Pilavlı Ciğer Sarma (3UVa-sbOXwA) + 2) Et Kavurma (Mny1SZLkqzA).",
        "thumbnail_config": {
            "dish_ribbon": "CİĞER • DALAK • YÜREK KAVURMA",
            "main_badge": "LOKUM GİBİ PİŞER!",
            "sub_badge": "🔥 KOKUSUZ & YUMUŞACIK",
            "color_theme": "crimson_gold"
        }
    },
    {
        "video_id": "ih_hECOxMs0",
        "type": "Uzun Video",
        "priority": "10. ÖNCELİK (3.3B İzlenme — Yöresel Arama Favorisi)",
        "current_views": "3.310",
        "duration": "09:48",
        "current_title": "Pirpirim Aşı",
        "studio_edit_url": "https://studio.youtube.com/video/ih_hECOxMs0/edit",
        "youtube_url": "https://youtu.be/ih_hECOxMs0",
        "issues": [
            "Başlık sadece 'Pirpirim Aşı' (2 kelime!). İzleyiciler 'Gaziantep pirpirim aşı tarifi' veya 'semizotu yemeği' olarak arıyor.",
            "Diğer yöresel çorba/yemeklere (Dar Hane Çorbası) link yok."
        ],
        "recommended_title": "Orijinal Gaziantep Usulü Pirpirim Aşı Tarifi (Semizotunun En Şifalı & Doyurucu Hali!)",
        "recommended_description": (
            "Anadolu ve Gaziantep mutfağının şifa deposu yöresel yemeği Pirpirim Aşı (Semizotu Aşı) nasıl yapılır? "
            "Ekşisi, bakliyatı ve sarımsaklı lezzetiyle tam ölçülü orijinal Pirpirim Aşı tarifi!\n\n"
            "🥣 DİĞER YÖRESEL LEZZETLERİM:\n"
            "👉 Dar Hane Çorbası (Ekşi Muhacir Tarhanası): https://youtu.be/YxzkCYF8iAA\n"
            "👉 Sultani / Yaprak Bezelye Nasıl Ayıklanır & Pişirilir: https://youtu.be/4Rrtf8lvjUM\n\n"
            "🔔 Kanalıma ÜCRETSİZ Abone Olun: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#pirpirimaşı #semizotuyemeği #gaziantepmutfağı #yöreselyemekler #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🌿 Sizin yörenizde semizotuna 'pirpirim' mi denir? Yorumlarda buluşalım! 👇 "
            "Unutulmaya yüz tutmuş Dar Hane Çorbası tarifim 👉 https://youtu.be/YxzkCYF8iAA"
        ),
        "end_screen_tip": "Bitiş Ekranına: 1) Dar Hane Çorbası (YxzkCYF8iAA) + 2) Sultani Bezelye (4Rrtf8lvjUM).",
        "thumbnail_config": {
            "dish_ribbon": "GAZİANTEP USULÜ PİRPİRİM AŞI",
            "main_badge": "ŞİFA DEPOSU!",
            "sub_badge": "🌿 ORİJİNAL YÖRESEL TARİF",
            "color_theme": "emerald_gold"
        }
    },
    {
        "video_id": "0i12Z31-O9Y",
        "type": "YouTube Shorts",
        "priority": "SHORTS KURTARMA #1 (765 İzlenme — 90B Enginar Köprüsü!)",
        "current_views": "765",
        "duration": "Shorts",
        "current_title": "Enginar Yaprağını siz nasıl yersiniz?",
        "studio_edit_url": "https://studio.youtube.com/video/0i12Z31-O9Y/edit",
        "youtube_url": "https://youtube.com/shorts/0i12Z31-O9Y",
        "issues": [
            "Arama kelimesi ('Enginar yaprağı yenir mi / atılır mı') eksik.",
            "YouTube Studio'da 'İlgili Video' (Related Video) olarak 90B izlenen Büyük Enginar videosu bağlanmalı."
        ],
        "recommended_title": "Enginar Yapraklarını Sakın Çöpe Atmayın! Bakın Nasıl Yenir? 🌿 #enginar #mutfaksırları",
        "recommended_description": (
            "Enginar yaprağı yenir mi, nasıl yenir? Siz enginar yapraklarını nasıl değerlendiriyorsunuz?\n"
            "👉 Büyük Dolmalık Enginar Nasıl Ayıklanır (90B+ İzlenme): https://youtu.be/StDXPcAQkF0\n"
            "#enginar #enginaryaprağı #mutfaksırları #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🌿 Enginarı sıfır ziyanla ayıklamanın tam rehberi için hemen tıkla 👉 https://youtu.be/StDXPcAQkF0 (Kanalıma abone olmayı unutmayın! ❤️)"
        ),
        "end_screen_tip": "YouTube Studio > Shorts > 'İlgili Video' alanına mutlaka StDXPcAQkF0 (Büyük Dolmalık Enginar) videosunu bağlayın!",
        "thumbnail_config": {
            "dish_ribbon": "ENGİNAR YAPRAĞI SIRRI",
            "main_badge": "SAKIN ÇÖPE ATMAYIN!",
            "sub_badge": "🌿 SIFIR ZİYAN MUTFAK",
            "color_theme": "emerald_gold"
        }
    },
    {
        "video_id": "aGlA24krUUU",
        "type": "YouTube Shorts",
        "priority": "SHORTS KURTARMA #2 (1.6B İzlenme — Başlıkta Sadece #Etiket Var)",
        "current_views": "1.600",
        "duration": "Shorts",
        "current_title": "#keşfet  #yemek  #süt  #tatlı",
        "studio_edit_url": "https://studio.youtube.com/video/aGlA24krUUU/edit",
        "youtube_url": "https://youtube.com/shorts/aGlA24krUUU",
        "issues": [
            "1.600 izlenme almış ama başlıkta sadece #etiket var! YouTube arama motoru tatlının adını anlayamıyor.",
            "Açıklama boş."
        ],
        "recommended_title": "10 Dakikada İpek Gibi Sütlü Tatlı Tarifi 🍮 (Tam Kıvamında!) #sütlütatlı #tatlıtarifleri",
        "recommended_description": (
            "Evde az malzemeyle saniyeler içinde hazırlayabileceğiniz hafif ve ipek gibi sütlü tatlı tarifi! "
            "Diğer tatlı tariflerim için kanalıma ücretsiz abone olmayı unutmayın: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#sütlütatlı #pratiktarifler #tatlıtarifleri #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🍮 Bu hafif sütlü tatlıyı deneyecek olanlar yorumlara bir kalp bırakabilir mi? ❤️ Yeni tarifler için abone olmayı unutmayın!"
        ),
        "end_screen_tip": "YouTube Studio > Shorts > 'İlgili Video' olarak 'Ramazan Bitmeden Bir Güllaç Tarifi' (Ut7Em3CPeUM) veya 'Mavi Haşhaşlı Anne Revanisi' (T1PjLxJosIk) bağlayın.",
        "thumbnail_config": {
            "dish_ribbon": "İPEK GİBİ SÜTLÜ TATLI",
            "main_badge": "10 DAKİKADA HAZIR!",
            "sub_badge": "🍮 HAFİF & TAM KIVAM",
            "color_theme": "royal_purple"
        }
    },
    {
        "video_id": "cGWkb-hxVoQ",
        "type": "YouTube Shorts",
        "priority": "SHORTS KURTARMA #3 (398 İzlenme — 28 Eki 2026 Yüklemesi)",
        "current_views": "398",
        "duration": "Shorts",
        "current_title": "#kraliceninrenkleri #yemektarifleri",
        "studio_edit_url": "https://studio.youtube.com/video/cGWkb-hxVoQ/edit",
        "youtube_url": "https://youtube.com/shorts/cGWkb-hxVoQ",
        "issues": [
            "En yeni yemek Shorts'u olmasına rağmen başlıkta sadece 2 etiket var ve açıklama tamamen boş!"
        ],
        "recommended_title": "Evde Pratik & Nefis Yemek Tarifi ✨ 1 Dakikada Sofrada! #yemektarifleri #pratiktarifler",
        "recommended_description": (
            "Kraliçenin Renkleri mutfağından evinizdeki malzemelerle pratik ve garantili yemek tarifi! "
            "(Not: Başlıktaki 'Yemek Tarifi' kısmına videodaki yemeğin tam adını yazmanız aramaları 3 kat artırır.)\n"
            "🔔 Abone Ol: https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n"
            "#yemektarifleri #pratiktarifler #evyemekleri #kraliceninrenkleri"
        ),
        "recommended_pinned_comment": (
            "🍽️ Tarifin tüm detayları ve diğer ev yemekleri için kanalıma ücretsiz abone olmayı unutmayın! 👑"
        ),
        "end_screen_tip": "İlgili Video olarak kanalın en benzer uzun tarif videosunu bağlayın ve başlığa videodaki yemeğin adını ekleyin.",
        "thumbnail_config": {
            "dish_ribbon": "KRALİÇENİN MUTFAĞINDAN",
            "main_badge": "1 DAKİKADA TARİF!",
            "sub_badge": "✨ PRATİK EV YEMEĞİ",
            "color_theme": "emerald_gold"
        }
    }
]

CHANNEL_CLEANUP_CHECKLIST: List[Dict[str, Any]] = [
    {
        "area": "1. Sadece 4 Kişisel Müzik Listesini Gizle ('Mix' Listesine Dokunma!)",
        "priority": "Acil (3 Dakika)",
        "action": "YouTube Studio > İçerik > Oynatma Listeleri bölümünden sadece 'Keyifli Türkçe (9)', 'romantik (6)', 'Yabancı Bam Telime Dokunanlar (3)' ve 'Enerjik (2)' listelerini 'Gizli (Private)' yapın. NOT: 'Mix (39)' listesinin tamamı sizin kendi yemek videolarınız! Onu gizlemeyin, sadece adını 'Kraliçenin Renkleri — Tüm Yemek Tariflerim' olarak değiştirin."
    },
    {
        "area": "2. 'Mix' Listesinin Adını Değiştir & 1 Videoluk Listeleri Topla",
        "priority": "Yüksek Etki (10 Dakika)",
        "action": "39 kendi yemek videonuzun olduğu 'Mix' listesini 'Tüm Yemek Tariflerim (Mutfak Arşivi)' yapın. Ayrıca 'Sütlü Tatlılar (1)', 'Kekler (1)', 'Helvalar (1)' listelerini 'Tatlılar' altında; 'Börekler (1)' listesini 'Hamur İşleri' altında; 'Pirinç Pilavları (2)' listesini 'Pilavlar & Pirinç Rehberi' altında birleştirin."
    },
    {
        "area": "3. Kanal Banner & Profil Fotoğrafı Kırpılmasını Düzelt",
        "priority": "Marka Güveni",
        "action": "Masaüstünde kanal kapağındaki 'KRALİÇENİN RENKLERİ' yazısının üstü kesiliyor; yazıyı dikey olarak ortalayıp (1546x423 güvenli alan) yeniden yükleyin. Profil fotoğrafında (avatar) ise okunmayan küçük alt yazıları kaldırıp sadece şık taçlı kedi/mutfak logosunu bırakın."
    },
    {
        "area": "4. Kanal Ana Sayfasına 'Öne Çıkan Video' (Trailer) Ekle",
        "priority": "Abone Dönüşümü",
        "action": "YouTube Studio > Özelleştirme > Ana Sayfa sekmesinde 'Abone olmayanlar için kanal fragmanı' olarak en yüksek beğeni ve kaliteye sahip 90B izlenen Enginar videosunu veya yeni montajladığımız Kousa b'Laban videosunu seçin."
    }
]

# Eski kod uyumluluğu için RESCUE_VIDEOS referansı
RESCUE_VIDEOS: List[Dict[str, Any]] = EXISTING_VIDEO_UPGRADE_PACK

SPRINT_PLAN_1000_SUBS: List[Dict[str, Any]] = [
    {
        "day": "1. Gün (Hemen — 15 dk)",
        "title": "İlk 4 Şampiyon Videoya (169.500 İzlenme!) Link, Sabit Yorum & Bitiş Ekranı Ekle",
        "category": "Hızlı Kazanım",
        "description": "Büyük Enginar (90.8B), Küçük Enginar (36.2B), Tosya Pilav (21.3B) ve Ciğer Sarma (21.1B) videolarının açıklama, sabit yorum ve bitiş ekranlarını 3. sekmedeki hazır metinlerle güncelleyin.",
        "impact": "+25-35 Organik Abone"
    },
    {
        "day": "2. Gün (20 dk)",
        "title": "En Çok Aranan 6 Eski Videonun Kapak Fotoğrafını (Thumbnail) Yenile",
        "category": "CTR Patlaması",
        "description": "3. sekmede her videonun yanındaki '🎨 Yeni Kapağı Oluştur & İndir' butonuna tıklayıp gerçek yemek fotoğrafı üzerine büyük Türkçe başlıklı 1280x720 kapakları YouTube Studio'ya yükleyin.",
        "impact": "+20-30 Organik Abone"
    },
    {
        "day": "3. Gün (10 dk)",
        "title": "Kişisel Müzik Listelerini Gizle & Yemek Shorts Başlıklarını Kurtar",
        "category": "Kanal Temizliği",
        "description": "4 kişisel müzik listesini (Keyifli Türkçe, romantik, Yabancı, Enerjik) Gizli yapın; 39 yemek videonuzun olduğu 'Mix' listesinin adını 'Tüm Yemek Tariflerim' yapın ve #etiket başlıklı 3 yemek Shorts'unu güncelleyin.",
        "impact": "+15-20 Organik Abone"
    },
    {
        "day": "4. Gün",
        "title": "Hazır Montajlanan Kousa b'Laban (Uzun Video + Müzikli/Altyazılı Shorts) Yayını",
        "category": "Büyük Dönüş",
        "description": "3 yıl aradan sonra kanalın ilk yeni uzun videosunu (Kousa b'Laban — 780 MB hazır!) ve 41 saniyelik altyazılı/müzikli Shorts videosunu birlikte yayınlayın.",
        "impact": "+40-60 Organik Abone (1.000 Abone Aşılır!)"
    }
]
