"""
Kraliçenin Renkleri (@kraliceninrenkleri) — 5 Uzman AI YouTube Ajanı
Google GenAI SDK (`google-genai` >= 3.5.0, `client.interactions.create` + `gemini-4-hydrogen` / `gemini-nano-banana-2.1`)
ve çevrimdışı/anında çalışan zengin Gastrobiyolog kural motoru desteğiyle çalışır.
"""

import json
import os
import re
from typing import Dict, Any, List, Optional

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
            "mode": "Gemini 4 Hydrogen Canlı AI + Gastrobiyolog Motoru" if self.api_key else "Akıllı Gastrobiyolog Şablon & Veri Motoru (API Anahtarı İsteğe Bağlı)"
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
            # Clean markdown code fences if present
            cleaned = re.sub(r"^```(?:json)?\s*", "", raw_text)
            cleaned = re.sub(r"\s*```$", "", cleaned).strip()
            return json.loads(cleaned)
        except Exception:
            return None

    # =========================================================================
    # AJAN 1: KANAL & TREND FIRSAT AJANI
    # =========================================================================
    def run_trend_agent(self, season_or_focus: str = "Kışlık Hazırlık & Sebze Ayıklama", extra_note: str = "") -> Dict[str, Any]:
        sys_prompt = (
            "Sen 'Kraliçenin Renkleri' (@kraliceninrenkleri) YouTube yemek kanalının Kanal & Trend Fırsat Ajanısın. "
            "Kanal sahibi bir Gastrobiyolog. Kanalda 912 abone var, Büyük Dolmalık Enginar Ayıklama 90.000, "
            "Küçük Enginar Ayıklama 36.000, Tosya Pirinç Pilavı 21.000, İç Pilavlı Ciğer Sarma 20.000, Pirinç Türleri 10.000 izlendi. "
            "Sadece geçerli bir JSON objesi döndür. Alanlar: "
            "agent_name (str), strategy_summary (str), opportunities (list of objects with: title, format, target_views, why_it_works, gastrobiologist_angle, hook_sentence, related_past_video)."
        )
        user_prompt = (
            f"Odak / Mevsim: {season_or_focus}\n"
            f"Ek Not: {extra_note or '1000 aboneye ulaşmak için kalan 88 aboneyi en hızlı getirecek yüksek arama hacimli konular'}\n"
            "Lütfen bu odak için 4 adet nokta atışı video fırsatı üret. JSON dışında hiçbir metin yazma."
        )
        ai_res = self._call_gemini_json(sys_prompt, user_prompt)
        if ai_res and "opportunities" in ai_res:
            ai_res["source"] = "Gemini 4 Hydrogen AI"
            return ai_res

        # Zengin yerel Gastrobiyolog analiz motoru
        focus_lower = (season_or_focus or "").lower()
        if "pilav" in focus_lower or "bakliyat" in focus_lower or "pirinç" in focus_lower:
            opps = [
                {
                    "title": "Nohut ve Kuru Fasulye Gaz Yapmadan Nasıl Haşlanır? (Gastrobiyologdan Kimya Sırrı)",
                    "format": "Uzun Video (10 dk) + 2 Shorts",
                    "target_views": "25.000 - 60.000+",
                    "why_it_works": "Pirinç Türleri (10B) ve Pilav (21B) videolarını izleyen kitle temel bakliyat rehberlerini çok arıyor.",
                    "gastrobiologist_angle": "Bakliyatlardaki oligosakkaritlerin (gaz yapan şekerlerin) ıslatma suyundaki karbonat/kimyon ve sıcaklık değişimiyle parçalanma mekanizması.",
                    "hook_sentence": "Kuru fasulyeyi geceden suya koyarken yaptığınız tek bir hata hem kabuğunu attırıyor hem de gaz yapıyor!",
                    "related_past_video": "Tosya Sarıkılçık Pirinci ile Kavurma Pilav (21B)"
                },
                {
                    "title": "Bulgur Türlerini Tanıyalım & Asla Lapa Olmayan Meyhane Pilavı Sırrı",
                    "format": "Uzun Video (11 dk) + 1 Shorts",
                    "target_views": "15.000 - 35.000+",
                    "why_it_works": "'Pirinç Türlerini Tanıyalım' videosunun (10.200 izlenme) doğrudan devam serisi.",
                    "gastrobiologist_angle": "Siyez, firik, başbaşı ve taş değirmen bulgurunun lif yapısı ve su çekme katsayıları.",
                    "hook_sentence": "Her bulgurla aynı pilav yapılmaz! Hangi bulgur kaç bardak su çeker, 1 dakikada öğrenin.",
                    "related_past_video": "Pirinç Türlerini Tanıyalım (10B)"
                },
                {
                    "title": "Düdüklüde 8 Dakika Pilavından Sonra: 10 Dakikada Tane Tane İç Pilav!",
                    "format": "Shorts + Uzun Video",
                    "target_views": "12.000 - 30.000+",
                    "why_it_works": "Hem '8 Dakikada Düdüklüde Pilav' (3.3B) hem 'İç Pilavlı Ciğer Sarma' (20B) kitlesini birleştirir.",
                    "gastrobiologist_angle": "Kuş üzümü ve dolmalık fıstığın şeker/yağ dengesinin pirinç nişastasıyla etkileşimi.",
                    "hook_sentence": "Tencere başında yarım saat beklemeye son: 10 dakikada lokanta usulü iç pilav yapıyoruz!",
                    "related_past_video": "8 dakikada Baldo Pirincinden Düdüklüde Pilav (3.3B)"
                },
                {
                    "title": "Pilavınız Neden Lapa Olur? 45 Saniyede Nişasta Testi",
                    "format": "YouTube Shorts (45 sn)",
                    "target_views": "10.000 - 50.000+ Shorts",
                    "why_it_works": "Hızlı abone kazandıran merak odaklı mutfak bilimi Shorts formatı.",
                    "gastrobiologist_angle": "Amiloz ve amilopektin oranı: Sıcak su vs soğuk su ile pirinç yıkama farkı.",
                    "hook_sentence": "Pirinci sıcak suyla mı yıkıyorsunuz soğuk suyla mı? İşte pilavı lapa yapan asıl sebep!",
                    "related_past_video": "Tosya Sarıkılçık Pirinci ile Kavurma Pilav (21B)"
                }
            ]
        elif "et" in focus_lower or "sakatat" in focus_lower or "yöresel" in focus_lower:
            opps = [
                {
                    "title": "Arnavut Ciğeri Neden Sertleşir? Zar Soyma, Doğrama ve Unlama Sırrı (Pamuk Gibi Ciğer)",
                    "format": "Uzun Video (9 dk) + 2 Shorts",
                    "target_views": "30.000 - 80.000+",
                    "why_it_works": "Kanalda İç Pilavlı Ciğer Sarma (20B) ve Sakatat Kavurma (2.7B) çok seviliyor; ciğer temizleme ve pişirme araması yıl boyu zirvede.",
                    "gastrobiologist_angle": "Karaciğer dokusunun protein koagülasyonu (pıhtılaşma) sıcaklığı ve yıkama yapılmaması gerektiğinin bilimsel nedeni.",
                    "hook_sentence": "Ciğeri pişirmeden önce yıkıyorsanız kendi elinizle sertleştiriyorsunuz demektir! Gelin bir Gastrobiyolog gözüyle doğrusunu yapalım.",
                    "related_past_video": "İç Pilavlı Ciğer Sarma / Gömlek Sarma (20B)"
                },
                {
                    "title": "Kokmayan ve Lokum Gibi Pişen İşkembe & Paça Temizleme / Pişirme Rehberi",
                    "format": "Uzun Video (12 dk)",
                    "target_views": "20.000 - 50.000+",
                    "why_it_works": "Sakatat kategorisinde 'nasıl temizlenir' araması, enginar temizleme (90B) ile aynı arama psikolojisine sahip.",
                    "gastrobiologist_angle": "Kolajen dokunun jelatine dönüşme süresi ve doğal probiyotik/asidik terbiye dengesi.",
                    "hook_sentence": "Evde lokanta usulü, sıfır kokulu kolajen deposu çorba yapmanın bilimsel püf noktası!",
                    "related_past_video": "Sakatat Kavurma / Ciğer-Dalak-Yürek (2.7B)"
                },
                {
                    "title": "Mühürleme Hatası! Et Kavurma Yaparken Suyunu Salmaması İçin 3 Kural",
                    "format": "YouTube Shorts (50 sn)",
                    "target_views": "15.000 - 45.000+ Shorts",
                    "why_it_works": "Et Kavurma videosuna (2.8B) doğrudan trafik ve yeni abone çeker.",
                    "gastrobiologist_angle": "Maillard reaksiyonu için tava ısısı ve tuzun ozmoz etkisiyle etin suyunu dışarı çekme zamanlaması.",
                    "hook_sentence": "Etiniz kavrulmak yerine haşlanıp sert mi kalıyor? Tuzu attığınız dakikayı değiştirin!",
                    "related_past_video": "Et Kavurma / Kurban Kavurma (2.8B)"
                },
                {
                    "title": "Unutulmaya Yüz Tutmuş Anadolu Çorbası: Dar Hane & Pirpirim Aşı Serisi #2",
                    "format": "Uzun Video (10 dk)",
                    "target_views": "8.000 - 20.000+",
                    "why_it_works": "Pirpirim Aşı (3.3B) ve Dar Hane Çorbası (1.6B) sadık bir yöresel mutfak izleyicisi oluşturdu.",
                    "gastrobiologist_angle": "Fermente tarhana ve yabani semizotunun (Omega-3 deposu) besin değerini kaybetmeden pişirilmesi.",
                    "hook_sentence": "Anneannelerimizin şifa niyetine pişirdiği, bugün çoğu kişinin adını bile unuttuğu bir hazine!",
                    "related_past_video": "Pirpirim Aşı (3.3B)"
                }
            ]
        else:
            opps = [
                {
                    "title": "Enginar, Kereviz ve Ayva Soyarken Asla Kararmaması İçin Gastrobiyolog Sırrı! (Buzluk & Zeytinyağlı)",
                    "format": "Uzun Video (12 dk) + 2 Viral Shorts",
                    "target_views": "40.000 - 100.000+",
                    "why_it_works": "Kanalın 90.000 ve 36.000 izlenen iki şampiyon videosu Enginar Ayıklama! Bu kitle 'Kereviz ve Enginar Kararmadan Nasıl Saklanır?' videosuna anında tıklayacaktır.",
                    "gastrobiologist_angle": "Polifenol oksidaz enziminin oksijenle temasını kesen asidik (limon/C vitamini) ve unlu su emülsiyonunun hücre düzeyinde çalışma prensibi.",
                    "hook_sentence": "90 bin kişinin izlediği enginar videomuzdan sonra en çok sorulan soru: Limondan bile etkili kararma önleyici sırrı açıklıyorum!",
                    "related_past_video": "Büyük Dolmalık Enginar Nasıl Ayıklanır/Temizlenir (90B)"
                },
                {
                    "title": "Derin Dondurucuda Sebzeler Neden Buzlanır ve Kokar? Kışlık Saklama Rehberi (Şoklama Tekniği)",
                    "format": "Uzun Video (14 dk) + 3 Shorts",
                    "target_views": "35.000 - 90.000+",
                    "why_it_works": "Küçük Enginar Kışa Hazırlık (36B) ve Yazlık Pırasa Hazırlığı (1.2B) videolarının kanıtladığı en büyük arama trafiği alanı.",
                    "gastrobiologist_angle": "Yavaş donmada oluşan büyük buz kristallerinin sebze hücre duvarını patlatması vs. şok haşlama (blanching) ile enzim aktivitesinin durdurulması.",
                    "hook_sentence": "Buzluktan çıkardığınız sebzeler poşet kokuyor ve eriyince sünger gibi mi oluyor? Sebebi hücre zarının çatlaması!",
                    "related_past_video": "Küçük Dolmalık Enginar - Kışa Hazırlık (36B)"
                },
                {
                    "title": "90 Bin Kişinin İzlediği Enginar Ayıklama Tekniği — 45 Saniyelik Hızlı Özet!",
                    "format": "YouTube Shorts (45 sn)",
                    "target_views": "20.000 - 75.000+ Shorts",
                    "why_it_works": "Mevcut 90B'lik videonun en can alıcı bıçak darbesini 45 saniyeye indirip 'İlgili Video' olarak uzun videoya bağlamak en hızlı abone getiren yöntemdir.",
                    "gastrobiologist_angle": "Enginarın kılçık (çiçek tablası) dokusunun kaşık ucuyla lif yönüne göre tek seferde sıyrılması.",
                    "hook_sentence": "Dolmalık enginarı oyarken yarısını çöpe atmayın! 45 saniyede kılçığını sıfır ziyanla temizliyoruz.",
                    "related_past_video": "Büyük Dolmalık Enginar Nasıl Ayıklanır/Temizlenir (90B)"
                },
                {
                    "title": "Yaprak Bezelye, Bakla ve Bamya Kılçığı Tek Hareketle Nasıl Ayıklanır & Pişirilir?",
                    "format": "Uzun Video (11 dk) + 1 Shorts",
                    "target_views": "15.000 - 40.000+",
                    "why_it_works": "Sultani/Yaprak Bezelye (1.8B) videosunun arama başarısını bakla ve bamya (salyalanmadan pişirme) ile büyütür.",
                    "gastrobiologist_angle": "Bamyanın müsilaj (salya) dokusunun limon tuzu/sirke pH dengesi ve konik kesimle kontrol altına alınması.",
                    "hook_sentence": "Bamya ve bakla pişirirken dağılmasına son: Tek bıçak darbesiyle ayıklama ve lokanta kıvamı!",
                    "related_past_video": "Sultani / Yaprak Bezelye Nasıl Ayıklanır (1.8B)"
                }
            ]

        return {
            "agent_name": "Kanal & Trend Fırsat Ajanı",
            "source": "Gastrobiyolog Kanal Veri Motoru (@kraliceninrenkleri)",
            "strategy_summary": (
                f"'{season_or_focus}' odağında kanalın 226.475 toplam izlenmesinin %75'ini getiren "
                "'Nasıl Ayıklanır / Temizlenir + Gastrobiyolog Püf Noktası' formülü uygulandı. "
                "Bu 4 içerik mevcut 912 aboneyi en hızlı şekilde 1.000+ üzerine taşıyacak arama hacmine sahip."
            ),
            "opportunities": opps
        }

    # =========================================================================
    # AJAN 2: TARİF & SHORTS SENARYO AJANI (GASTROBİYOLOG MODLU)
    # =========================================================================
    def run_script_agent(
        self,
        dish_name: str,
        ingredients: str = "",
        key_secret: str = "",
        include_mulayim: bool = True
    ) -> Dict[str, Any]:
        dish = (dish_name or "Kousa b'Laban — Lübnan Usulü Yoğurtlu Kabak Dolması").strip()
        ing_text = (ingredients or "1 kg 250 gr dolmalık kabak, 400-450 gr az yağlı dana kıyma, 1 çay bardağı çam fıstığı, 1 yemek kaşığı tereyağı, kaya tuzu, sarımsaklı sıcak yoğurt sosu").strip()
        secret_text = (key_secret or "Kabakları oyarken ve kızartırken çatlamasını engellemek için kaya tuzuna bandırıp bekletmek ve kendi 1 cm kapaklarıyla kapatmak").strip()

        sys_prompt = (
            "Sen 'Kraliçenin Renkleri' YouTube kanalının Tarif & Shorts Senaryo Ajanısın. "
            "Sunucu samimi, güler yüzlü bir 'Gastrobiyolog' ("
            "'Evinde yemek yapmayan kalmayacak! Kimse mutfağının kraliçesi olarak doğmuyor' mottosuyla konuşuyor). "
            "Ayrıca kanalın maskotu tatlı kedisi 'Mülayim' (Müloş) var. "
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
            return ai_res

        mulayim_note = (
            "Videonun hazırlık aşamasında veya tadım sonunda Mülayim'in (Müloş) mutfak kapısından kokuyu alıp "
            "baktığı 3 saniyelik tatlı bir kesit ekleyin: 'Mülayim bile kokusuna dayanamadı, onay verdi!' "
            "(İzleyiciler yorumlarda Mülayim'i sormayı çok seviyor, etkileşimi %40 artırır)."
            if include_mulayim else
            "Bu videoda doğrudan tezgah üstü yakın çekim (macro) dokulara odaklanın."
        )

        return {
            "agent_name": "Tarif & Shorts Senaryo Ajanı (Gastrobiyolog Modlu)",
            "source": "Gastrobiyolog Senaryo Motoru",
            "dish_name": dish,
            "hook_first_15s": (
                f"\"[Yakın çekim: {dish} tabağa konurken çıkan duman/parlak kıvam] "
                f"Eğer evde yaptığınız {dish} dışarıdakiler gibi tam kıvamında olmuyorsa, sebebi malzemeniz değil; "
                f"pişirirken gözden kaçan küçücük bir mutfak bilimi detayı! Merhaba, Kraliçenin Renkleri'ne hoş geldiniz. "
                f"Bugün bir Gastrobiyolog gözüyle {secret_text} sırrını ve garantili tam ölçüsünü paylaşıyorum!\""
            ),
            "gastrobiologist_box": {
                "title": f"🔬 Gastrobiyolog Notu: {dish} Kıvam & Lezzet Bilimi",
                "explanation": (
                    f"{dish} hazırlarken {secret_text} adımı kritiktir. Hücre dokusunun suyunu kaybetmeden "
                    f"lezzeti içine hapsetmesi için tuz ve asit (limon/zeytinyağı) zamanlamasını doğru yaptığımızda "
                    f"hem rengi pırıl pırıl kalır hem de besin değeri korunur."
                )
            },
            "long_video_flow": [
                {
                    "timestamp": "00:00 - 00:20",
                    "section": "Kanca (Hook) & Sonuç Gösterimi",
                    "camera_angle": "45 derece yakın çekim, çatal/kaşıkla kıvam testi",
                    "narration": f"\"Merhaba hanımlar, beyler! 'Merhaba ben geldim' demeden önce size şu kıvamı göstermek istiyorum. Bugün mutfağımızda {dish} var ama bildiğiniz tariflerden çok farklı bir püf noktasıyla!\""
                },
                {
                    "timestamp": "00:20 - 02:15",
                    "section": "Malzeme Seçimi & Ayıklama/Hazırlık Tekniği",
                    "camera_angle": "Tezgah üstü kuşbakışı (Top-down) el çekimi",
                    "narration": f"\"Kanalımızın en sevilen kısmı: Malzemeyi doğru seçmek ve sıfır ziyanla ayıklamak. Kullanacağımız malzemeler: {ing_text}. Bakın bıçağı şu açıyla tuttuğunuzda nasıl saniyeler içinde temizleniyor...\""
                },
                {
                    "timestamp": "02:15 - 04:30",
                    "section": "Gastrobiyolog Sırrı (Kırılma Noktası)",
                    "camera_angle": "Tencere/Tava içi yakın çekim + Ekranda bilgi kutucuğu",
                    "narration": f"\"İşte herkesin hata yaptığı an burası! Bir Gastrobiyolog olarak söylüyorum; burada {secret_text} uygularsanız yemeğiniz asla dağılmaz, kararmaz ve lokum gibi olur.\""
                },
                {
                    "timestamp": "04:30 - 07:30",
                    "section": "Pişirme Süreci & Kıvam Kontrolü",
                    "camera_angle": "Orta plan + Buhar ve sos sesi (ASMR etkisi)",
                    "narration": "\"Bakın suyunu nasıl dengeli çekti. Evinde yemek yapmayan kalmayacak diyordum ya, bu ölçüyle ilk kez yapan bile mutfağının kraliçesi veya kralı olur!\""
                },
                {
                    "timestamp": "07:30 - 09:00",
                    "section": "Sunum, Tadım & Abone Çağrısı",
                    "camera_angle": "Güler yüzlü sunum + Bitiş ekranı kartları",
                    "narration": f"\"Şimdi en sevdiğim an, tadım zamanı! Eğer bu püf noktası işinize yaradıysa aşağıdan ücretsiz abone olmayı ve '{dish} denedim' diye yorum bırakmayı unutmayın. Ekrandaki 90 bin izlenen Enginar rehberimize de mutlaka göz atın!\""
                }
            ],
            "shorts_script_1": {
                "title": f"{dish} Yaparken %90'ın Yaptığı Hata! (Gastrobiyolog Sırrı) #yemektarifleri",
                "duration": "42 Saniye",
                "hook": f"\"0-3 sn: {dish} yaparken bu hatayı yapıyorsanız lezzetin yarısı boşa gidiyor!\"",
                "steps": [
                    "3-15 sn: Doğrama/ayıklama anını 2x hızda gösterirken cızırtı veya bıçak sesini açık bırakın.",
                    f"15-30 sn: '{secret_text}' püf noktasını ekranda büyük sarı yazı ile gösterin.",
                    "30-42 sn: Tabağa servis anı ve çatal darbesiyle final kıvamı."
                ],
                "cta": "\"Tam ölçüleri ve tüm detayları aşağıdaki 'İlgili Video' butonundaki uzun videomda, kanalıma abone olmayı unutmayın!\""
            },
            "shorts_script_2": {
                "title": f"1 Dakikada Garantili {dish} Ölçüsü ✨ Kaydet Lazım Olur! #pratiktarifler",
                "duration": "35 Saniye",
                "hook": f"\"0-3 sn: İlk kez yapanın bile tam tutturduğu {dish} tarifi!\"",
                "steps": [
                    f"3-12 sn: Malzemeleri ({ing_text}) hızlı kesitlerle ekrana dizin.",
                    "12-25 sn: Tencereye birleşme ve sosun fokurdama anı.",
                    "25-35 sn: Mülayim'in (veya tabağın) son sahnesi + ekranda malzeme listesi özeti."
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
        dish = (dish_name or "Kousa b'Laban — Lübnan Usulü Yoğurtlu Kabak Dolması").strip()
        vtype = (video_type or "Uzun Video").strip()
        ing_items = [i.strip() for i in (ingredients or "1 kg 250 gr dolmalık sakız kabağı, 400-450 gr az yağlı dana kıyma, 1 çay bardağı çam fıstığı (veya ceviz/badem), 1 yemek kaşığı tereyağı, Çatlamayı önlemek için kaya tuzu, Sarımsaklı sıcak yoğurt sosu").split(",") if i.strip()]
        secret_note = (key_secret or "Kabakların oyarken ve kızartırken çatlamaması için tuza bandırma tekniği").strip()

        sys_prompt = (
            "Sen 'Kraliçenin Renkleri' (@kraliceninrenkleri) YouTube kanalının SEO & Algoritma Ajanısın. "
            "Türkiye YouTube yemek aramalarında en yüksek Tıklama Oranı (CTR) ve arama sıralaması getiren başlıklar, "
            "açıklamalar, zaman damgaları (chapters), sabit yorum ve etiketler üretirsin. "
            "Sadece geçerli JSON döndür. Alanlar: "
            "dish_name, video_type, high_ctr_titles (list of 5 strings), "
            "seo_description (str), chapters (list of strings), pinned_comment (str), tags (list of 15 strings), "
            "shorts_hashtags (str)."
        )
        user_prompt = (
            f"Yemek/Konu: {dish}\n"
            f"Video Türü: {vtype}\n"
            f"Mevcut Başlık (varsa): {current_title}\n"
            "Lütfen YouTube Türkiye algoritması için 5 yüksek CTR başlığı, tam SEO açıklaması, zaman damgaları, sabit yorum ve 15 etiket üret. Sadece JSON döndür."
        )
        ai_res = self._call_gemini_json(sys_prompt, user_prompt)
        if ai_res and "high_ctr_titles" in ai_res:
            ai_res["source"] = "Gemini 4 Hydrogen AI"
            ai_res["rescue_list"] = RESCUE_VIDEOS
            return ai_res

        titles = [
            f"{dish} Nasıl Yapılır? (Gastrobiyologdan Asla Şaşmayan Tam Ölçü & Püf Noktası)",
            f"Yıllardır Yanlış Bilinen {dish} Sırrı! Bu Yöntemle Lokum Gibi Oluyor",
            f"10 Dakikada Hazır! Lokanta Usulü {dish} Tarifi (Evde Yemek Yapmayan Kalmasın)",
            f"{dish} Ayıklama ve Pişirme Rehberi — Kararmadan, Dağılmadan Tam Kıvamında!",
            f"Anneanne Usulü Gerçek {dish} Tarifi ✨ (Kraliçenin Renkleri Özel Ölçüsüyle)"
        ]
        if "shorts" in vtype.lower():
            titles = [
                f"{dish} Yaparken Bu Sırrı Biliyor muydunuz? 😍 #yemektarifleri #pratiktarifler",
                f"1 Dakikada Lokum Gibi {dish} Sırrı! (Kaydet Lazım Olur) ✨ #mutfaksırları",
                f"Gastrobiyologdan {dish} Püf Noktası! Asla Dağılmıyor 🌿 #kraliceninrenkleri",
                f"Evde En Kolay {dish} Tarifi 🍲 (Tam Ölçü Yorumda!) #nefisyemektarifleri",
                f"Bunu Denemeden {dish} Yapmayın! Sonuç Muhteşem 👌 #keşfet #yemek"
            ]

        chapters = [
            "00:00 Kıvam Gösterimi ve Gastrobiyolog Püf Noktası",
            f"00:45 {dish} İçin Gerekli Malzemeler ve Seçim Sırrı",
            "02:15 Pratik Ayıklama / Doğrama Tekniği (Sıfır Ziyan)",
            "04:30 Pişirme Aşaması ve Dağılmama/Kararmama Sırrı",
            "07:45 Servis, Doku Testi ve Saklama Önerisi"
        ]

        ing_bullets = "\n".join(f"• {item}" for item in ing_items)
        seo_desc = (
            f"{dish} nasıl yapılır, orijinal püf noktaları nelerdir? Kraliçenin Renkleri mutfağında bugün bir Gastrobiyolog "
            f"gözüyle tam ölçülü, garantili {dish} tarifini ve ({secret_note}) sırrını paylaşıyorum.\n\n"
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
            f"#kraliceninrenkleri #{re.sub(r'[^a-zA-Z0-9ğüşıöçĞÜŞİÖÇ]', '', dish.split('—')[0]).lower()} #yemektarifleri #gastrobiyolog #mutfaksırları"
        )

        tags = [
            dish.lower(),
            f"{dish.lower()} tarifi",
            f"{dish.lower()} nasıl yapılır",
            f"{dish.lower()} nasıl ayıklanır",
            "kraliçenin renkleri",
            "gastrobiyolog yemek tarifleri",
            "nefis yemek tarifleri",
            "pratik yemek tarifleri",
            "kışlık hazırlıklar",
            "zeytinyağlı tarifler",
            "anne yemekleri",
            "tane tane pilav sırrı",
            "enginar nasıl temizlenir",
            "mutfak püf noktaları",
            "ev yemekleri"
        ]

        return {
            "agent_name": "YouTube SEO & Eski Video Kurtarma Ajanı",
            "source": "YouTube TR Yemek SEO Motoru",
            "dish_name": dish,
            "video_type": vtype,
            "high_ctr_titles": titles,
            "seo_description": seo_desc,
            "chapters": chapters,
            "pinned_comment": (
                f"👑 Mutfağımıza hoş geldiniz! {dish} tarifini deneyecek olanlar yorumlara bir kalp bırakabilir mi? ❤️ "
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
        badge_text: str = "ASLA KARARMIYOR!",
        sub_text: str = "GASTROBİYOLOG SIRRI",
        color_theme: str = "emerald_gold",
        generate_ai_image: bool = False
    ) -> Dict[str, Any]:
        dish = (dish_name or "Zeytinyağlı Enginar & Ayıklama").strip()
        badge = (badge_text or "ASLA KARARMIYOR!").strip().upper()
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
                "secondary_text": "SIFIR ZİYANLA",
                "visual_layout": "Temizlenmiş/hazırlanmış malzemenin pırıl pırıl tezgah üstü görünümü + kronometre/süre rozeti.",
                "ctr_psychology": "90.000 izlenen Enginar ve 8 Dakikada Düdüklüde Pilav videolarının kanıtlanmış yüksek tıklama formülü.",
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
                "Yemeğin doygunluğunu (Saturation) %15, kontrastını %10 artırın; yemek fotoğrafları sıcak tonlarda (sarı/kırmızı/yeşil) çok daha fazla tıklanır.",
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
                "details": "90B izlenen Enginar Ayıklama videosunun bitiş ekranına Zeytinyağlı Enginar (312 izlenme) ve Enginar Dolması (1.4B) videolarını bağla. 3 Shorts başlığını #keşfet'ten SEO başlığına çevir."
            },
            {
                "day": "Çarşamba",
                "task_type": "YouTube Shorts #1",
                "title": "Gastrobiyolog Püf Noktası Shorts (45 Saniye)",
                "duration_min": 40,
                "details": "Mutfakta yemek yaparken telefonla dikey 45 sn çekim: 'Pirinci / Sebzeyi hazırlarken yapılan 1 hata'. İlgili video olarak kanalın en popüler uzun videosunu bağla."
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
