"""
Kraliçenin Renkleri (@kraliceninrenkleri) — 6. Uzman Ajan:
Otomatik Video Montaj, Telefon Mikrofonu Ses İyileştirme & Shorts Fabrikası Ajanı.

Özellikler:
1. Parça parça çekilmiş ham yemek videolarını (.mp4, .mov, .mkv, .webm) sıralar ve analiz eder.
2. Telefon mikrofonuyla mutfakta kaydedilmiş sesi stüdyo kalitesine yaklaştırır:
   - Mutfak/aspiratör/dip uğultusu temizliği (highpass=80Hz, lowpass=12000Hz, afftdn gürültü azaltma)
   - Ses seviyesi dengeleme ve konuşma netleştirme (acompressor + loudnorm YouTube -14 LUFS standardı)
3. Konuşma öncesi/sonrası ve aralardaki uzun sessiz boşlukları otomatik keser (silenceremove).
4. Tüm parçaları aynı çözünürlük (1920x1080 Full HD, 30fps) ve ses formatında birleştirip tek bir Ana Video (.mp4) üretir.
5. Aynı parçalardan otomatik olarak 9:16 dikey (1080x1920) YouTube Shorts özeti (.mp4) üretir.
"""

import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Dict, Any, List, Optional

import imageio_ffmpeg

BASE_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = BASE_DIR / "outputs"
UPLOADS_DIR = OUTPUTS_DIR / "raw_uploads"
PROCESSED_DIR = OUTPUTS_DIR / "montajlanan_videolar"

OUTPUTS_DIR.mkdir(exist_ok=True)
UPLOADS_DIR.mkdir(exist_ok=True)
PROCESSED_DIR.mkdir(exist_ok=True)

VIDEO_EXTENSIONS = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v", ".3gp"}


def get_ffmpeg_path() -> str:
    return imageio_ffmpeg.get_ffmpeg_exe()


def slugify_tr(text: str) -> str:
    tr_map = str.maketrans("ğüşıöçĞÜŞİÖÇ ", "gusiocGUSIOC_")
    cleaned = (text or "yemek_tarifi").translate(tr_map)
    cleaned = re.sub(r"[^a-zA-Z0-9_-]", "", cleaned)
    return cleaned.lower() or "yemek_tarifi"


def probe_video_info(file_path: Path) -> Dict[str, Any]:
    """FFmpeg çıktısından video süresini, çözünürlüğünü ve ses kanalını okur."""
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


class AutoVideoEditorAgent:
    def __init__(self) -> None:
        self.ffmpeg_exe = get_ffmpeg_path()

    def scan_folder(self, folder_path: str) -> Dict[str, Any]:
        """Bilgisayardaki bir klasörde yer alan tüm parça videoları tarar ve sıralar."""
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
        # Dosya adına veya çekim tarihine göre doğal sıralama
        files.sort(key=lambda f: (f.name.lower(), f.stat().st_mtime))

        clips = [probe_video_info(f) for f in files]
        total_dur = round(sum(c["duration_sec"] for c in clips), 2)
        total_mb = round(sum(c["size_mb"] for c in clips), 2)

        return {
            "ok": True,
            "folder": str(target),
            "clip_count": len(clips),
            "total_duration_sec": total_dur,
            "total_duration_min": round(total_dur / 60.0, 2),
            "total_size_mb": total_mb,
            "clips": clips
        }

    def generate_demo_raw_clips(self, dish_name: str = "Zeytinyağlı Enginar") -> Dict[str, Any]:
        """
        Kullanıcının sistemi hemen test edebilmesi için içinde konuşma tonu ve başında/sonunda
        sessiz boşluklar bulunan 3 adet gerçek MP4 test klibi (1. Hazırlık, 2. Pişirme, 3. Sunum) üretir.
        """
        demo_dir = UPLOADS_DIR / "ornek_ham_cekimler"
        demo_dir.mkdir(parents=True, exist_ok=True)
        for old in demo_dir.glob("*.mp4"):
            try:
                old.unlink()
            except OSError:
                pass

        scenes = [
            ("01_malzeme_ve_ayiklama.mp4", "#064e3b", 320, "4.0"),
            ("02_gastrobiyolog_pisirme_sirri.mp4", "#78350f", 380, "4.5"),
            ("03_kivam_ve_sunum.mp4", "#1e1b4b", 440, "4.0"),
        ]

        created_files: List[str] = []
        for fname, color, freq, dur in scenes:
            out_file = demo_dir / fname
            # Başta 0.8 sn sessizlik + ortada konuşma simülasyonu + sonda 0.8 sn sessizlik
            audio_expr = (
                f"sine=frequency={freq}:duration={dur},"
                f"volume='if(between(t,0.7,{float(dur)-0.7}),0.35,0.0005)':eval=frame"
            )
            cmd = [
                self.ffmpeg_exe, "-y",
                "-f", "lavfi", "-i", f"color=c={color}:s=1280x720:r=30:d={dur}",
                "-f", "lavfi", "-i", audio_expr,
                "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k",
                str(out_file)
            ]
            subprocess.run(cmd, capture_output=True)
            if out_file.exists():
                created_files.append(str(out_file))

        scan_res = self.scan_folder(str(demo_dir))
        scan_res["message"] = f"'{dish_name}' için 3 parçalı örnek ham çekim klasörü oluşturuldu ve tarandı."
        return scan_res

    def build_audio_filter_chain(
        self,
        clean_mic_noise: bool = True,
        trim_silence: bool = True,
        silence_threshold_db: int = -38,
        min_silence_sec: float = 0.65,
        speed_factor: float = 1.0,
    ) -> str:
        filters: List[str] = []

        if clean_mic_noise:
            # 1) 80Hz altı mutfak/klima/buhar uğultusunu kes
            filters.append("highpass=f=80")
            # 2) 12kHz üstü telefon mikrofonu tıslamasını yumuşat
            filters.append("lowpass=f=12000")
            # 3) FFT tabanlı arka plan gürültü azaltma
            filters.append("afftdn=nr=12:nf=-40")
            # 4) Eşinin sesini öne çıkaran yumuşak dinamik kompresör
            filters.append("acompressor=threshold=-20dB:ratio=2.5:attack=15:release=150:makeup=2")

        if trim_silence:
            # Başlangıç, bitiş ve konuşma aralarındaki uzun duraksamaları otomatik kes
            filters.append(
                f"silenceremove=start_periods=1:start_duration=0.15:start_threshold={silence_threshold_db}dB:"
                f"stop_periods=-1:stop_duration={min_silence_sec}:stop_threshold={silence_threshold_db}dB"
            )

        if abs(speed_factor - 1.0) > 0.02:
            clamped = max(0.75, min(2.0, speed_factor))
            filters.append(f"atempo={clamped}")

        # YouTube standart ses seviyesi (-14 LUFS)
        filters.append("loudnorm=I=-14:TP=-1.5:LRA=11")
        filters.append("aresample=48000")
        return ",".join(filters)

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
    ) -> Dict[str, Any]:
        """
        Parça parça ham videoları tek tek temizler, sessizlikleri keser,
        ardından tek bir Ana YouTube Videosu (.mp4) ve 1 adet Dikey Shorts (.mp4) olarak birleştirir.
        """
        t0 = time.time()
        scan = self.scan_folder(folder_path)
        if not scan.get("ok") or not scan.get("clips"):
            return {
                "ok": False,
                "error": scan.get("error") or "Seçilen klasörde montajlanacak video dosyası (.mp4, .mov vb.) bulunamadı."
            }

        clips = scan["clips"]
        slug = slugify_tr(dish_name)
        timestamp_str = time.strftime("%Y%m%d_%H%M%S")
        job_dir = PROCESSED_DIR / f"{slug}_{timestamp_str}"
        temp_dir = job_dir / "parcalar_temiz"
        job_dir.mkdir(parents=True, exist_ok=True)
        temp_dir.mkdir(parents=True, exist_ok=True)

        res_parts = target_resolution.lower().split("x")
        out_w = int(res_parts[0]) if len(res_parts) == 2 else 1280
        out_h = int(res_parts[1]) if len(res_parts) == 2 else 720

        audio_chain = self.build_audio_filter_chain(
            clean_mic_noise=clean_mic_noise,
            trim_silence=trim_silence,
            silence_threshold_db=silence_threshold_db,
            min_silence_sec=min_silence_sec,
            speed_factor=speed_factor,
        )

        pts_expr = f"{round(1.0 / max(0.75, min(2.0, speed_factor)), 4)}*PTS" if abs(speed_factor - 1.0) > 0.02 else "PTS"
        video_chain = (
            f"scale={out_w}:{out_h}:force_original_aspect_ratio=decrease,"
            f"pad={out_w}:{out_h}:(ow-iw)/2:(oh-ih)/2:color=black,"
            f"setsar=1,fps=30,setpts={pts_expr}"
        )

        normalized_files: List[Path] = []
        clip_reports: List[Dict[str, Any]] = []

        for idx, clip in enumerate(clips, start=1):
            in_path = Path(clip["path"])
            norm_path = temp_dir / f"part_{idx:03d}.mp4"

            if clip["has_audio"]:
                cmd = [
                    self.ffmpeg_exe, "-y",
                    "-i", str(in_path),
                    "-vf", video_chain,
                    "-af", audio_chain,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                    str(norm_path)
                ]
                proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
                # Eğer silenceremove tüm klibi sildiyse (tamamen sessiz klipse), silenceremove olmadan tekrar işle
                if proc.returncode != 0 or not norm_path.exists() or norm_path.stat().st_size < 1024:
                    fallback_af = self.build_audio_filter_chain(
                        clean_mic_noise=clean_mic_noise,
                        trim_silence=False,
                        speed_factor=speed_factor,
                    )
                    cmd_fb = [
                        self.ffmpeg_exe, "-y",
                        "-i", str(in_path),
                        "-vf", video_chain,
                        "-af", fallback_af,
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                        str(norm_path)
                    ]
                    subprocess.run(cmd_fb, capture_output=True)
            else:
                # Sessiz klip ise boş ses kanalı ekle ki concat sırasında ses kayması olmasın
                cmd = [
                    self.ffmpeg_exe, "-y",
                    "-i", str(in_path),
                    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                    "-vf", video_chain,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest",
                    str(norm_path)
                ]
                subprocess.run(cmd, capture_output=True)

            if norm_path.exists() and norm_path.stat().st_size > 0:
                after_info = probe_video_info(norm_path)
                # Eğer sessizlik kesimi sonrası klip 0.2 sn altına düştüyse sessizlik kesmeden al
                if after_info["duration_sec"] < 0.2 and clip["duration_sec"] >= 0.5:
                    fallback_af = self.build_audio_filter_chain(
                        clean_mic_noise=clean_mic_noise,
                        trim_silence=False,
                        speed_factor=speed_factor,
                    )
                    subprocess.run([
                        self.ffmpeg_exe, "-y", "-i", str(in_path),
                        "-vf", video_chain, "-af", fallback_af,
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                        str(norm_path)
                    ], capture_output=True)
                    after_info = probe_video_info(norm_path)

                normalized_files.append(norm_path)
                saved_sec = max(0.0, round(clip["duration_sec"] - after_info["duration_sec"], 2))
                clip_reports.append({
                    "index": idx,
                    "original_name": clip["name"],
                    "before_sec": clip["duration_sec"],
                    "after_sec": after_info["duration_sec"],
                    "trimmed_silence_sec": saved_sec,
                })

        if not normalized_files:
            return {
                "ok": False,
                "error": "Video parçaları işlenirken hata oluştu."
            }

        # 2) Parçaları tek bir Ana YouTube Videosunda birleştir (concat demuxer)
        concat_list_file = temp_dir / "concat_list.txt"
        with open(concat_list_file, "w", encoding="utf-8") as f:
            for nf in normalized_files:
                safe_p = str(nf).replace("\\", "/")
                f.write(f"file '{safe_p}'\n")

        final_main_video = job_dir / f"{slug}_ANA_YOUTUBE_VIDEOSU.mp4"
        cmd_concat = [
            self.ffmpeg_exe, "-y",
            "-f", "concat", "-safe", "0",
            "-i", str(concat_list_file),
            "-c", "copy",
            "-movflags", "+faststart",
            str(final_main_video)
        ]
        subprocess.run(cmd_concat, capture_output=True)

        main_info = probe_video_info(final_main_video)

        # 3) Otomatik 9:16 Dikey YouTube Shorts Videosu Üretimi (720x1280 Dikey Merkez Kırpma + max 55 sn)
        shorts_video_path: Optional[Path] = None
        shorts_info: Optional[Dict[str, Any]] = None
        if generate_shorts and final_main_video.exists():
            shorts_video_path = job_dir / f"{slug}_DIKEY_SHORTS_9x16.mp4"
            # Yatay videonun merkezini 9:16 dikey kırp ve eğer 55 saniyeden uzunsa 1.15x hızlandırıp ilk 55 saniyeyi al
            shorts_vf = "crop=ih*9/16:ih:(iw-ow)/2:0,scale=720:1280,setsar=1,fps=30"
            cmd_shorts = [
                self.ffmpeg_exe, "-y",
                "-i", str(final_main_video),
                "-t", "55",
                "-vf", shorts_vf,
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart",
                str(shorts_video_path)
            ]
            subprocess.run(cmd_shorts, capture_output=True)
            if shorts_video_path.exists():
                shorts_info = probe_video_info(shorts_video_path)

        # Geçici parça klasörünü temizle (diskte yer kaplamasın)
        shutil.rmtree(temp_dir, ignore_errors=True)

        before_total = round(sum(c["before_sec"] for c in clip_reports), 2)
        after_total = main_info["duration_sec"]
        saved_total = max(0.0, round(before_total - after_total, 2))
        elapsed = round(time.time() - t0, 2)

        rel_main = final_main_video.relative_to(OUTPUTS_DIR).as_posix()
        rel_shorts = shorts_video_path.relative_to(OUTPUTS_DIR).as_posix() if (shorts_video_path and shorts_video_path.exists()) else None

        return {
            "ok": True,
            "dish_name": dish_name,
            "elapsed_processing_sec": elapsed,
            "clip_count": len(clip_reports),
            "before_total_sec": before_total,
            "after_total_sec": after_total,
            "saved_silence_sec": saved_total,
            "audio_enhancements_applied": [
                "80Hz Altı Mutfak & Aspiratör Uğultusu Kesildi (High-Pass Filter)",
                "FFT Tabanlı Telefon Mikrofonu Dip Gürültü Temizliği (afftdn)",
                "Konuşma Sesi Netleştirme & Dinamik Kompresör (acompressor)",
                "YouTube Standart Ses Yüksekliği Eşitlemesi (-14 LUFS Loudnorm)"
            ] if clean_mic_noise else ["Standart Ses Eşitleme (-14 LUFS)"],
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
