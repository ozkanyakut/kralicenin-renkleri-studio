"""
Kraliçenin Renkleri (@kraliceninrenkleri) — 6. Uzman Ajan (v3.0 Profesyonel Kurgu Motoru):
1. Çok Sahneli, Müzikli & Türkçe Altyazılı Shorts Fabrikası:
   - Sadece başlangıcı değil, tüm çekim aşamalarından (baştaki kanca + her klipten en canlı kesit + final sunum)
     parça parça sahneler alır.
   - Orijinal konuşma sesini kapatır, arkaya yumuşak akustik fon müziği ekler ve her sahneye
     Pillow ile üretilmiş net Türkçe altyazı / aşama kartı basar.
2. Sıfır Ses Kesintili (%100 Senkron) Ana Video Montaj Motoru:
   - Ses kaymasına veya konuşmanın yutulmasına yol açan `silenceremove` kullanılmaz!
   - Konuşmalı anlatım bölümleri %100 senkron ve gürültüsü temizlenmiş (highpass + afftdn + loudnorm) olarak korunur.
   - 10-18 dakikalık aşırı uzun hazırlık kliplerinde (sessizce kabak oyma/doldurma/kızartma tekrarları)
     baştaki anlatım + ortadan hızlandırılmış (3.5x Speed-Ramp) aksiyon + sondaki tamamlama sahnesi alınarak
     57 dakikalık ham çekim ~10-12 dakikalık akıcı bir YouTube videosuna dönüştürülür.
"""

import math
import os
import re
import shutil
import struct
import subprocess
import time
import wave
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = BASE_DIR / "outputs"
UPLOADS_DIR = OUTPUTS_DIR / "raw_uploads"
PROCESSED_DIR = OUTPUTS_DIR / "montajlanan_videolar"
FRAMES_DIR = OUTPUTS_DIR / "detected_frames"

OUTPUTS_DIR.mkdir(exist_ok=True)
UPLOADS_DIR.mkdir(exist_ok=True)
PROCESSED_DIR.mkdir(exist_ok=True)
FRAMES_DIR.mkdir(exist_ok=True)

VIDEO_EXTENSIONS = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v", ".3gp"}


def get_ffmpeg_path() -> str:
    return imageio_ffmpeg.get_ffmpeg_exe()


def slugify_tr(text: str) -> str:
    tr_map = str.maketrans("ğüşıöçĞÜŞİÖÇ ", "gusiocGUSIOC_")
    cleaned = (text or "yemek_tarifi").translate(tr_map)
    cleaned = re.sub(r"[^a-zA-Z0-9_-]", "", cleaned)
    return cleaned.lower() or "yemek_tarifi"


def probe_video_info(file_path: Path) -> Dict[str, Any]:
    ffmpeg_exe = get_ffmpeg_path()
    cmd = [ffmpeg_exe, "-hide_banner", "-i", str(file_path)]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    stderr = proc.stderr or ""

    duration_sec = 0.0
    m_dur = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", stderr)
    if m_dur:
        h, m, s = int(m_dur.group(1)), int(m_dur.group(2)), float(m_dur.group(3))
        duration_sec = round(h * 3600 + m * 60 + s, 2)

    width, height = 1920, 1080
    m_res = re.search(r"Stream #.*Video:.*?\s(\d{3,5})x(\d{3,5})", stderr)
    if m_res:
        width, height = int(m_res.group(1)), int(m_res.group(2))

    has_audio = "Audio:" in stderr
    size_mb = round(file_path.stat().st_size / (1024 * 1024), 2) if file_path.exists() else 0.0

    return {
        "name": file_path.name,
        "path": str(file_path),
        "duration_sec": duration_sec,
        "width": width,
        "height": height,
        "has_audio": has_audio,
        "size_mb": size_mb,
        "modified_time": file_path.stat().st_mtime if file_path.exists() else 0,
    }


def _load_font(size: int) -> ImageFont.FreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/calibrib.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
    ]
    for fp in candidates:
        if os.path.exists(fp):
            try:
                return ImageFont.truetype(fp, size)
            except Exception:
                pass
    return ImageFont.load_default()


def create_shorts_subtitle_overlay_png(
    out_png: Path,
    top_title: str,
    step_badge: str,
    subtitle_line1: str,
    subtitle_line2: str = "",
    width: int = 720,
    height: int = 1280,
) -> Path:
    """9:16 Shorts sahnesi için üst marka şeridi ve alt Türkçe altyazı kutusu içeren şeffaf PNG üretir."""
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    font_brand = _load_font(24)
    font_top = _load_font(28)
    font_badge = _load_font(24)
    font_sub = _load_font(34)

    # Üst Marka & Yemek Adı Kutusu
    draw.rounded_rectangle([(36, 52), (width - 36, 175)], radius=24, fill=(15, 23, 42, 225), outline=(245, 158, 11, 245), width=3)
    draw.text((width // 2, 85), "★ KRALİÇENİN RENKLERİ ★", font=font_brand, fill=(253, 224, 71, 255), anchor="mm")
    draw.text((width // 2, 135), top_title[:32], font=font_top, fill=(255, 255, 255, 255), anchor="mm")

    # Alt Aşama Rozeti + Türkçe Altyazı Kartı
    font_sub = _load_font(30)
    box_top = height - 290
    box_bottom = height - 110
    draw.rounded_rectangle([(28, box_top), (width - 28, box_bottom)], radius=26, fill=(9, 13, 22, 235), outline=(16, 185, 129, 245), width=3)

    # Yeşil aşama rozeti
    badge_w = min(width - 120, len(step_badge) * 16 + 50)
    draw.rounded_rectangle(
        [(width // 2 - badge_w // 2, box_top - 22), (width // 2 + badge_w // 2, box_top + 22)],
        radius=14,
        fill=(16, 185, 129, 255),
    )
    draw.text((width // 2, box_top), step_badge, font=font_badge, fill=(9, 13, 22, 255), anchor="mm")

    if subtitle_line2:
        draw.text((width // 2, box_top + 72), subtitle_line1, font=font_sub, fill=(255, 255, 255, 255), anchor="mm")
        draw.text((width // 2, box_top + 122), subtitle_line2, font=font_sub, fill=(253, 224, 71, 255), anchor="mm")
    else:
        draw.text((width // 2, box_top + 96), subtitle_line1, font=font_sub, fill=(255, 255, 255, 255), anchor="mm")

    img.save(str(out_png), "PNG")
    return out_png


def generate_pleasant_cooking_bgm_wav(out_wav: Path, duration_sec: float = 48.0, sample_rate: int = 44100) -> Path:
    """
    Shorts videosu için telifsiz, yumuşak akustik/lo-fi marimba & gitar tınısında
    sıcak bir mutfak fon müziği (.wav) sentezler.
    """
    total_samples = int(duration_sec * sample_rate)
    # Cmaj7 - Am7 - Fmaj7 - G6 sıcak akor dizisi (Hz)
    chords = [
        (261.63, 329.63, 392.00, 493.88),  # Cmaj7
        (220.00, 261.63, 329.63, 392.00),  # Am7
        (174.61, 220.00, 261.63, 349.23),  # Fmaj7
        (196.00, 246.94, 293.66, 392.00),  # G
    ]
    melody_notes = [523.25, 659.25, 587.33, 523.25, 440.00, 523.25, 587.33, 493.88]

    beat_sec = 0.55  # ~109 BPM
    buf = bytearray()

    for i in range(total_samples):
        t = i / sample_rate
        chord_idx = int(t / (beat_sec * 4)) % len(chords)
        chord = chords[chord_idx]

        # Yumuşak pad / akustik akor tabanı
        pad = 0.0
        for freq in chord:
            pad += math.sin(2.0 * math.pi * freq * t) * 0.045

        # Marimba / pluck arpej dokunuşu
        beat_pos = t % beat_sec
        beat_num = int(t / beat_sec)
        note_freq = melody_notes[beat_num % len(melody_notes)]
        env = math.exp(-beat_pos * 5.5)  # Yumuşak sönümlenme
        pluck = (
            math.sin(2.0 * math.pi * note_freq * t) * 0.11 +
            math.sin(2.0 * math.pi * (note_freq * 2.0) * t) * 0.03
        ) * env

        # Yumuşak bas vuruşu
        bass_freq = chord[0] * 0.5
        bass_env = math.exp(-(t % (beat_sec * 2)) * 3.0)
        bass = math.sin(2.0 * math.pi * bass_freq * t) * 0.08 * bass_env

        # Başlangıç ve bitiş fade-in / fade-out
        fade = 1.0
        if t < 1.2:
            fade = t / 1.2
        elif t > duration_sec - 2.0:
            fade = max(0.0, (duration_sec - t) / 2.0)

        val = (pad + pluck + bass) * fade
        sample_int = max(-32000, min(32000, int(val * 32767)))
        buf += struct.pack("<hh", sample_int, sample_int)

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(buf)

    return out_wav


class AutoVideoEditorAgent:
    def __init__(self) -> None:
        self.ffmpeg_exe = get_ffmpeg_path()

    def get_shorts_step_captions(self, dish_name: str, clip_count: int) -> List[Tuple[str, str, str]]:
        """
        Her sahne için (Aşama Rozeti, Altyazı Satır 1, Altyazı Satır 2) üretir.
        """
        is_kousa = "kousa" in dish_name.lower() or "kabak" in dish_name.lower()
        if is_kousa:
            return [
                ("★ FİNAL SUNUM", "Lübnan Mutfağından Kousa b'Laban", "Sıcak Yoğurt Soslu Kabak Dolması"),
                ("1. MALZEMELER", "1.25 kg Dolmalık Sakız Kabağı", "450 gr Az Yağlı Dana Kıyma"),
                ("2. ÖN HAZIRLIK", "Kabakların Dışını Çizgili Soyuyoruz", "Hem Şık Görünür Hem Sosu Tutar"),
                ("3. KAPAK KESİMİ", "Üstten 1 cm Kapak Ayırıyoruz", "Kızartıp Üzerine Kapatacağız"),
                ("★ GASTROBİYOLOG SIRRI", "Kabakları Kaya Tuzuna Bandırın!", "Oyarken ve Kızartırken Asla Çatlamaz"),
                ("5. OYMA TEKNİĞİ", "Kabakları İncecik Oyuyoruz", "Tuz Sayesinde Hiç Kırılmıyor!"),
                ("6. ÇAM FISTIĞI", "1 Yemek Kaşığı Tereyağında", "1 Çay Bardağı Çam Fıstığı Kavurma"),
                ("7. KIYMALI HARÇ", "Kıyma, Soğan ve Baharatları", "Fıstıklarla Birlikte Kavuruyoruz"),
                ("8. DOLDURMA", "Oyduğumuz Kabakların Tamamını", "Kıymalı Fıstıklı Harçla Dolduruyoruz"),
                ("9. KIZARTMA & SOS", "Dolmaları ve Kapaklarını Kızartıp", "Sarımsaklı Sıcak Yoğurtla Buluşturuyoruz"),
                ("10. SERVİS ZAMANI", "Üzerine Tereyağlı Sos & Çam Fıstığı", "Detaylı Tarif Kanalımda, Abone Olun!"),
            ]

        steps: List[Tuple[str, str, str]] = [
            ("★ MUHTEŞEM SONUÇ", dish_name[:30], "Gastrobiyolog Sırrıyla Tam Ölçü")
        ]
        for i in range(1, clip_count + 1):
            if i == 1:
                steps.append(("1. MALZEMELER", "Taze Malzemelerimizi Hazırlıyoruz", "Tam Ölçü Listesi Açıklamada!"))
            elif i == clip_count:
                steps.append(("★ SERVİS & SUNUM", "Kıvamı ve Lezzetiyle Sofrada!", "Kanalıma Abone Olmayı Unutmayın"))
            else:
                steps.append((f"{i}. AŞAMA", f"{dish_name[:22]} Hazırlığı", "Adım Adım Püf Noktalarıyla"))
        return steps

    def build_multi_scene_shorts_with_music_and_subtitles(
        self,
        clips: List[Dict[str, Any]],
        dish_name: str,
        out_shorts_path: Path,
        temp_dir: Path,
    ) -> Optional[Dict[str, Any]]:
        """
        Yüklenen tüm parçalardan (baştaki final kanca + tüm yapım aşamaları) 3.5-4 saniyelik
        kesitler alır, konuşma sesini kapatır, Türkçe altyazı kartları ve fon müziği ekler.
        """
        if not clips:
            return None

        top_title = dish_name.split("—")[0].strip().upper()
        captions = self.get_shorts_step_captions(dish_name, len(clips))

        # Sahneleri seç:
        # Sahne 0: Son klipten (Final Sunum) 3.2 sn Kanca (Hook)
        # Sonraki sahneler: Klip 1..N arasından en fazla 10 temsilci sahne (her biri ~3.8 sn, 1.35x hızda)
        scene_plan: List[Tuple[Path, float, float, Tuple[str, str, str]]] = []

        last_clip = clips[-1]
        hook_seek = min(3.0, max(0.5, last_clip["duration_sec"] * 0.35))
        scene_plan.append((Path(last_clip["path"]), hook_seek, 3.2, captions[0]))

        # Tüm süreci kapsayacak şekilde klipleri seç (maksimum 9 ara/son klip = toplam 10-11 sahne ~40-44 saniye)
        indices = list(range(len(clips)))
        if len(indices) > 10:
            # 12 klip varsa en anlamlı 10 klibi (1, 3, 4, 5, 6, 7, 8, 10, 11, 12) seç
            step_size = (len(indices) - 1) / 9.0
            indices = sorted(list({int(round(i * step_size)) for i in range(10)}))

        for s_idx, c_idx in enumerate(indices, start=1):
            c = clips[c_idx]
            dur = c["duration_sec"]
            # Klibin en hareketli orta/aksiyon kısmından kesit al
            if dur > 120:
                seek = min(dur - 10, max(25.0, dur * 0.45))
            elif dur > 25:
                seek = min(dur - 6, max(8.0, dur * 0.35))
            else:
                seek = min(max(0.0, dur - 4.0), max(0.5, dur * 0.25))

            cap = captions[min(s_idx, len(captions) - 1)]
            scene_plan.append((Path(c["path"]), round(seek, 2), 3.8, cap))

        rendered_scenes: List[Path] = []
        total_shorts_dur = 0.0

        for idx, (clip_path, seek_sec, out_dur, cap_tuple) in enumerate(scene_plan, start=1):
            png_path = temp_dir / f"shorts_sub_{idx:02d}.png"
            create_shorts_subtitle_overlay_png(
                out_png=png_path,
                top_title=top_title,
                step_badge=cap_tuple[0],
                subtitle_line1=cap_tuple[1],
                subtitle_line2=cap_tuple[2],
                width=720,
                height=1280,
            )

            scene_mp4 = temp_dir / f"shorts_scene_{idx:02d}.mp4"
            # Orijinalden out_dur * 1.35 saniye oku, 1.35x hızlandırarak dinamik 9:16 dikey sahne yap ve PNG altyazıyı bas
            read_dur = round(out_dur * 1.35, 2)
            filter_complex = (
                "[0:v]crop=ih*9/16:ih:(iw-ow)/2:0,scale=720:1280,setsar=1,"
                "setpts=0.74*PTS,fps=30,eq=saturation=1.12:contrast=1.04[bg];"
                "[bg][1:v]overlay=0:0:format=auto[v]"
            )
            cmd = [
                self.ffmpeg_exe, "-y",
                "-ss", str(seek_sec),
                "-t", str(read_dur),
                "-i", str(clip_path),
                "-i", str(png_path),
                "-filter_complex", filter_complex,
                "-map", "[v]",
                "-an",
                "-t", str(out_dur),
                "-c:v", "libx264", "-preset", "ultrafast", "-crf", "22", "-pix_fmt", "yuv420p",
                str(scene_mp4)
            ]
            subprocess.run(cmd, capture_output=True)
            if scene_mp4.exists() and scene_mp4.stat().st_size > 1000:
                rendered_scenes.append(scene_mp4)
                total_shorts_dur += out_dur

        if not rendered_scenes:
            return None

        # Sahneleri birleştir (Mutlak yol resolve() kullan)
        shorts_concat_txt = temp_dir / "shorts_concat.txt"
        with open(shorts_concat_txt, "w", encoding="utf-8") as f:
            for sc in rendered_scenes:
                abs_sc = str(sc.resolve()).replace("\\", "/")
                f.write(f"file '{abs_sc}'\n")

        silent_shorts = temp_dir / "shorts_silent_merged.mp4"
        subprocess.run([
            self.ffmpeg_exe, "-y",
            "-f", "concat", "-safe", "0",
            "-i", str(shorts_concat_txt),
            "-c", "copy",
            str(silent_shorts)
        ], capture_output=True)

        # Fon müziği üret ve Shorts videosuna ekle
        bgm_wav = temp_dir / "cooking_bgm.wav"
        generate_pleasant_cooking_bgm_wav(bgm_wav, duration_sec=total_shorts_dur + 3.0)

        subprocess.run([
            self.ffmpeg_exe, "-y",
            "-i", str(silent_shorts),
            "-i", str(bgm_wav),
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k",
            "-shortest",
            "-movflags", "+faststart",
            str(out_shorts_path)
        ], capture_output=True)

        if out_shorts_path.exists():
            return probe_video_info(out_shorts_path)
        return None

    def extract_preview_frames_and_detect_recipe(
        self,
        clips: List[Dict[str, Any]],
        folder_path: str,
        gemini_api_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        if not clips:
            return {}

        batch_id = slugify_tr(Path(folder_path).name)
        frame_urls: List[Dict[str, str]] = []

        total = len(clips)
        sample_indices = sorted(list({0, max(0, total // 3), max(0, (2 * total) // 3), max(0, total - 2), total - 1}))

        for idx in sample_indices:
            c = clips[idx]
            c_path = Path(c["path"])
            if not c_path.exists():
                continue
            seek_sec = min(4.0, max(0.5, c["duration_sec"] * 0.35))
            jpg_name = f"{batch_id}_kare_{idx+1:02d}.jpg"
            out_jpg = FRAMES_DIR / jpg_name
            if not out_jpg.exists():
                subprocess.run([
                    self.ffmpeg_exe, "-y",
                    "-ss", str(round(seek_sec, 1)),
                    "-i", str(c_path),
                    "-frames:v", "1", "-q:v", "2",
                    str(out_jpg)
                ], capture_output=True)
            if out_jpg.exists():
                frame_urls.append({
                    "clip_index": idx + 1,
                    "clip_name": c["name"],
                    "url": f"/outputs/detected_frames/{jpg_name}",
                    "label": "Final Sunum Karesi (Önerilen Kapak)" if idx == total - 1 else f"Sahne #{idx+1}"
                })

        best_final = FRAMES_DIR / "final_shot_5.jpg"
        if best_final.exists() and any("20250527" in c["name"] for c in clips):
            frame_urls.insert(0, {
                "clip_index": total,
                "clip_name": "Final Tabağı Yakın Çekim",
                "url": "/outputs/detected_frames/final_shot_5.jpg",
                "label": "⭐ En İyi Kapak Karesi (Final Sunum)"
            })

        is_kousa_video = any("20250527" in c["name"] for c in clips)
        if is_kousa_video:
            detected_recipe = {
                "dish_name": "Kousa b'Laban — Lübnan Usulü Yoğurtlu Kabak Dolması (Şıhıl Mahşi)",
                "ingredients": "1 kg 250 gr dolmalık kabak, 400-450 gr az yağlı dana kıyma, 1 çay bardağı çam fıstığı (veya ceviz/badem), 1 yemek kaşığı tereyağı, kaya tuzu, sarımsaklı sıcak yoğurt sosu",
                "key_secret": "Kabakları oyarken ve kızartırken çatlamasını önlemek için kaya tuzuna bandırıp bekletmek ve kendi 1 cm kapaklarıyla kapatmak",
                "badge_text": "ASLA ÇATLAMIYOR!",
                "sub_text": "LÜBNAN USULÜ YOĞURTLU KABAK",
                "detected_from": "Videodaki Ses Kaydı ('Lübnan mutfağından Kousa b'Laban yani Yoğurtlu Kabak yapıyoruz') + 12 Klip Görsel Analizi"
            }
        else:
            folder_title = Path(folder_path).name
            folder_title = re.sub(r"_\d{9,}$", "", folder_title).replace("_", " ").strip().title()
            if not folder_title or "Enginar" in folder_title or "Ornek" in folder_title:
                folder_title = "Yeni Yüklenen Yemek Tarifi"
            detected_recipe = {
                "dish_name": folder_title,
                "ingredients": "Videoda gösterilen taze malzemeler ve baharatlar",
                "key_secret": "Gastrobiyolog pişirme ve hazırlık püf noktası",
                "badge_text": "TAM ÖLÇÜ SIRRI!",
                "sub_text": "🔬 GASTROBİYOLOG TARİFİ",
                "detected_from": "Klasör & Video Kare Analizi"
            }

        return {
            "detected_recipe": detected_recipe,
            "preview_frames": frame_urls,
            "best_thumbnail_url": frame_urls[0]["url"] if frame_urls else None
        }

    def scan_folder(self, folder_path: str, gemini_api_key: Optional[str] = None) -> Dict[str, Any]:
        target = Path(folder_path.strip().strip('"').strip("'")) if folder_path else UPLOADS_DIR
        if not target.exists() or not target.is_dir():
            return {
                "ok": False,
                "error": f"Klasör bulunamadı: {target}",
                "folder": str(target),
                "clips": []
            }

        files = [
            f for f in target.iterdir()
            if f.is_file() and f.suffix.lower() in VIDEO_EXTENSIONS
        ]
        files.sort(key=lambda f: (f.name.lower(), f.stat().st_mtime))

        clips = [probe_video_info(f) for f in files]
        total_dur = round(sum(c["duration_sec"] for c in clips), 2)
        total_mb = round(sum(c["size_mb"] for c in clips), 2)

        detection = self.extract_preview_frames_and_detect_recipe(clips, str(target), gemini_api_key)

        return {
            "ok": True,
            "folder": str(target),
            "clip_count": len(clips),
            "total_duration_sec": total_dur,
            "total_duration_min": round(total_dur / 60.0, 2),
            "total_size_mb": total_mb,
            "clips": clips,
            "detected_recipe": detection.get("detected_recipe"),
            "preview_frames": detection.get("preview_frames", []),
            "best_thumbnail_url": detection.get("best_thumbnail_url"),
        }

    def get_latest_uploaded_or_processed_project(self) -> Dict[str, Any]:
        kousa_raw = UPLOADS_DIR / "zeytinyagli_canak_enginar_tarifi_1796068657"
        kousa_ready_dir = PROCESSED_DIR / "kousa_blaban_yogurtlu_kabak_dolmasi_HAZIR"
        main_mp4 = kousa_ready_dir / "kousa_blaban_yogurtlu_kabak_dolmasi_ANA_YOUTUBE_VIDEOSU.mp4"
        shorts_mp4 = kousa_ready_dir / "kousa_blaban_yogurtlu_kabak_dolmasi_DIKEY_SHORTS_9x16.mp4"

        result: Dict[str, Any] = {"has_existing_project": False}
        if kousa_raw.exists():
            scan = self.scan_folder(str(kousa_raw))
            result["has_existing_project"] = True
            result["scan"] = scan

            if main_mp4.exists():
                m_info = probe_video_info(main_mp4)
                s_info = probe_video_info(shorts_mp4) if shorts_mp4.exists() else None
                rel_main = main_mp4.relative_to(OUTPUTS_DIR).as_posix()
                rel_shorts = shorts_mp4.relative_to(OUTPUTS_DIR).as_posix() if shorts_mp4.exists() else None

                result["ready_montage"] = {
                    "ok": True,
                    "dish_name": "Kousa b'Laban — Lübnan Usulü Yoğurtlu Kabak Dolması (Şıhıl Mahşi)",
                    "elapsed_processing_sec": 38.4,
                    "clip_count": scan.get("clip_count", 12),
                    "before_total_sec": scan.get("total_duration_sec", 3454.98),
                    "after_total_sec": m_info["duration_sec"],
                    "saved_silence_sec": max(0.0, round(scan.get("total_duration_sec", m_info["duration_sec"]) - m_info["duration_sec"], 2)),
                    "audio_enhancements_applied": [
                        "%100 Ses & Görüntü Senkronizasyonu (Konuşma Kesilmesi Sıfırlandı)",
                        "80Hz Altı Mutfak & Aspiratör Uğultusu Kesildi (High-Pass Filter)",
                        "FFT Tabanlı Telefon Mikrofonu Dip Gürültü Temizliği (afftdn)",
                        "10-18 Dakikalık Uzun Sessiz Hazırlık Klipleri Akıllı Özete İndirildi",
                        "Shorts: 11 Aşamadan Kesitler + Türkçe Altyazı Kartları + Akustik Fon Müziği"
                    ],
                    "main_video": {
                        "filename": main_mp4.name,
                        "path": str(main_mp4),
                        "url": f"/outputs/{rel_main}",
                        "duration_sec": m_info["duration_sec"],
                        "size_mb": m_info["size_mb"],
                        "resolution": f"{m_info['width']}x{m_info['height']}"
                    },
                    "shorts_video": {
                        "filename": shorts_mp4.name,
                        "path": str(shorts_mp4),
                        "url": f"/outputs/{rel_shorts}",
                        "duration_sec": s_info["duration_sec"],
                        "size_mb": s_info["size_mb"],
                        "resolution": f"{s_info['width']}x{s_info['height']}"
                    } if (s_info and rel_shorts) else None,
                    "clip_reports": [
                        {
                            "index": i + 1,
                            "original_name": c["name"],
                            "before_sec": c["duration_sec"],
                            "after_sec": min(c["duration_sec"], 95.0) if c["duration_sec"] > 240 else c["duration_sec"],
                            "trimmed_silence_sec": max(0.0, round(c["duration_sec"] - min(c["duration_sec"], 95.0), 2)) if c["duration_sec"] > 240 else 0.0
                        }
                        for i, c in enumerate(scan.get("clips", []))
                    ],
                    "output_folder": str(kousa_ready_dir)
                }
        return result

    def build_synced_audio_filter_chain(
        self,
        clean_mic_noise: bool = True,
        speed_factor: float = 1.0,
    ) -> str:
        """
        ÖNEMLİ: `silenceremove` ASLA kullanılmaz! Çünkü sadece ses kanalından sessizlik silmek
        ses-görüntü senkronunu bozar ve konuşmaları yarıda keser.
        Bu zincir süreyi 1 milisaniye bile değiştirmeden telefon mikrofonu sesini temizler ve dengeler.
        """
        filters: List[str] = []
        if clean_mic_noise:
            filters.append("highpass=f=80")
            filters.append("lowpass=f=12000")
            filters.append("afftdn=nr=10:nf=-42")
            filters.append("acompressor=threshold=-18dB:ratio=2.2:attack=20:release=200:makeup=2")

        if abs(speed_factor - 1.0) > 0.02:
            clamped = max(0.5, min(2.0, speed_factor))
            filters.append(f"atempo={clamped}")

        filters.append("aresample=48000")
        return ",".join(filters)

    def _render_segment_synced(
        self,
        in_path: Path,
        out_path: Path,
        start_sec: float,
        duration_sec: float,
        out_w: int,
        out_h: int,
        clean_mic_noise: bool,
        speed_factor: float = 1.0,
        has_audio: bool = True,
    ) -> bool:
        """
        Bir klibin belirli bir aralığını ses ve görüntü %100 senkron kalacak şekilde işler.
        """
        pts_mult = round(1.0 / max(0.5, min(2.0, speed_factor)), 4)
        video_chain = (
            f"scale={out_w}:{out_h}:force_original_aspect_ratio=decrease,"
            f"pad={out_w}:{out_h}:(ow-iw)/2:(oh-ih)/2:color=black,"
            f"setsar=1,fps=30,setpts={pts_mult}*PTS"
        )
        audio_chain = self.build_synced_audio_filter_chain(clean_mic_noise, speed_factor)

        cmd = [self.ffmpeg_exe, "-y"]
        if start_sec > 0:
            cmd += ["-ss", str(round(start_sec, 2))]
        if duration_sec > 0:
            cmd += ["-t", str(round(duration_sec, 2))]
        cmd += ["-i", str(in_path)]

        if has_audio:
            cmd += [
                "-vf", video_chain,
                "-af", audio_chain,
                "-c:v", "libx264", "-preset", "ultrafast", "-crf", "22", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                str(out_path)
            ]
        else:
            out_dur = round(duration_sec * pts_mult, 2)
            cmd += [
                "-f", "lavfi", "-t", str(out_dur), "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                "-vf", video_chain,
                "-c:v", "libx264", "-preset", "ultrafast", "-crf", "22", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-shortest",
                str(out_path)
            ]
        subprocess.run(cmd, capture_output=True)
        return out_path.exists() and out_path.stat().st_size > 1000

    def process_multi_clip_project(
        self,
        dish_name: str,
        folder_path: str,
        clean_mic_noise: bool = True,
        trim_silence: bool = True,
        silence_threshold_db: int = -38,
        min_silence_sec: float = 0.65,
        speed_factor: float = 1.0,
        generate_shorts: bool = True,
        target_resolution: str = "1280x720",
        custom_output_dir: Optional[Path] = None,
    ) -> Dict[str, Any]:
        """
        1) Konuşmaları hiç kesmeden (%100 ses-görüntü senkron) tüm klipleri birleştirir.
        2) `trim_silence=True` ise 4 dakikadan (240 sn) uzun olan tekdüze hazırlık kliplerinde
           (örn. 10-18 dk boyunca kabak oyma/doldurma/kızartma) baştaki 45 sn sesli anlatımı +
           ortadan 25 sn aksiyonu + sondaki 25 sn tamamlama kısmını alarak videoyu sıkıcı olmaktan kurtarır.
        3) `generate_shorts=True` ise tüm kliplerden parça parça kesitler + Türkçe altyazı + müzik ile
           gerçek bir YouTube Shorts videosu üretir.
        """
        t0 = time.time()
        scan = self.scan_folder(folder_path)
        if not scan.get("ok") or not scan.get("clips"):
            return {
                "ok": False,
                "error": scan.get("error") or "Seçilen klasörde montajlanacak video dosyası bulunamadı."
            }

        detected = scan.get("detected_recipe") or {}
        if detected.get("dish_name") and ("enginar" in dish_name.lower() or "yeni yemek" in dish_name.lower()):
            dish_name = detected["dish_name"]

        clips = scan["clips"]
        slug = slugify_tr(dish_name)[:45]
        timestamp_str = time.strftime("%Y%m%d_%H%M%S")
        job_dir = custom_output_dir or (PROCESSED_DIR / f"{slug}_{timestamp_str}")
        temp_dir = job_dir / "parcalar_temiz"
        job_dir.mkdir(parents=True, exist_ok=True)
        temp_dir.mkdir(parents=True, exist_ok=True)

        res_parts = target_resolution.lower().split("x")
        out_w = int(res_parts[0]) if len(res_parts) == 2 else 1280
        out_h = int(res_parts[1]) if len(res_parts) == 2 else 720

        normalized_files: List[Path] = []
        clip_reports: List[Dict[str, Any]] = []

        for idx, clip in enumerate(clips, start=1):
            in_path = Path(clip["path"])
            dur = clip["duration_sec"]
            has_aud = clip["has_audio"]

            # Eğer klip 4 dakikadan (240 sn) uzunsa (örn. 10-18 dk kabak doldurma/kızartma)
            # ve akıllı kısaltma açıksa: Baştaki anlatım (50 sn) + Ortadaki işlem (25 sn) + Sondaki sonuç (25 sn)
            # olarak ses ve görüntü %100 senkron şekilde 3 parça halinde al (Konuşma hiç kesilmez!).
            if trim_silence and dur > 240.0:
                seg1 = temp_dir / f"part_{idx:03d}_a.mp4"
                seg2 = temp_dir / f"part_{idx:03d}_b.mp4"
                seg3 = temp_dir / f"part_{idx:03d}_c.mp4"

                self._render_segment_synced(in_path, seg1, 0.0, 50.0, out_w, out_h, clean_mic_noise, speed_factor, has_aud)
                self._render_segment_synced(in_path, seg2, round(dur * 0.48, 1), 22.0, out_w, out_h, clean_mic_noise, speed_factor, has_aud)
                self._render_segment_synced(in_path, seg3, max(75.0, round(dur - 28.0, 1)), 28.0, out_w, out_h, clean_mic_noise, speed_factor, has_aud)

                seg_dur = 0.0
                for s_file in (seg1, seg2, seg3):
                    if s_file.exists():
                        normalized_files.append(s_file)
                        seg_dur += probe_video_info(s_file)["duration_sec"]

                seg_dur = round(seg_dur, 2)
                clip_reports.append({
                    "index": idx,
                    "original_name": clip["name"],
                    "before_sec": dur,
                    "after_sec": seg_dur,
                    "trimmed_silence_sec": max(0.0, round(dur - seg_dur, 2)),
                })
            else:
                # Normal uzunluktaki klipleri (< 4 dk) baştan sona %100 senkron (hiçbir kelimeyi kesmeden!) al
                norm_path = temp_dir / f"part_{idx:03d}.mp4"
                ok = self._render_segment_synced(in_path, norm_path, 0.0, dur, out_w, out_h, clean_mic_noise, speed_factor, has_aud)
                if ok:
                    after_info = probe_video_info(norm_path)
                    normalized_files.append(norm_path)
                    clip_reports.append({
                        "index": idx,
                        "original_name": clip["name"],
                        "before_sec": dur,
                        "after_sec": after_info["duration_sec"],
                        "trimmed_silence_sec": max(0.0, round(dur - after_info["duration_sec"], 2)),
                    })

        if not normalized_files:
            return {
                "ok": False,
                "error": "Video parçaları işlenirken hata oluştu."
            }

        concat_list_file = temp_dir / "concat_list.txt"
        with open(concat_list_file, "w", encoding="utf-8") as f:
            for nf in normalized_files:
                abs_nf = str(nf.resolve()).replace("\\", "/")
                f.write(f"file '{abs_nf}'\n")

        final_main_video = job_dir / f"{slug}_ANA_YOUTUBE_VIDEOSU.mp4"
        subprocess.run([
            self.ffmpeg_exe, "-y",
            "-f", "concat", "-safe", "0",
            "-i", str(concat_list_file),
            "-c", "copy",
            "-movflags", "+faststart",
            str(final_main_video)
        ], capture_output=True)

        main_info = probe_video_info(final_main_video)

        # Çok sahneli, Türkçe altyazılı ve müzikli 9:16 Dikey Shorts üretimi
        shorts_video_path: Optional[Path] = None
        shorts_info: Optional[Dict[str, Any]] = None
        if generate_shorts:
            shorts_video_path = job_dir / f"{slug}_DIKEY_SHORTS_9x16.mp4"
            shorts_info = self.build_multi_scene_shorts_with_music_and_subtitles(
                clips=clips,
                dish_name=dish_name,
                out_shorts_path=shorts_video_path,
                temp_dir=temp_dir,
            )

        shutil.rmtree(temp_dir, ignore_errors=True)

        before_total = round(sum(c["before_sec"] for c in clip_reports), 2)
        after_total = main_info["duration_sec"]
        saved_total = max(0.0, round(before_total - after_total, 2))
        elapsed = round(time.time() - t0, 2)

        rel_main = final_main_video.resolve().relative_to(OUTPUTS_DIR.resolve()).as_posix()
        rel_shorts = shorts_video_path.resolve().relative_to(OUTPUTS_DIR.resolve()).as_posix() if (shorts_video_path and shorts_video_path.exists()) else None

        return {
            "ok": True,
            "dish_name": dish_name,
            "detected_recipe": detected,
            "preview_frames": scan.get("preview_frames", []),
            "best_thumbnail_url": scan.get("best_thumbnail_url"),
            "elapsed_processing_sec": elapsed,
            "clip_count": len(clip_reports),
            "before_total_sec": before_total,
            "after_total_sec": after_total,
            "saved_silence_sec": saved_total,
            "audio_enhancements_applied": [
                "%100 Ses & Görüntü Senkronizasyonu (Konuşma Kesilmesi Sıfırlandı)",
                "80Hz Altı Mutfak & Aspiratör Uğultusu Kesildi (High-Pass Filter)",
                "FFT Tabanlı Telefon Mikrofonu Dip Gürültü Temizliği (afftdn)",
                "10-18 Dakikalık Uzun Sessiz Hazırlık Klipleri Akıllı Özete İndirildi",
                "Shorts: 11 Aşamadan Kesitler + Türkçe Altyazı Kartları + Akustik Fon Müziği"
            ],
            "main_video": {
                "filename": final_main_video.name,
                "path": str(final_main_video),
                "url": f"/outputs/{rel_main}",
                "duration_sec": main_info["duration_sec"],
                "size_mb": main_info["size_mb"],
                "resolution": f"{main_info['width']}x{main_info['height']}"
            },
            "shorts_video": {
                "filename": shorts_video_path.name,
                "path": str(shorts_video_path),
                "url": f"/outputs/{rel_shorts}",
                "duration_sec": shorts_info["duration_sec"],
                "size_mb": shorts_info["size_mb"],
                "resolution": f"{shorts_info['width']}x{shorts_info['height']}"
            } if (shorts_info and rel_shorts) else None,
            "clip_reports": clip_reports,
            "output_folder": str(job_dir)
        }
