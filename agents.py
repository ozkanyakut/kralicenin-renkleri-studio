"""
Kraliçenin Renkleri (@kraliceninrenkleri) — 5 Uzman AI YouTube Ajanı + Ekip Tutarlılık Denetçisi
Google GenAI SDK (`google-genai` >= 3.5.0, `client.interactions.create` + `gemini-4-hydrogen` / `gemini-nano-banana-2.1`)
ve çevrimdışı/anında çalışan tarif-kategorisi duyarlı Gastrobiyolog motoruyla çalışır.
"""

import json
import os
import re
from typing import Dict, Any, List, Optional, Tuple

from channel_data import CHANNEL_PROFILE, TOP_VIDEOS, RESCUE_VIDEOS, SPRINT_PLAN_1000_SUBS

try:
    from google import genai
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False


class KraliceAgentOrchestrator:
    def __init__(self) -> None:
        self.api_key: Optional[str] = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        self.text_model = "gemini-4-hydrogen"
        self.image_model = "gemini-nano-banana-2.1"

    def set_api_key(self, api_key: str) -> None:
        cleaned = (api_key or "").strip()
        if cleaned:
            self.api_key = cleaned
            os.environ["GEMINI_API_KEY"] = cleaned

    def get_status(self) -> Dict[str, Any]:
        return {
            "genai_installed": GENAI_AVAILABLE,
            "api_key_configured": bool(self.api_key),
            "text_model": self.text_model,
            "image_model": self.image_model,
            "mode": "Gemini 4 Hydrogen Canlı AI + Tutarlılık Denetçisi" if self.api_key else "Akıllı Gastrobiyolog Motoru + Tutarlılık Denetçisi"
        }

    def _call_gemini_json(self, system_instruction: str, prompt: str) -> Optional[Dict[str, Any]]:
        if not GENAI_AVAILABLE or not self.api_key:
            return None
        try:
            client = genai.Client(api_key=self.api_key)
            interaction = client.interactions.create(
                model=self.text_model,
                system_instruction=system_instruction,
                input=prompt,
            )
            raw_text = (interaction.output_text or "").strip()
            if not raw_text:
                return None
            cleaned = re.sub(r"^```(?:json)?\s*", "", raw_text)
            cleaned = re.sub(r"\s*```$", "", cleaned).strip()
            return json.loads(cleaned)
        except Exception:
            return None

    # =========================================================================
    # EKİP TUTARLILIK DENETÇİSİ (ESKİ TARİF SIZINTISINI ENGELLEYEN KORUMA)
    # =========================================================================
    def _detect_dish_category(self, dish_name: str) -> str:
        d = (dish_name or "").lower()
        if any(k in d for k in ["nohut", "fasulye", "fasülye", "bakliyat", "mercimek", "barbunya", "börülce"]):
            return "bakliyat"
        if any(k in d for k in ["pilav", "pirinç", "bulgur", "nişasta"]):
            return "pilav"
        if any(k in d for k in ["ciğer", "sakatat", "kavurma", "işkembe", "paça", "kebap", "köfte", "etli", "kuzu", "et "]):
            return "sakatat_et"
        if any(k in d for k in ["kousa", "şıhıl", "kabak dolma", "yoğurtlu kabak"]):
            return "kabak_dolma"
        if any(k in d for k in ["enginar", "kereviz", "ayva", "bezelye", "bamya", "bakla", "pırasa", "dondurucu", "buzluk", "şoklama", "mücver"]):
            return "sebze_hazirlik"
        if any(k in d for k in ["çorba", "tarhana", "pirpirim"]):
            return "corba"
        if any(k in d for k in ["tatlı", "helva", "kek", "revani", "güllaç", "sütlü"]):
            return "tatli"
        return "genel"

    def _infer_default_ingredients(self, dish_name: str, category: str) -> str:
        d = (dish_name or "").lower()
        if category == "bakliyat":
            return "2 su bardağı kuru fasulye veya nohut, 1 tatlı kaşığı karbonat, 1 çay kaşığı kimyon, 1 tatlı kaşığı kaya tuzu, ıslatma ve haşlama için içme suyu"
        if category == "pilav":
            if "bulgur" in d:
                return "2 su bardağı pilavlık/başbaşı bulgur, 2 yemek kaşığı tereyağı, 1 yemek kaşığı zeytinyağı, 1 adet kuru soğan, 2 adet domates, 3.5 su bardağı sıcak et/tavuk suyu, kaya tuzu"
            if "iç pilav" in d:
                return "2 su bardağı baldo pirinç, 2 yemek kaşığı tereyağı, 2 yemek kaşığı dolmalık çam fıstığı, 2 yemek kaşığı kuş üzümü, yenibahar, tarçın, karabiber, 3 su bardağı sıcak su"
            return "2 su bardağı pirinç (Baldo veya Tosya Sarıkılçık), 2 yemek kaşığı tereyağı, 1 yemek kaşığı sıvı yağ, 3 su bardağı sıcak su, kaya tuzu, 3 damla limon suyu"
        if category == "sakatat_et":
            if "ciğer" in d:
                return "500 gr dana/kuzu ciğer, 4 yemek kaşığı un, 1 çay kaşığı karbonat, kimyon, kırmızı toz biber, tuz, kızartma yağı, sumaklı kırmızı soğan"
            if "işkembe" in d or "paça" in d:
                return "1 kg temizlenmiş işkembe/paça, sirke, kaya tuzu, 4 diş sarımsak, 1 yumurta sarısı, 2 yemek kaşığı yoğurt, 1.5 yemek kaşığı un, limon suyu"
            return "750 gr kuşbaşı dana/kuzu eti, iç yağı veya tereyağı, 1 çay kaşığı kekik, kaya tuzu (pişmeye yakın eklenir), karabiber"
        if category == "kabak_dolma":
            return "1 kg 250 gr dolmalık sakız kabağı, 400-450 gr az yağlı dana kıyma, 1 çay bardağı çam fıstığı, 1 yemek kaşığı tereyağı, kaya tuzu, sarımsaklı sıcak yoğurt sosu"
        if category == "sebze_hazirlik":
            if "enginar" in d or "kereviz" in d or "ayva" in d:
                return "Taze enginar/kereviz/ayva, 1 adet limon suyu, 1 yemek kaşığı un (kararma önleyici emülsiyon için), sızma zeytinyağı, içme suyu, kaya tuzu"
            if "dondurucu" in d or "buzluk" in d or "şoklama" in d:
                return "Mevsimlik taze sebzeler (fasulye, bezelye, bamya, biber), kaynar şoklama suyu, buzlu soğuk su kabı, temiz kurulama bezi, kilitli buzdolabı poşetleri"
            return "1 kg mevsimlik taze sebze (sultani bezelye / bakla / bamya), 1 adet kuru soğan, 4 yemek kaşığı zeytinyağı, yarım limon suyu, 1 çay kaşığı şeker, kaya tuzu"
        if category == "corba":
            return "1 su bardağı ev tarhanası veya semizotu/bakliyat, 2 yemek kaşığı tereyağı, 1 yemek kaşığı salça, 6 su bardağı sıcak et/tavuk suyu, sarımsak, kuru nane, kaya tuzu"
        if category == "tatli":
            return "1 litre süt (veya şerbet malzemesi), 1 su bardağı şeker, 3 yemek kaşığı un/nişasta, 1 yemek kaşığı tereyağı, vanilya, üzeri için fıstık/ceviz"
        return f"{dish_name} için temel taze malzemeler, zeytinyağı veya tereyağı, uygun baharatlar ve kaya tuzu"

    def _infer_default_secret(self, dish_name: str, category: str) -> str:
        if category == "bakliyat":
            return "Bakliyatları ılık karbonatlı suda ıslatıp ilk haşlama suyunu süzerek oligosakkaritleri (gaz yapan şekerleri) uzaklaştırmak ve kimyonla pişirmek"
        if category == "pilav":
            return "Pirincin yüzey nişastasını ılık tuzlu suda 20 dk bekletip berrak su çıkana kadar yıkamak ve şeffaflaşana kadar kırmadan kavurmak"
        if category == "sakatat_et":
            return "Et/ciğeri suyla yıkamadan zarını ayıklayıp yüksek ısıda mühürlemek ve ozmozla suyunu salmaması için tuzu son aşamada eklemek"
        if category == "kabak_dolma":
            return "Kabakları oyarken ve kızartırken çatlamasını engellemek için kaya tuzuna bandırıp bekletmek ve kendi 1 cm kapaklarıyla kapatmak"
        if category == "sebze_hazirlik":
            return "Polifenol oksidaz enzimini durduran limonlu-unlu su veya 2 dakikalık şok haşlama (blanching) tekniğiyle renk ve doku kaybını önlemek"
        if category == "corba":
            return "Fermente/yoğurtlu terbiyeyi sıcak çorba suyuyla ılıştırarak kesilmeden ipeksi kıvam elde etmek"
        if category == "tatli":
            return "Kıvam bağlayıcı nişasta/unu soğuk sütle pürüzsüz açıp kaynadıktan sonra tereyağı ile parlaklık kazandırmak"
        return "Hücre dokusunu ve besin değerini koruyan doğru ısı ve tuz zamanlaması"

    def _resolve_recipe_context(
        self,
        dish_name: str,
        ingredients: str = "",
        key_secret: str = ""
    ) -> Dict[str, Any]:
        """
        Tüm ajanlar çalışmadan önce Yemek Adı ↔ Malzemeler ↔ Püf Noktası uyumunu denetler.
        Önceki tariften kalma (örn. kabak/kıyma veya enginar) sızıntı yakalarsa otomatik temizler!
        """
        dish = (dish_name or "").strip() or "Yeni Yemek Tarifi"
        category = self._detect_dish_category(dish)
        dish_low = dish.lower()
        ing_raw = (ingredients or "").strip()
        sec_raw = (key_secret or "").strip()
        ing_low = ing_raw.lower()
        sec_low = sec_raw.lower()

        notices: List[str] = []

        # 1) Eski Kousa b'Laban (kabak + kıyma + çam fıstığı) malzeme sızıntısı kontrolü
        is_kousa_stale_ing = (
            ("dolmalık kabak" in ing_low or ("kabak" in ing_low and "kıyma" in ing_low))
            and not any(w in dish_low for w in ["kabak", "kousa", "şıhıl", "dolma", "mücver"])
        )
        # 2) Eski Enginar malzeme sızıntısı kontrolü
        is_enginar_stale_ing = (
            "çanak enginar" in ing_low
            and "enginar" not in dish_low
        )
        # 3) Eski Bakliyat sızıntısı kontrolü
        is_bakliyat_stale_ing = (
            ("nohut" in ing_low and "fasulye" in ing_low and "karbonat" in ing_low)
            and category != "bakliyat"
        )

        if not ing_raw or is_kousa_stale_ing or is_enginar_stale_ing or is_bakliyat_stale_ing:
            if is_kousa_stale_ing or is_enginar_stale_ing or is_bakliyat_stale_ing:
                notices.append(
                    f"🛡️ Ekip Tutarlılık Denetçisi devreye girdi: Malzeme kutusunda önceki tariften kalan uyumsuz malzemeler tespit edilip '{dish}' için otomatik yenilendi."
                )
            ing_clean = self._infer_default_ingredients(dish, category)
        else:
            ing_clean = ing_raw

        # Püf noktası sızıntı kontrolü
        is_kousa_stale_sec = (
            ("kabakları oyarken" in sec_low or "kaya tuzuna bandır" in sec_low)
            and not any(w in dish_low for w in ["kabak", "kousa", "şıhıl", "dolma"])
        )
        is_enginar_stale_sec = (
            "kararmayı sıfırlamak" in sec_low
            and category not in ("sebze_hazirlik",)
        )
        if not sec_raw or is_kousa_stale_sec or is_enginar_stale_sec:
            if is_kousa_stale_sec or is_enginar_stale_sec:
                notices.append("🛡️ Püf noktası da yeni tarife göre otomatik güncellendi.")
            sec_clean = self._infer_default_secret(dish, category)
        else:
            sec_clean = sec_raw

        return {
            "dish": dish,
            "category": category,
            "ingredients": ing_clean,
            "secret": sec_clean,
            "consistency_notice": " ".join(notices) if notices else None,
        }

    # =========================================================================
    # AJAN 1: KANAL & TREND FIRSAT AJANI
    # =========================================================================
    def run_trend_agent(self, season_or_focus: str = "Kışlık Hazırlık & Sebze Ayıklama", extra_note: str = "") -> Dict[str, Any]:
        sys_prompt = (
            "Sen 'Kraliçenin Renkleri' (@kraliceninrenkleri) YouTube yemek kanalının Kanal & Trend Fırsat Ajanısın. "
            "Kanal sahibi bir Gastrobiyolog. Kanalda 914 abone var, Büyük Dolmalık Enginar Ayıklama 90.805, "
            "Küçük Enginar Ayıklama 36.200, Tosya Pirinç Pilavı 21.343, İç Pilavlı Ciğer Sarma 21.174, Pirinç Türleri 10.200 izlendi. "
            "Sadece geçerli bir JSON objesi döndür. Alanlar: "
            "agent_name (str), strategy_summary (str), opportunities (list of objects with: title, format, target_views, why_it_works, gastrobiologist_angle, hook_sentence, related_past_video, suggested_ingredients, badge_text)."
        )
        user_prompt = (
            f"Odak / Mevsim: {season_or_focus}\n"
            f"Ek Not: {extra_note or '1000 aboneye ulaşmak için kalan 86 aboneyi en hızlı getirecek yüksek arama hacimli konular'}\n"
            "Lütfen bu odak için 4 adet nokta atışı video fırsatı üret. Her fırsatın KENDİ gerçek malzemelerini suggested_ingredients alanına yaz. JSON dışında hiçbir metin yazma."
        )
        ai_res = self._call_gemini_json(sys_prompt, user_prompt)
        if ai_res and "opportunities" in ai_res:
            ai_res["source"] = "Gemini 4 Hydrogen AI"
            return ai_res

        focus_lower = (season_or_focus or "").lower()
        if "pilav" in focus_lower or "bakliyat" in focus_lower or "pirinç" in focus_lower:
            opps = [
                {
                    "title": "Nohut ve Kuru Fasulye Gaz Yapmadan Nasıl Haşlanır? (Gastrobiyologdan Kimya Sırrı)",
                    "format": "Uzun Video (10 dk) + 2 Shorts",
                    "target_views": "25.000 - 60.000+",
                    "why_it_works": "Pirinç Türleri (10.2B) ve Pilav (21.3B) videolarını izleyen kitle temel bakliyat rehberlerini çok arıyor.",
                    "gastrobiologist_angle": "Bakliyatlardaki oligosakkaritlerin (gaz yapan şekerlerin) ıslatma suyundaki karbonat/kimyon ve sıcaklık değişimiyle parçalanma mekanizması.",
                    "hook_sentence": "Kuru fasulyeyi geceden suya koyarken yaptığınız tek bir hata hem kabuğunu attırıyor hem de gaz yapıyor!",
                    "related_past_video": "Tosya Sarıkılçık Pirinci ile Kavurma Pilav (21.3B)",
                    "suggested_ingredients": "2 su bardağı nohut veya kuru fasulye, 1 tatlı kaşığı karbonat, 1 çay kaşığı kimyon, 1 tatlı kaşığı kaya tuzu, ıslatma ve haşlama için içme suyu",
                    "badge_text": "ASLA GAZ YAPMAZ!"
                },
                {
                    "title": "Bulgur Türlerini Tanıyalım & Asla Lapa Olmayan Meyhane Pilavı Sırrı",
                    "format": "Uzun Video (11 dk) + 1 Shorts",
                    "target_views": "15.000 - 35.000+",
                    "why_it_works": "'Pirinç Türlerini Tanıyalım' videosunun (10.200 izlenme) doğrudan devam serisi.",
                    "gastrobiologist_angle": "Siyez, firik, başbaşı ve taş değirmen bulgurunun lif yapısı ve su çekme katsayıları.",
                    "hook_sentence": "Her bulgurla aynı pilav yapılmaz! Hangi bulgur kaç bardak su çeker, 1 dakikada öğrenin.",
                    "related_past_video": "Pirinç Türlerini Tanıyalım (10.2B)",
                    "suggested_ingredients": "2 su bardağı pilavlık/başbaşı bulgur, 2 yemek kaşığı tereyağı, 1 adet kuru soğan, 2 adet domates, yeşil biber, 3.5 su bardağı sıcak et suyu, kaya tuzu",
                    "badge_text": "HANGİ BULGUR NEYE?"
                },
                {
                    "title": "Düdüklüde 8 Dakika Pilavından Sonra: 10 Dakikada Tane Tane İç Pilav!",
                    "format": "Shorts + Uzun Video",
                    "target_views": "12.000 - 30.000+",
                    "why_it_works": "Hem '8 Dakikada Düdüklüde Pilav' (3.4B) hem 'İç Pilavlı Ciğer Sarma' (21.1B) kitlesini birleştirir.",
                    "gastrobiologist_angle": "Kuş üzümü ve dolmalık fıstığın şeker/yağ dengesinin pirinç nişastasıyla etkileşimi.",
                    "hook_sentence": "Tencere başında yarım saat beklemeye son: 10 dakikada lokanta usulü iç pilav yapıyoruz!",
                    "related_past_video": "8 dakikada Baldo Pirincinden Düdüklüde Pilav (3.4B)",
                    "suggested_ingredients": "2 su bardağı baldo pirinç, 2 yemek kaşığı tereyağı, 2 yemek kaşığı çam fıstığı, 2 yemek kaşığı kuş üzümü, yenibahar, tarçın, karabiber, 3 su bardağı sıcak su",
                    "badge_text": "10 DK İÇ PİLAV!"
                },
                {
                    "title": "Pilavınız Neden Lapa Olur? 45 Saniyede Nişasta Testi",
                    "format": "YouTube Shorts (45 sn)",
                    "target_views": "10.000 - 50.000+ Shorts",
                    "why_it_works": "Hızlı abone kazandıran merak odaklı mutfak bilimi Shorts formatı.",
                    "gastrobiologist_angle": "Amiloz ve amilopektin oranı: Sıcak su vs soğuk su ile pirinç yıkama farkı.",
                    "hook_sentence": "Pirinci sıcak suyla mı yıkıyorsunuz soğuk suyla mı? İşte pilavı lapa yapan asıl sebep!",
                    "related_past_video": "Tosya Sarıkılçık Pirinci ile Kavurma Pilav (21.3B)",
                    "suggested_ingredients": "1 su bardağı baldo pirinç, ılık tuzlu su, soğuk durulama suyu, 1 yemek kaşığı tereyağı",
                    "badge_text": "LAPA OLMAYA SON!"
                }
            ]
        elif "et" in focus_lower or "sakatat" in focus_lower or "yöresel" in focus_lower:
            opps = [
                {
                    "title": "Arnavut Ciğeri Neden Sertleşir? Zar Soyma, Doğrama ve Unlama Sırrı (Pamuk Gibi Ciğer)",
                    "format": "Uzun Video (9 dk) + 2 Shorts",
                    "target_views": "30.000 - 80.000+",
                    "why_it_works": "Kanalda İç Pilavlı Ciğer Sarma (21.1B) ve Sakatat Kavurma (2.8B) çok seviliyor; ciğer temizleme ve pişirme araması yıl boyu zirvede.",
                    "gastrobiologist_angle": "Karaciğer dokusunun protein koagülasyonu (pıhtılaşma) sıcaklığı ve yıkama yapılmaması gerektiğinin bilimsel nedeni.",
                    "hook_sentence": "Ciğeri pişirmeden önce yıkıyorsanız kendi elinizle sertleştiriyorsunuz demektir! Gelin bir Gastrobiyolog gözüyle doğrusunu yapalım.",
                    "related_past_video": "İç Pilavlı Ciğer Sarma / Gömlek Sarma (21.1B)",
                    "suggested_ingredients": "500 gr dana/kuzu ciğer, 4 yemek kaşığı un, 1 çay kaşığı karbonat, kimyon, toz kırmızı biber, kızartma yağı, sumaklı kırmızı soğan",
                    "badge_text": "PAMUK GİBİ CİĞER!"
                },
                {
                    "title": "Kokmayan ve Lokum Gibi Pişen İşkembe & Paça Temizleme / Pişirme Rehberi",
                    "format": "Uzun Video (12 dk)",
                    "target_views": "20.000 - 50.000+",
                    "why_it_works": "Sakatat kategorisinde 'nasıl temizlenir' araması, enginar temizleme (90.8B) ile aynı arama psikolojisine sahip.",
                    "gastrobiologist_angle": "Kolajen dokunun jelatine dönüşme süresi ve doğal probiyotik/asidik terbiye dengesi.",
                    "hook_sentence": "Evde lokanta usulü, sıfır kokulu kolajen deposu çorba yapmanın bilimsel püf noktası!",
                    "related_past_video": "Sakatat Kavurma / Ciğer-Dalak-Yürek (2.8B)",
                    "suggested_ingredients": "1 kg temizlenmiş işkembe veya paça, üzüm sirkesi, kaya tuzu, 4 diş sarımsak, 1 yumurta sarısı, 2 yemek kaşığı yoğurt, un, limon",
                    "badge_text": "SIFIR KOKU SIRRI!"
                },
                {
                    "title": "Mühürleme Hatası! Et Kavurma Yaparken Suyunu Salmaması İçin 3 Kural",
                    "format": "YouTube Shorts (50 sn)",
                    "target_views": "15.000 - 45.000+ Shorts",
                    "why_it_works": "Et Kavurma videosuna (2.8B) doğrudan trafik ve yeni abone çeker.",
                    "gastrobiologist_angle": "Maillard reaksiyonu için tava ısısı ve tuzun ozmoz etkisiyle etin suyunu dışarı çekme zamanlaması.",
                    "hook_sentence": "Etiniz kavrulmak yerine haşlanıp sert mi kalıyor? Tuzu attığınız dakikayı değiştirin!",
                    "related_past_video": "Et Kavurma / Kurban Kavurma (2.8B)",
                    "suggested_ingredients": "750 gr kuşbaşı dana/kuzu eti, 100 gr iç yağı veya tereyağı, kekik, karabiber, kaya tuzu",
                    "badge_text": "LOKUM KAVURMA!"
                },
                {
                    "title": "Unutulmaya Yüz Tutmuş Anadolu Çorbası: Dar Hane & Pirpirim Aşı Serisi #2",
                    "format": "Uzun Video (10 dk)",
                    "target_views": "8.000 - 20.000+",
                    "why_it_works": "Pirpirim Aşı (3.3B) ve Dar Hane Çorbası (1.6B) sadık bir yöresel mutfak izleyicisi oluşturdu.",
                    "gastrobiologist_angle": "Fermente tarhana ve yabani semizotunun (Omega-3 deposu) besin değerini kaybetmeden pişirilmesi.",
                    "hook_sentence": "Anneannelerimizin şifa niyetine pişirdiği, bugün çoğu kişinin adını bile unuttuğu bir hazine!",
                    "related_past_video": "Pirpirim Aşı (3.3B)",
                    "suggested_ingredients": "1 demet taze semizotu (pirpirim) veya ev tarhanası, 1 çay bardağı yeşil mercimek, nohut, bulgur, salça, sarımsak, zeytinyağı, nar ekşisi",
                    "badge_text": "ŞİFA DEPOSU!"
                }
            ]
        else:
            opps = [
                {
                    "title": "Enginar, Kereviz ve Ayva Soyarken Asla Kararmaması İçin Gastrobiyolog Sırrı! (Buzluk & Zeytinyağlı)",
                    "format": "Uzun Video (12 dk) + 2 Viral Shorts",
                    "target_views": "40.000 - 100.000+",
                    "why_it_works": "Kanalın 90.805 ve 36.200 izlenen iki şampiyon videosu Enginar Ayıklama! Bu kitle 'Kereviz ve Enginar Kararmadan Nasıl Saklanır?' videosuna anında tıklayacaktır.",
                    "gastrobiologist_angle": "Polifenol oksidaz enziminin oksijenle temasını kesen asidik (limon/C vitamini) ve unlu su emülsiyonunun hücre düzeyinde çalışma prensibi.",
                    "hook_sentence": "90 bin kişinin izlediği enginar videomuzdan sonra en çok sorulan soru: Limondan bile etkili kararma önleyici sırrı açıklıyorum!",
                    "related_past_video": "Büyük Dolmalık Enginar Nasıl Ayıklanır/Temizlenir (90.8B)",
                    "suggested_ingredients": "Enginar, kereviz ve ayva, 1 adet limon suyu, 1 yemek kaşığı un, 1 litre içme suyu, sızma zeytinyağı",
                    "badge_text": "ASLA KARARMAZ!"
                },
                {
                    "title": "Derin Dondurucuda Sebzeler Neden Buzlanır ve Kokar? Kışlık Saklama Rehberi (Şoklama Tekniği)",
                    "format": "Uzun Video (14 dk) + 3 Shorts",
                    "target_views": "35.000 - 90.000+",
                    "why_it_works": "Küçük Enginar Kışa Hazırlık (36.2B) ve Yazlık Pırasa Hazırlığı (1.2B) videolarının kanıtladığı en büyük arama trafiği alanı.",
                    "gastrobiologist_angle": "Yavaş donmada oluşan büyük buz kristallerinin sebze hücre duvarını patlatması vs. şok haşlama (blanching) ile enzim aktivitesinin durdurulması.",
                    "hook_sentence": "Buzluktan çıkardığınız sebzeler poşet kokuyor ve eriyince sünger gibi mi oluyor? Sebebi hücre zarının çatlaması!",
                    "related_past_video": "Küçük Dolmalık Enginar - Kışa Hazırlık (36.2B)",
                    "suggested_ingredients": "Taze fasulye, bezelye, bamya, kapya biber, kaynar şoklama suyu, buzlu su kabı, kilitli buzdolabı poşeti",
                    "badge_text": "BUZLUK KOKUSUNA SON!"
                },
                {
                    "title": "90 Bin Kişinin İzlediği Enginar Ayıklama Tekniği — 45 Saniyelik Hızlı Özet!",
                    "format": "YouTube Shorts (45 sn)",
                    "target_views": "20.000 - 75.000+ Shorts",
                    "why_it_works": "Mevcut 90.8B'lik videonun en can alıcı bıçak darbesini 45 saniyeye indirip 'İlgili Video' olarak uzun videoya bağlamak en hızlı abone getiren yöntemdir.",
                    "gastrobiologist_angle": "Enginarın kılçık (çiçek tablası) dokusunun kaşık ucuyla lif yönüne göre tek seferde sıyrılması.",
                    "hook_sentence": "Dolmalık enginarı oyarken yarısını çöpe atmayın! 45 saniyede kılçığını sıfır ziyanla temizliyoruz.",
                    "related_past_video": "Büyük Dolmalık Enginar Nasıl Ayıklanır/Temizlenir (90.8B)",
                    "suggested_ingredients": "Büyük dolmalık enginar, limonlu su, keskin bıçak, oyma kaşığı",
                    "badge_text": "45 SN'DE ENGİNAR!"
                },
                {
                    "title": "Yaprak Bezelye, Bakla ve Bamya Kılçığı Tek Hareketle Nasıl Ayıklanır & Pişirilir?",
                    "format": "Uzun Video (11 dk) + 1 Shorts",
                    "target_views": "15.000 - 40.000+",
                    "why_it_works": "Sultani/Yaprak Bezelye (1.8B) videosunun arama başarısını bakla ve bamya (salyalanmadan pişirme) ile büyütür.",
                    "gastrobiologist_angle": "Bamyanın müsilaj (salya) dokusunun limon tuzu/sirke pH dengesi ve konik kesimle kontrol altına alınması.",
                    "hook_sentence": "Bamya ve bakla pişirirken dağılmasına son: Tek bıçak darbesiyle ayıklama ve lokanta kıvamı!",
                    "related_past_video": "Sultani / Yaprak Bezelye Nasıl Ayıklanır (1.8B)",
                    "suggested_ingredients": "500 gr sultani bezelye, bakla veya bamya, yarım limon suyu, 4 yemek kaşığı zeytinyağı, 1 kuru soğan, kaya tuzu",
                    "badge_text": "SALYALANMADAN PİŞER!"
                }
            ]

        return {
            "agent_name": "Kanal & Trend Fırsat Ajanı",
            "source": "Gastrobiyolog Kanal Veri Motoru (@kraliceninrenkleri)",
            "strategy_summary": (
                f"'{season_or_focus}' odağında kanalın 227.892 toplam izlenmesinin %75'ini getiren "
                "'Nasıl Hazırlanır / Temizlenir + Gastrobiyolog Püf Noktası' formülü uygulandı. "
                "Bu 4 içerik mevcut 914 aboneyi en hızlı şekilde 1.000+ üzerine taşıyacak arama hacmine sahip."
            ),
            "opportunities": opps
        }

    # =========================================================================
    # AJAN 2: TARİF & SHORTS SENARYO AJANI (GASTROBİYOLOG MODLU + TUTARLILIK KORUMALI)
    # =========================================================================
    def run_script_agent(
        self,
        dish_name: str,
        ingredients: str = "",
        key_secret: str = "",
        include_mulayim: bool = True
    ) -> Dict[str, Any]:
        ctx = self._resolve_recipe_context(dish_name, ingredients, key_secret)
        dish = ctx["dish"]
        category = ctx["category"]
        ing_text = ctx["ingredients"]
        secret_text = ctx["secret"]
        consistency_notice = ctx["consistency_notice"]

        sys_prompt = (
            "Sen 'Kraliçenin Renkleri' YouTube kanalının Tarif & Shorts Senaryo Ajanısın. "
            "Sunucu samimi, güler yüzlü bir 'Gastrobiyolog'. "
            "KRİTİK KURAL: Sadece verilen Yemek/Konu ve ona ait gerçek malzemelerden bahset; asla başka bir yemeğin malzemesini (kabak, kıyma, enginar vb.) karıştırma! "
            "Sadece geçerli JSON döndür. Alanlar: "
            "dish_name, hook_first_15s, gastrobiologist_box (title, explanation), "
            "long_video_flow (list of objects: timestamp, section, camera_angle, narration), "
            "shorts_script_1 (title, duration, hook, steps, cta), "
            "shorts_script_2 (title, duration, hook, steps, cta), "
            "mulayim_cameo_tip."
        )
        user_prompt = (
            f"Yemek/Konu: {dish}\n"
            f"Malzemeler: {ing_text}\n"
            f"Özel Püf Noktası: {secret_text}\n"
            f"Mülayim (Kedi) Sürprizi Olsun mu: {include_mulayim}\n"
            "Lütfen izleyiciyi ilk 15 saniyede videoya kilitleyen 1 Uzun Video akışı ve aynı çekimden çıkacak 2 Viral Shorts senaryosu üret. Sadece JSON döndür."
        )
        ai_res = self._call_gemini_json(sys_prompt, user_prompt)
        if ai_res and "long_video_flow" in ai_res:
            ai_res["source"] = "Gemini 4 Hydrogen AI"
            ai_res["resolved_ingredients"] = ing_text
            ai_res["resolved_secret"] = secret_text
            ai_res["consistency_notice"] = consistency_notice
            return ai_res

        # Kategoriye özel doğru sahne anlatımları (asla başka tariften kelime sızdırmaz!)
        category_scripts: Dict[str, Dict[str, str]] = {
            "bakliyat": {
                "prep_title": "Bakliyat Seçimi, Yıkama & Islatma Tekniği",
                "prep_narration": (
                    f"\"İlk adımımız doğru malzeme hazırlığı. Kullanacağımız malzemeler: {ing_text}. "
                    "Önce taneleri ayıklayıp soğuk sudan geçiriyoruz, ardından kaba alıp üzerini 3 parmak geçecek kadar "
                    "ılık su ekleyerek ıslatma aşamasına geçiyoruz.\""
                ),
                "gastro_title": "Gastrobiyolog Sırrı: Gaz Yapan Şekerleri Parçalama & Kabuk Attırmama",
                "gastro_narration": (
                    f"\"İşte herkesin hata yaptığı an burası! Bir Gastrobiyolog olarak söylüyorum; {secret_text}. "
                    "Islatma suyunu mutlaka döküp taze suyla haşladığımızda ve yüzeye çıkan köpükleri aldığımızda "
                    "hem kabukları dağılmaz hem de mideyi asla rahatsız etmez.\""
                ),
                "cook_narration": (
                    "\"Bakın orta-kısık ateşte köpüğünü alarak haşladığımızda her bir tane pamuk gibi yumuşadı ama hiçbiri "
                    "dağılmadı! İsterseniz hemen pişirin, isterseniz porsiyonlayıp derin dondurucuya atın.\""
                ),
                "gastro_box_desc": (
                    f"{dish} hazırlarken {secret_text} adımı kritiktir. Bakliyatların kabuğundaki gaz yapan karmaşık şekerler "
                    "(oligosakkaritler) ılık ıslatma suyuna geçer; bu suyu döküp taze su ve kimyonla haşladığımızda sindirimi "
                    "son derece kolay, lokum gibi bakliyatlar elde ederiz."
                ),
                "shorts_step1": "3-15 sn: Bakliyatları cam kaseye boşaltıp ılık su + karbonat ekleme anını yakın çekimde gösterin.",
                "related_outro": "Pirinç Türlerini Tanıyalım ve Tane Tane Pilav rehberlerimize"
            },
            "pilav": {
                "prep_title": "Pirinç / Bulgur Seçimi & Nişasta Yıkama Tekniği",
                "prep_narration": (
                    f"\"Malzemelerimiz hazır: {ing_text}. Tane tane kıvamın yarısı daha ocağı açmadan tezgâhta başlar. "
                    "Taneleri kırmadan nazikçe yıkayıp yüzey nişastasını arındırıyoruz.\""
                ),
                "gastro_title": "Gastrobiyolog Sırrı: Nişasta Dengesi & Kavurma Bilimi",
                "gastro_narration": (
                    f"\"Bir Gastrobiyolog gözüyle kritik nokta tam burası: {secret_text}. "
                    "Her bir tanenin etrafı yağla kaplanıp şeffaflaştığında suyu çekse bile birbirine yapışıp lapa olmaz.\""
                ),
                "cook_narration": (
                    "\"Sıcak suyumuzu tam ölçüde ekledik, göz göz olup suyunu çektikten sonra kapağını hiç açmadan "
                    "15 dakika demlendirdik. İşte tane tane dökülen o muhteşem kıvam!\""
                ),
                "gastro_box_desc": (
                    f"{dish} yaparken {secret_text} adımı nişasta jelatinleşmesini kontrol eder; taneler suyu dengeli emer ve "
                    "birbirine yapışmadan parlak, tane tane kalır."
                ),
                "shorts_step1": "3-15 sn: Pirinç/bulgur yıkama suyunun bulanıktan berrak hale geçişini ve tereyağında kavurma cızırtısını gösterin.",
                "related_outro": "21 bin izlenen Tosya Sarıkılçık Pilavı videomuza"
            },
            "sakatat_et": {
                "prep_title": "Et / Sakatat Seçimi, Zar Soyma & Doğrama Tekniği",
                "prep_narration": (
                    f"\"Malzemelerimiz: {ing_text}. Sakatat ve et yemeklerinde lezzetin sırrı doğru temizleme ve eşit doğramadır. "
                    "Bakın zarını tek seferde sıyırıp etin lif dokusunu hiç zedelemeden hazırlıyoruz.\""
                ),
                "gastro_title": "Gastrobiyolog Sırrı: Mühürleme Sıcaklığı & Tuz Zamanlaması",
                "gastro_narration": (
                    f"\"İşte etin sertleşip sertleşmeyeceğini belirleyen an: {secret_text}. "
                    "Tava yeterince kızgın olduğunda Maillard reaksiyonu başlar, et suyunu içine hapseder ve lokum gibi pişer.\""
                ),
                "cook_narration": (
                    "\"Bakın tavada tek damla suyunu salıp haşlanmadan, dışı hafif mühürlü içi pamuk gibi pişti. "
                    "Tuzu ve baharatını da tam ocaktan alırken ekliyoruz!\""
                ),
                "gastro_box_desc": (
                    f"{dish} hazırlarken {secret_text} kuralı protein dokusunun sertleşmesini önler ve etin kendi lezzet suyunu "
                    "içinde tutmasını sağlar."
                ),
                "shorts_step1": "3-15 sn: Zar soyma / doğrama anı ve kızgın tavada mühürleme cızırtısını (ASMR) yakın çekimde gösterin.",
                "related_outro": "21 bin izlenen İç Pilavlı Ciğer Sarma videomuza"
            },
            "sebze_hazirlik": {
                "prep_title": "Sebze Seçimi & Sıfır Ziyanla Ayıklama Tekniği",
                "prep_narration": (
                    f"\"Kanalımızın en sevilen kısmı: Malzemeyi doğru seçmek ve sıfır ziyanla ayıklamak. "
                    f"Malzemelerimiz: {ing_text}. Bıçağı doğru açıyla tutarak kılçık ve sert kısımları saniyeler içinde temizliyoruz.\""
                ),
                "gastro_title": "Gastrobiyolog Sırrı: Kararmayı & Hücre Parçalanmasını Önleme",
                "gastro_narration": (
                    f"\"İşte bir Gastrobiyolog olarak en çok dikkat ettiğim aşama: {secret_text}. "
                    "Bu adımı uyguladığınızda sebzeleriniz hem pırıl pırıl rengini korur hem de pişerken dağılmaz.\""
                ),
                "cook_narration": (
                    "\"Bakın rengi ilk anki gibi canlı kaldı, kıvamı ise tam lokanta usulü oldu. "
                    "Evinde yemek yapmayan kalmayacak diyorum ya, bu yöntemle ilk kez yapan bile harikalar yaratır!\""
                ),
                "gastro_box_desc": (
                    f"{dish} hazırlarken {secret_text} adımı sebzedeki enzim aktivitesini kontrol ederek renk, besin değeri ve doku kaybını önler."
                ),
                "shorts_step1": "3-15 sn: Sebze ayıklama / şoklama anını 2x hızda net yakın çekimde gösterin.",
                "related_outro": "90 bin izlenen Enginar Temizleme rehberimize"
            },
        }

        cfg = category_scripts.get(category, {
            "prep_title": "Malzeme Seçimi & Ön Hazırlık Aşaması",
            "prep_narration": (
                f"\"Önce malzemelerimizi tek tek tanıyalım: {ing_text}. "
                "Her malzemeyi ölçüsüyle ve doğru sırayla hazırladığımızda işin yarısı bitmiş demektir.\""
            ),
            "gastro_title": "Gastrobiyolog Sırrı (Kırılma Noktası)",
            "gastro_narration": (
                f"\"İşte yemeğin kıvamını belirleyen kırılma noktası: {secret_text}. "
                "Bu küçük mutfak bilimi detayı sayesinde yemeğiniz her seferinde tam tutar.\""
            ),
            "cook_narration": (
                "\"Bakın kıvamı tam istediğimiz gibi oturdu! Evinde yemek yapmayan kalmayacak diyordum ya, "
                "bu tam ölçüyle ilk kez deneyen bile mutfağının kraliçesi veya kralı olur!\""
            ),
            "gastro_box_desc": (
                f"{dish} hazırlarken {secret_text} adımı lezzetin ve dokunun dengeli oturmasını sağlar."
            ),
            "shorts_step1": "3-15 sn: Hazırlık aşamasını hızlı kesitlerle ve doğal mutfak sesleriyle gösterin.",
            "related_outro": "kanalımızın en popüler mutfak rehberlerine"
        })

        mulayim_note = (
            "Videonun hazırlık aşamasında veya tadım sonunda Mülayim'in (Müloş) mutfak kapısından kokuyu alıp "
            "baktığı 3 saniyelik tatlı bir kesit ekleyin: 'Mülayim bile kokusuna dayanamadı, onay verdi!' "
            "(İzleyiciler yorumlarda Mülayim'i sormayı çok seviyor, etkileşimi %40 artırır)."
            if include_mulayim else
            "Bu videoda doğrudan tezgah üstü yakın çekim (macro) dokulara odaklanın."
        )

        return {
            "agent_name": "Tarif & Shorts Senaryo Ajanı (Gastrobiyolog Modlu)",
            "source": "Gastrobiyolog Senaryo Motoru (Tutarlılık Denetimli)",
            "dish_name": dish,
            "resolved_ingredients": ing_text,
            "resolved_secret": secret_text,
            "consistency_notice": consistency_notice,
            "hook_first_15s": (
                f"\"[Yakın çekim: {dish} final kıvamı] "
                f"Eğer evde yaptığınız {dish} istediğiniz gibi tam kıvamında olmuyorsa, sebebi malzemeniz değil; "
                f"hazırlarken gözden kaçan küçücük bir mutfak bilimi detayı! Merhaba, Kraliçenin Renkleri'ne hoş geldiniz. "
                f"Bugün bir Gastrobiyolog gözüyle {secret_text} sırrını ve garantili tam ölçüsünü paylaşıyorum!\""
            ),
            "gastrobiologist_box": {
                "title": f"🔬 Gastrobiyolog Notu: {dish} Kıvam & Lezzet Bilimi",
                "explanation": cfg["gastro_box_desc"]
            },
            "long_video_flow": [
                {
                    "timestamp": "00:00 - 00:20",
                    "section": "Kanca (Hook) & Sonuç Gösterimi",
                    "camera_angle": "45 derece yakın çekim, kaşık/çatal ile kıvam testi",
                    "narration": f"\"Merhaba hanımlar, beyler! Hemen başlamadan önce size şu mükemmel sonucu göstermek istiyorum. Bugün mutfağımızda {dish} var ama bildiğiniz yöntemlerden çok farklı bir Gastrobiyolog püf noktasıyla!\""
                },
                {
                    "timestamp": "00:20 - 02:15",
                    "section": cfg["prep_title"],
                    "camera_angle": "Tezgah üstü kuşbakışı (Top-down) el çekimi",
                    "narration": cfg["prep_narration"]
                },
                {
                    "timestamp": "02:15 - 04:30",
                    "section": cfg["gastro_title"],
                    "camera_angle": "Kase/Tencere içi yakın çekim + Ekranda bilgi kutucuğu",
                    "narration": cfg["gastro_narration"]
                },
                {
                    "timestamp": "04:30 - 07:30",
                    "section": "Pişirme Süreci & Kıvam Kontrolü",
                    "camera_angle": "Orta plan + Buhar ve tencere sesi (ASMR etkisi)",
                    "narration": cfg["cook_narration"]
                },
                {
                    "timestamp": "07:30 - 09:00",
                    "section": "Sunum, Tadım & Abone Çağrısı",
                    "camera_angle": "Güler yüzlü sunum + Bitiş ekranı kartları",
                    "narration": f"\"Şimdi sonucu test etme zamanı! Eğer bu püf noktası işinize yaradıysa aşağıdan ücretsiz abone olmayı ve '{dish} denedim' diye yorum bırakmayı unutmayın. Ekrandaki {cfg['related_outro']} de mutlaka göz atın!\""
                }
            ],
            "shorts_script_1": {
                "title": f"{dish} Yaparken %90'ın Yaptığı Hata! (Gastrobiyolog Sırrı) #yemektarifleri",
                "duration": "42 Saniye",
                "hook": f"\"0-3 sn: {dish} hazırlarken bu hatayı yapıyorsanız istediğiniz sonucu alamazsınız!\"",
                "steps": [
                    cfg["shorts_step1"],
                    f"15-30 sn: '{secret_text}' püf noktasını ekranda büyük sarı yazı ile gösterin.",
                    "30-42 sn: Final kıvam testi ve tabağa servis anı."
                ],
                "cta": "\"Tam ölçüleri ve tüm detayları aşağıdaki 'İlgili Video' butonundaki uzun videomda, kanalıma abone olmayı unutmayın!\""
            },
            "shorts_script_2": {
                "title": f"1 Dakikada Garantili {dish} Ölçüsü ✨ Kaydet Lazım Olur! #pratiktarifler",
                "duration": "35 Saniye",
                "hook": f"\"0-3 sn: İlk kez yapanın bile tam tutturduğu {dish} yöntemi!\"",
                "steps": [
                    f"3-12 sn: Malzemeleri ({ing_text}) hızlı kesitlerle ekrana dizin.",
                    "12-25 sn: Tencereye birleşme ve pişirme anı.",
                    "25-35 sn: Mülayim'in (veya final tabağının) son sahnesi + ekranda malzeme listesi özeti."
                ],
                "cta": "\"Tarifi kaybetmemek için videoyu beğenin ve Kraliçenin Renkleri'ne abone olun!\""
            },
            "mulayim_cameo_tip": mulayim_note
        }

    # =========================================================================
    # AJAN 3: YOUTUBE SEO & ESKİ VİDEO KURTARMA AJANI
    # =========================================================================
    def run_seo_agent(
        self,
        dish_name: str,
        video_type: str = "Uzun Video",
        current_title: str = "",
        ingredients: str = "",
        key_secret: str = ""
    ) -> Dict[str, Any]:
        ctx = self._resolve_recipe_context(dish_name, ingredients, key_secret)
        dish = ctx["dish"]
        category = ctx["category"]
        vtype = (video_type or "Uzun Video").strip()
        ing_items = [i.strip() for i in ctx["ingredients"].split(",") if i.strip()]
        secret_note = ctx["secret"]

        sys_prompt = (
            "Sen 'Kraliçenin Renkleri' (@kraliceninrenkleri) YouTube kanalının SEO & Algoritma Ajanısın. "
            "KRİTİK KURAL: Sadece verilen Yemek/Konu ve kendi malzemeleriyle uyumlu SEO başlığı, açıklaması ve etiketler üret; başka tarifin malzemesini karıştırma! "
            "Sadece geçerli JSON döndür. Alanlar: "
            "dish_name, video_type, high_ctr_titles (list of 5 strings), "
            "seo_description (str), chapters (list of strings), pinned_comment (str), tags (list of 15 strings), "
            "shorts_hashtags (str)."
        )
        user_prompt = (
            f"Yemek/Konu: {dish}\n"
            f"Malzemeler: {ctx['ingredients']}\n"
            f"Püf Noktası: {secret_note}\n"
            f"Video Türü: {vtype}\n"
            f"Mevcut Başlık (varsa): {current_title}\n"
            "Lütfen YouTube Türkiye algoritması için 5 yüksek CTR başlığı, tam SEO açıklaması, zaman damgaları, sabit yorum ve 15 etiket üret. Sadece JSON döndür."
        )
        ai_res = self._call_gemini_json(sys_prompt, user_prompt)
        if ai_res and "high_ctr_titles" in ai_res:
            ai_res["source"] = "Gemini 4 Hydrogen AI"
            ai_res["rescue_list"] = RESCUE_VIDEOS
            ai_res["consistency_notice"] = ctx["consistency_notice"]
            return ai_res

        titles = [
            f"{dish} Nasıl Yapılır? (Gastrobiyologdan Asla Şaşmayan Tam Ölçü & Püf Noktası)",
            f"Yıllardır Yanlış Bilinen {dish} Sırrı! Bu Yöntemle Lokum Gibi Oluyor",
            f"Garantili {dish} Rehberi (Evde Yemek Yapmayan Kalmasın!)",
            f"{dish} — Dağılmadan, Tam Kıvamında Pişirmenin Bilimsel Püf Noktası!",
            f"Anneanne Usulü Gerçek {dish} Tarifi ✨ (Kraliçenin Renkleri Özel Ölçüsüyle)"
        ]
        if "shorts" in vtype.lower():
            titles = [
                f"{dish} Yaparken Bu Sırrı Biliyor muydunuz? 😍 #yemektarifleri #pratiktarifler",
                f"1 Dakikada Lokum Gibi {dish} Sırrı! (Kaydet Lazım Olur) ✨ #mutfaksırları",
                f"Gastrobiyologdan {dish} Püf Noktası! Asla Dağılmıyor 🌿 #kraliceninrenkleri",
                f"Evde En Kolay {dish} Yöntemi 🍲 (Tam Ölçü Yorumda!) #nefisyemektarifleri",
                f"Bunu Denemeden {dish} Yapmayın! Sonuç Muhteşem 👌 #keşfet #yemek"
            ]

        prep_chapter = {
            "bakliyat": "02:15 Bakliyat Islatma, Karbonat/Kimyon Dengesi ve Gaz Önleme",
            "pilav": "02:15 Pirinç/Bulgur Yıkama, Nişasta Arındırma ve Kavurma",
            "sakatat_et": "02:15 Zar Temizleme, Doğrama ve Yüksek Isıda Mühürleme",
            "sebze_hazirlik": "02:15 Pratik Ayıklama / Doğrama ve Kararma Önleme Tekniği",
        }.get(category, "02:15 Ön Hazırlık ve Mutfak Püf Noktaları")

        chapters = [
            "00:00 Kıvam Gösterimi ve Gastrobiyolog Püf Noktası",
            f"00:45 {dish} İçin Gerekli Malzemeler ve Seçim Sırrı",
            prep_chapter,
            "04:30 Pişirme Aşaması ve Tam Kıvam Sırrı",
            "07:45 Servis, Doku Testi ve Saklama Önerisi"
        ]

        ing_bullets = "\n".join(f"• {item}" for item in ing_items)
        seo_desc = (
            f"{dish} nasıl yapılır, orijinal püf noktaları nelerdir? Kraliçenin Renkleri mutfağında bugün bir Gastrobiyolog "
            f"gözüyle tam ölçülü, garantili {dish} rehberini ve ({secret_note}) sırrını paylaşıyorum.\n\n"
            f"🔔 Kanalımıza ÜCRETSİZ Abone Olup Bildirim Ziline Basmayı Unutmayın:\n"
            f"👉 https://www.youtube.com/@kraliceninrenkleri?sub_confirmation=1\n\n"
            f"📸 Instagram'da Bizi Takip Edin:\n"
            f"👉 https://www.instagram.com/kraliceninrenkleri\n\n"
            f"📋 {dish.upper()} İÇİN MALZEMELER:\n"
            f"{ing_bullets}\n\n"
            f"🔬 GASTROBİYOLOG PÜF NOKTASI:\n"
            f"• {secret_note}\n\n"
            f"⏱️ VİDEO BÖLÜMLERİ (CHAPTERS):\n" +
            "\n".join(chapters) +
            "\n\n"
            f"#kraliceninrenkleri #{re.sub(r'[^a-zA-Z0-9ğüşıöçĞÜŞİÖÇ]', '', dish.split('—')[0].split('?')[0])[:28].lower()} #yemektarifleri #gastrobiyolog #mutfaksırları"
        )

        short_dish = dish.split("—")[0].split("(")[0].strip().lower()
        tags = [
            short_dish,
            f"{short_dish} tarifi",
            f"{short_dish} nasıl yapılır",
            f"{short_dish} püf noktası",
            "kraliçenin renkleri",
            "gastrobiyolog yemek tarifleri",
            "nefis yemek tarifleri",
            "pratik yemek tarifleri",
            "mutfak püf noktaları",
            "anne yemekleri",
            "ev yemekleri",
            "tam ölçülü tarifler",
            "kolay yemek tarifleri",
            "mutfak bilimi",
            "yemek kanalı"
        ]

        return {
            "agent_name": "YouTube SEO & Eski Video Kurtarma Ajanı",
            "source": "YouTube TR Yemek SEO Motoru (Tutarlılık Denetimli)",
            "dish_name": dish,
            "video_type": vtype,
            "resolved_ingredients": ctx["ingredients"],
            "consistency_notice": ctx["consistency_notice"],
            "high_ctr_titles": titles,
            "seo_description": seo_desc,
            "chapters": chapters,
            "pinned_comment": (
                f"👑 Mutfağımıza hoş geldiniz! {dish} yöntemini deneyecek olanlar yorumlara bir kalp bırakabilir mi? ❤️ "
                f"Takıldığınız her türlü mutfak ve pişirme sorusunu aşağıya yazabilirsiniz, tek tek cevaplıyorum. "
                f"1.000 abone ailemize katılmak için abone ol butonuna basmayı unutmayın!"
            ),
            "tags": tags,
            "shorts_hashtags": "#kraliceninrenkleri #yemektarifleri #mutfaksırları #pratiktarifler #evyemekleri",
            "rescue_list": RESCUE_VIDEOS
        }

    # =========================================================================
    # AJAN 4: THUMBNAIL (KAPAK) TASARIM & GÖRSEL ÜRETİM AJANI
    # =========================================================================
    def run_thumbnail_agent(
        self,
        dish_name: str,
        badge_text: str = "TAM ÖLÇÜ SIRRI!",
        sub_text: str = "GASTROBİYOLOG SIRRI",
        color_theme: str = "emerald_gold",
        generate_ai_image: bool = False
    ) -> Dict[str, Any]:
        dish = (dish_name or "Yeni Yemek Tarifi").strip()
        badge = (badge_text or "TAM ÖLÇÜ SIRRI!").strip().upper()
        sub = (sub_text or "GASTROBİYOLOG SIRRI").strip().upper()

        ai_image_b64: Optional[str] = None
        ai_image_mime: Optional[str] = None

        if generate_ai_image and GENAI_AVAILABLE and self.api_key:
            try:
                client = genai.Client(api_key=self.api_key)
                img_prompt = (
                    f"Professional YouTube food thumbnail photography of Turkish homemade '{dish}', "
                    "ultra appetizing, vibrant colors, warm natural kitchen lighting, shallow depth of field, "
                    "high contrast, space on the left side for bold text overlay, 16:9 aspect ratio, 4k food styling."
                )
                interaction = client.interactions.create(
                    model=self.image_model,
                    input=img_prompt,
                    response_modalities=["IMAGE"],
                )
                if getattr(interaction, "output_image", None):
                    ai_image_b64 = interaction.output_image.data
                    ai_image_mime = interaction.output_image.mime_type or "image/png"
            except Exception:
                ai_image_b64 = None

        concepts = [
            {
                "concept_name": "Konsept 1: Öncesi / Sonrası (Hata vs Doğru Teknik)",
                "main_text": badge,
                "secondary_text": sub,
                "visual_layout": "Sol tarafta kırmızı çarpı (❌) ile yapılan yaygın hata, sağ tarafta yeşil onay (✅) ile parlak, tam kıvamında yemek fotoğrafı.",
                "ctr_psychology": "Yemek izleyicisi 'Acaba ben yanlış mı yapıyorum?' merakıyla %45 daha fazla tıklar.",
                "recommended_colors": "Canlı Sarı (#FACC15) + Koyu Zümrüt/Siyah Kontur + Kırmızı Vurgu"
            },
            {
                "concept_name": "Konsept 2: Gastrobiyolog Otorite & Yakın Doku (Macro)",
                "main_text": "LOKUM KIVAMI!",
                "secondary_text": "1 KAŞIK EKLEYİN",
                "visual_layout": "Tabağın veya tencerenin dumanı üstünde çok yakın (macro) çekimi, köşede Kraliçenin Renkleri tacı ve 3 kelimelik dev başlık.",
                "ctr_psychology": "Mobil ekranda küçük görünürken bile yemeğin dokusu ve 3 kelimelik büyük yazı anında okunur.",
                "recommended_colors": "Altın Sarısı (#F59E0B) + Beyaz Başlık + Sıcak Mutfak Arka Planı"
            },
            {
                "concept_name": "Konsept 3: Süre & Kolaylık Garantisi",
                "main_text": "10 DAKİKADA!",
                "secondary_text": "ASLA ŞAŞMAZ",
                "visual_layout": "Hazırlanmış malzemenin pırıl pırıl tezgah üstü görünümü + süre rozeti.",
                "ctr_psychology": "Kanalın kanıtlanmış yüksek tıklama formülü.",
                "recommended_colors": "Zümrüt Yeşili (#10B981) + Krem/Beyaz Tipografi"
            }
        ]

        return {
            "agent_name": "Thumbnail (Kapak) & Görsel Ajanı",
            "dish_name": dish,
            "badge_text": badge,
            "sub_text": sub,
            "color_theme": color_theme,
            "ai_image_base64": ai_image_b64,
            "ai_image_mime": ai_image_mime,
            "concepts": concepts,
            "canva_and_canvas_tips": [
                "Kapak üzerinde asla 4 kelimeden fazla yazı kullanmayın (Video başlığını kapağa tekrar yazmayın).",
                "Yemeğin doygunluğunu (Saturation) %15, kontrastını %10 artırın; yemek fotoğrafları sıcak tonlarda çok daha fazla tıklanır.",
                "Sağ alt köşeyi boş bırakın (YouTube oraya video süre etiketini koyuyor)."
            ]
        }

    # =========================================================================
    # AJAN 5: HAFTALIK BÜYÜME & 1.000 ABONE TAKVİM KOORDİNATÖRÜ
    # =========================================================================
    def run_planner_agent(self, weekly_hours: int = 4, focus_pillar: str = "Sebze Ayıklama + Shorts Köprüsü") -> Dict[str, Any]:
        schedule = [
            {
                "day": "Pazartesi",
                "task_type": "SEO & Kanal İçi Köprü",
                "title": "Mevcut 5 Videonun Başlık & Bitiş Ekranı Güncellemesi (Çekim Yok!)",
                "duration_min": 25,
                "details": "90.8B izlenen Enginar Ayıklama videosunun bitiş ekranına Zeytinyağlı Enginar (316 izlenme) ve Enginar Dolması (1.4B) videolarını bağla. 3 yemek Shorts başlığını #keşfet'ten SEO başlığına çevir."
            },
            {
                "day": "Çarşamba",
                "task_type": "YouTube Shorts #1",
                "title": "Gastrobiyolog Püf Noktası Shorts (45 Saniye)",
                "duration_min": 40,
                "details": "Mutfakta yemek yaparken telefonla dikey 45 sn çekim: 'Bakliyatı / Pirinci hazırlarken yapılan 1 hata'. İlgili video olarak kanalın en popüler uzun videosunu bağla."
            },
            {
                "day": "Cuma",
                "task_type": "YouTube Shorts #2 (Mülayim & Mutfak)",
                "title": "Hafta Sonu Pratik Tarif veya Kışlık Saklama Sırrı Shorts",
                "duration_min": 40,
                "details": "Hafta sonu aramalarına giren hızlı bir meze, tatlı veya doğrama tekniği. Son 3 saniyede Mülayim sürprizi!"
            },
            {
                "day": "Pazar",
                "task_type": "Ana Uzun Video (10-12 dk)",
                "title": f"Haftanın Ana Videosu ({focus_pillar})",
                "duration_min": 120,
                "details": "Senaryo Ajanı ile hazırlanan ilk 15 sn kancalı, Gastrobiyolog bilgi kutucuklu ve yüksek CTR kapaklı ana tarif/rehber yayını."
            }
        ]

        return {
            "agent_name": "Haftalık Büyüme & 1.000 Abone Takvim Koordinatörü",
            "current_subscribers": CHANNEL_PROFILE["subscribers"],
            "target_subscribers": CHANNEL_PROFILE["target_subscribers"],
            "remaining_subscribers": CHANNEL_PROFILE["remaining_for_monetization_milestone"],
            "weekly_hours_budget": weekly_hours,
            "focus_pillar": focus_pillar,
            "sprint_milestones": SPRINT_PLAN_1000_SUBS,
            "weekly_schedule": schedule
        }
