"""
Kraliçenin Renkleri (@kraliceninrenkleri) doğrulanmış kanal verileri,
80 videonun analizi, yüksek performanslı konular ve optimizasyon veritabanı.
"""

from typing import Dict, Any, List

CHANNEL_PROFILE: Dict[str, Any] = {
    "title": "Kraliçenin Renkleri",
    "handle": "@kraliceninrenkleri",
    "url": "https://www.youtube.com/@kraliceninrenkleri",
    "instagram": "https://www.instagram.com/kraliceninrenkleri",
    "persona": "Gastrobiyolog",
    "subscribers": 912,
    "target_subscribers": 1000,
    "remaining_for_monetization_milestone": 88,
    "total_videos": 80,
    "long_videos_count": 44,
    "shorts_count": 36,
    "total_views": 226475,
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
            "insight": "Büyük ve küçük dolmalık enginar temizleme videoları tek başına 126.000+ izlenme getirdi. İzleyici 'Nasıl ayıklanır, kararmadan nasıl saklanır?' sorularında Gastrobiyolog uzmanlığına güveniyor."
        },
        {
            "name": "Pirinç & Tane Tane Pilav Teknikleri",
            "share_percent": 19,
            "avg_views": 11400,
            "badge": "Temel Mutfak Rehberi",
            "insight": "Tosya Sarıkılçık pirinci (21B), Pirinç Türlerini Tanıyalım (10B) ve 8 Dakikada Düdüklüde Pilav (3.3B) videoları teknik anlatımın çok sevildiğini kanıtlıyor."
        },
        {
            "name": "Sakatat, Et & Yöresel Lezzetler",
            "share_percent": 16,
            "avg_views": 6100,
            "badge": "Yüksek Etkileşim & Sadık Kitle",
            "insight": "İç Pilavlı Ciğer/Gömlek Sarma (20B), Pirpirim Aşı (3.3B), Et Kavurma (2.8B), Sakatat Kavurma (2.7B) ve Dar Hane Çorbası (1.6B) rakiplerin az girdiği ama araması yüksek niş konular."
        },
        {
            "name": "Shorts & Mutfak Püf Noktaları (Mülayim & Günlük Kesitler)",
            "share_percent": 7,
            "avg_views": 780,
            "badge": "Hızlı Abone Kazanım Motoru",
            "insight": "Mevcut 36 Shorts videosunun çoğunda sadece #etiket başlığı var. Başlıklar arama odaklı yapıldığında ve 90B izlenen uzun videolardan Shorts kesitleri çıkarıldığında kalan 88 abone hızla tamamlanır."
        }
    ]
}

TOP_VIDEOS: List[Dict[str, Any]] = [
    {
        "id": "v1",
        "title": "Büyük Dolmalık Enginar Nasıl Ayıklanır/Temizlenir",
        "type": "Uzun Video",
        "views": 90400,
        "duration": "21:00",
        "uploaded": "4 yıl önce",
        "category": "Sebze Ayıklama & Hazırlık",
        "status": "Kanal Şampiyonu",
        "shorts_opportunity": "Bu videodan 45 saniyelik 'Enginarı Karartmadan Ayıklamanın 3 Altın Kuralı' Shorts videosu çıkarıp ilgili video olarak bağlayın."
    },
    {
        "id": "v2",
        "title": "Küçük Dolmalık Enginar nasıl temizlenir/ayıklanır-Tam Mevsimiyken Alın -Kışa Hazırlık",
        "type": "Uzun Video",
        "views": 36200,
        "duration": "19:00",
        "uploaded": "4 yıl önce",
        "category": "Kışlık Hazırlık",
        "status": "Yüksek Arama Trafiği",
        "shorts_opportunity": "Kışlık enginar buzluğa limonlu mu çiğ mi atılır? 30 sn Gastrobiyolog cevabı."
    },
    {
        "id": "v3",
        "title": "Tosya Sarıkılçık Pirinci ile Kavurma Pilav nasıl Tane Tane yapılır, tüm ayrıntılarıyla...",
        "type": "Uzun Video",
        "views": 21100,
        "duration": "14:20",
        "uploaded": "4 yıl önce",
        "category": "Pilav & Pirinç",
        "status": "Evergreen Klasik",
        "shorts_opportunity": "Pilavın lapa olmaması için nişasta yıkama ve kavurma sırrı (40 sn Shorts)."
    },
    {
        "id": "v4",
        "title": "İç Pilavlı Ciğer Sarma / Gömlek Sarma / Çöz Sarma",
        "type": "Uzun Video",
        "views": 20300,
        "duration": "11:29",
        "uploaded": "3 yıl önce",
        "category": "Sakatat & Yöresel",
        "status": "Yüksek İzlenme Süresi",
        "shorts_opportunity": "Gömlek yağı dağılmadan ciğer sarma nasıl sarılır? Yakın çekim 35 sn kesit."
    },
    {
        "id": "v5",
        "title": "Pirinç Türlerini Tanıyalım",
        "type": "Uzun Video",
        "views": 10200,
        "duration": "12:15",
        "uploaded": "4 yıl önce",
        "category": "Gastrobiyolog Rehberi",
        "status": "Eğitici Otorite",
        "shorts_opportunity": "Hangi yemeğe hangi pirinç? Baldo vs Osmancık vs Yasemin (45 sn tablo)."
    },
    {
        "id": "v6",
        "title": "8 dakikada Baldo Pirincinden Düdüklüde Pilav",
        "type": "Uzun Video",
        "views": 3350,
        "duration": "08:12",
        "uploaded": "4 yıl önce",
        "category": "Pratik Teknik",
        "status": "Yüksek Potansiyel",
        "shorts_opportunity": "Düdüklüde 8 dakikada tane tane pilav ölçüsü (bire bir su oranı)."
    },
    {
        "id": "v7",
        "title": "Pirpirim Aşı",
        "type": "Uzun Video",
        "views": 3310,
        "duration": "09:48",
        "uploaded": "3 yıl önce",
        "category": "Yöresel Lezzetler",
        "status": "Organik Arama",
        "shorts_opportunity": "Semizotunun (Pirpirim) Gaziantep/Anadolu usulü en doyurucu hali."
    },
    {
        "id": "v8",
        "title": "Et Kavurma / Kurban Kavurma",
        "type": "Uzun Video",
        "views": 2840,
        "duration": "09:09",
        "uploaded": "4 yıl önce",
        "category": "Et & Sakatat",
        "status": "Mevsimsel Zirve",
        "shorts_opportunity": "Lokum gibi yumuşacık kavurmanın sırrı: Tuz ne zaman atılır?"
    },
    {
        "id": "v9",
        "title": "Sakatat Kavurma / Ciğer-Dalak-Yürek",
        "type": "Uzun Video",
        "views": 2778,
        "duration": "07:28",
        "uploaded": "3 yıl önce",
        "category": "Et & Sakatat",
        "status": "Son Yüklenen Uzun Video",
        "shorts_opportunity": "Ciğerin sertleşmemesi ve kokmaması için zar soyma ve pişirme sırası."
    },
    {
        "id": "v10",
        "title": "Mevsiminde Her Sene Mutlaka Yaparım Sultani / Yaprak Bezelye (nasıl ayıklanır, nasıl pişirilir?)",
        "type": "Uzun Video",
        "views": 1820,
        "duration": "13:49",
        "uploaded": "4 yıl önce",
        "category": "Sebze Ayıklama & Hazırlık",
        "status": "Niş Arama",
        "shorts_opportunity": "Yaprak bezelyenin kılçığı tek harekette nasıl alınır?"
    }
]

RESCUE_VIDEOS: List[Dict[str, Any]] = [
    {
        "current_title": "#kraliceninrenkleri #yemektarifleri",
        "type": "Shorts",
        "current_views": 397,
        "issue": "Başlıkta sadece etiket var, YouTube arama motoru videonun hangi tarif olduğunu anlayamıyor.",
        "recommended_title": "Evde En Pratik Lezzet Sırrı! 1 Dakikada Sofrada ✨ #yemektarifleri #pratiktarifler",
        "recommended_hook": "Yemeğin adını ilk 3 kelimeye taşıyın ve açıklamaya malzeme ölçüsünü sabitleyin.",
        "expected_lift": "+350% Keşfet & Arama Gösterimi"
    },
    {
        "current_title": "#keşfet #yemek #süt #tatlı",
        "type": "Shorts",
        "current_views": 1600,
        "issue": "1.600 izlenme almış ancak başlıkta tatlı adı yazmadığı için Google/YouTube aramalarından pasif trafik alamıyor.",
        "recommended_title": "10 Dakikada İpek Gibi Sütlü Tatlı Tarifi 🍮 (Kıvam Sırrıyla) #sütlütatlı #tatlıtarifleri",
        "recommended_hook": "Yorumlara tam ölçü listesini sabitleyip 'Abone olmayı unutmayın' çağrısı ekleyin.",
        "expected_lift": "+250% Sürekli Arama Trafiği"
    },
    {
        "current_title": "Zeytinyağlı Çanak Enginar",
        "type": "Uzun Video",
        "current_views": 312,
        "issue": "Kanalda 90.000 izlenen enginar temizleme videosu varken bu videonun başlığı çok kısa kalmış ve iki video birbirine bitiş ekranıyla bağlanmamış.",
        "recommended_title": "Kararmayan Zeytinyağlı Çanak Enginar Tarifi (Gastrobiyologdan Lokanta Usulü Tam Ölçü)",
        "recommended_hook": "90B izlenen 'Büyük Dolmalık Enginar Nasıl Ayıklanır' videosunun bitiş ekranına ve sabit yorumuna bu tarifi ekleyin!",
        "expected_lift": "+1.500% Kanal İçi Geçiş İzlenmesi"
    },
    {
        "current_title": "Ananelerimizin Yaptığı Şekliyle Kabak Mücver",
        "type": "Uzun Video",
        "current_views": 355,
        "issue": "Kullanıcılar 'Yağ çekmeyen kabak mücver' veya 'Fırında/Tavada çıtır mücver' olarak arama yapıyor.",
        "recommended_title": "Asla Yağ Çekmeyen Anneanne Usulü Kabak Mücver Tarifi (İçi Pişen Çıtır Kıvam Sırrı)",
        "recommended_hook": "Kapak görseline '1 DAMLA YAĞ ÇEKMİYOR!' etiketi ekleyin.",
        "expected_lift": "+400% Tıklanma Oranı (CTR)"
    },
    {
        "current_title": "Enginar Yaprağını siz nasıl yersiniz?",
        "type": "Shorts",
        "current_views": 765,
        "issue": "Merak uyandıran güzel bir soru ama SEO anahtar kelimesi ('Enginar yaprağı atılır mı / nasıl yenir') eksik.",
        "recommended_title": "Enginar Yapraklarını Sakın Çöpe Atmayın! Bakın Nasıl Yenir? 🌿 #enginar #mutfaksırları",
        "recommended_hook": "Bu Shorts'un 'İlgili Video' (Related Video) bağlantısına 90B izlenen Enginar Ayıklama videosunu bağlayın.",
        "expected_lift": "+500% Abone Dönüşümü"
    }
]

SPRINT_PLAN_1000_SUBS: List[Dict[str, Any]] = [
    {
        "day": "1. Gün (Hemen Yapılacak)",
        "title": "90.000 İzlenen Enginar Videosuna 'Abone & Tarif Köprüsü' Kur",
        "category": "Hızlı Kazanım",
        "description": "90B ve 36B izlenen iki enginar videosunun sabit yorumuna: 'Kararmayan Zeytinyağlı Enginar ve Ege Usulü Enginar Dolması tariflerim için kanalıma abone olup bu linke tıklayın' mesajını sabitleyin ve Bitiş Ekranlarını (End Screen) bağlayın.",
        "impact": "+25-35 Organik Abone"
    },
    {
        "day": "2. Gün",
        "title": "Sadece #Etiket Olan 10 Shorts Başlığını SEO Başlığına Çevir",
        "category": "SEO Kurtarma",
        "description": "YouTube Studio'dan mevcut Shorts videolarının başlıklarını (#keşfet yerine yemeğin adı + püf noktası olacak şekilde) SEO Ajanındaki hazır şablonlarla güncelleyin.",
        "impact": "+15-20 Organik Abone"
    },
    {
        "day": "3. Gün",
        "title": "Gastrobiyolog Serisi Shorts #1: 'Pirincin Nişastası ve Tane Tane Pilav Bilimi'",
        "category": "Yeni Shorts",
        "description": "21B izlenen pilav videosundan veya mutfakta 45 saniyelik hızlı bir çekimle 'Pilavınız neden lapa oluyor? Bir Gastrobiyolog olarak 30 saniyede anlatıyorum' Shorts videosu yayınlayın.",
        "impact": "+20-30 Organik Abone"
    },
    {
        "day": "5. Gün",
        "title": "Kışlık & Mevsimlik Sebze Ayıklama / Saklama Rehberi (Uzun Video + 2 Shorts)",
        "category": "Ana Video",
        "description": "Kanalın en güçlü damarı olan 'Nasıl Ayıklanır & Derin Dondurucuda Kokmadan/Buzlanmadan Nasıl Saklanır?' serisine yeni bir sebze (örn. Bakla, Taze Fasulye, Bamya veya Yaprak) ekleyin.",
        "impact": "+40-60 Organik Abone (1.000 Abone Hedefi Aşılır!)"
    }
]
