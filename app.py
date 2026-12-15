"""
Kraliçenin Renkleri (@kraliceninrenkleri) — AI YouTube Büyüme & Ajan Stüdyosu
FastAPI Backend Sunucusu (6 Uzman Ajan: Trend, Senaryo, SEO, Thumbnail, Takvim + Otomatik Video Montaj & Ses Fabrikası)
"""

import httpx
import shutil
import time
from pathlib import Path
from typing import List, Optional
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from channel_data import (
    CHANNEL_PROFILE,
    TOP_VIDEOS,
    RESCUE_VIDEOS,
    EXISTING_VIDEO_UPGRADE_PACK,
    CHANNEL_CLEANUP_CHECKLIST,
    SPRINT_PLAN_1000_SUBS,
)
from agents import KraliceAgentOrchestrator
from video_editor_agent import AutoVideoEditorAgent, OUTPUTS_DIR, UPLOADS_DIR, slugify_tr

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
YT_THUMBS_DIR = OUTPUTS_DIR / "yt_thumbnails"
STATIC_DIR.mkdir(exist_ok=True)
OUTPUTS_DIR.mkdir(exist_ok=True)
YT_THUMBS_DIR.mkdir(exist_ok=True)

app = FastAPI(
    title="Kraliçenin Renkleri — AI YouTube Ajan Stüdyosu",
    description="@kraliceninrenkleri YouTube kanalı için 6 uzman yapay zeka ajanı ile otomatik video montaj, ses temizleme, SEO, senaryo ve kapak üretim platformu.",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = KraliceAgentOrchestrator()
video_agent = AutoVideoEditorAgent()


class ApiKeyRequest(BaseModel):
    api_key: str


class TrendRequest(BaseModel):
    season_or_focus: str = "Kışlık Hazırlık & Sebze Ayıklama"
    extra_note: Optional[str] = ""


class ScriptRequest(BaseModel):
    dish_name: str
    ingredients: Optional[str] = ""
    key_secret: Optional[str] = ""
    include_mulayim: bool = True


class SeoRequest(BaseModel):
    dish_name: str
    video_type: str = "Uzun Video"
    current_title: Optional[str] = ""
    ingredients: Optional[str] = ""
    key_secret: Optional[str] = ""


class ThumbnailRequest(BaseModel):
    dish_name: str
    badge_text: str = "ASLA KARARMIYOR!"
    sub_text: str = "GASTROBİYOLOG SIRRI"
    color_theme: str = "emerald_gold"
    generate_ai_image: bool = False


class PlannerRequest(BaseModel):
    weekly_hours: int = 4
    focus_pillar: str = "Sebze Ayıklama + Shorts Köprüsü"


class FullPipelineRequest(BaseModel):
    dish_name: str
    ingredients: Optional[str] = ""
    key_secret: Optional[str] = ""
    badge_text: str = "TAM ÖLÇÜ SIRRI!"
    include_mulayim: bool = True


class VideoScanRequest(BaseModel):
    folder_path: str


class VideoMontageRequest(BaseModel):
    dish_name: str = "Zeytinyağlı Enginar Tarifi"
    folder_path: str
    clean_mic_noise: bool = True
    trim_silence: bool = True
    silence_threshold_db: int = -38
    min_silence_sec: float = 0.65
    speed_factor: float = 1.0
    generate_shorts: bool = True
    target_resolution: str = "1280x720"


@app.get("/api/dashboard")
async def get_dashboard():
    return {
        "channel": CHANNEL_PROFILE,
        "top_videos": TOP_VIDEOS,
        "rescue_videos": RESCUE_VIDEOS,
        "existing_video_upgrade_pack": EXISTING_VIDEO_UPGRADE_PACK,
        "channel_cleanup_checklist": CHANNEL_CLEANUP_CHECKLIST,
        "sprint_plan": SPRINT_PLAN_1000_SUBS,
        "agent_status": orchestrator.get_status(),
        "active_video_project": video_agent.get_latest_uploaded_or_processed_project(),
    }


@app.get("/api/yt-thumb/{video_id}")
async def get_youtube_thumbnail(video_id: str):
    """Mevcut YouTube videosunun gerçek karesini önbelleğe alıp CORS hatasız olarak Kapak Stüdyosuna sunar."""
    safe_id = "".join(ch for ch in video_id if ch.isalnum() or ch in ("-", "_"))
    if not safe_id:
        raise HTTPException(status_code=400, detail="Geçersiz video ID")
    cached = YT_THUMBS_DIR / f"{safe_id}.jpg"
    if not cached.exists():
        urls = [
            f"https://i.ytimg.com/vi/{safe_id}/maxresdefault.jpg",
            f"https://i.ytimg.com/vi/{safe_id}/sddefault.jpg",
            f"https://i.ytimg.com/vi/{safe_id}/hqdefault.jpg",
        ]
        async with httpx.AsyncClient(timeout=12.0, follow_redirects=True) as client:
            for u in urls:
                try:
                    resp = await client.get(u)
                    if resp.status_code == 200 and len(resp.content) > 4000:
                        cached.write_bytes(resp.content)
                        break
                except Exception:
                    continue
    if cached.exists():
        return FileResponse(str(cached), media_type="image/jpeg")
    raise HTTPException(status_code=404, detail="YouTube kapağı alınamadı")


@app.post("/api/config/apikey")
async def configure_api_key(req: ApiKeyRequest):
    orchestrator.set_api_key(req.api_key)
    return {
        "ok": True,
        "status": orchestrator.get_status()
    }


@app.post("/api/agents/trend")
async def run_trend(req: TrendRequest):
    return orchestrator.run_trend_agent(req.season_or_focus, req.extra_note or "")


@app.post("/api/agents/script")
async def run_script(req: ScriptRequest):
    return orchestrator.run_script_agent(
        dish_name=req.dish_name,
        ingredients=req.ingredients or "",
        key_secret=req.key_secret or "",
        include_mulayim=req.include_mulayim,
    )


@app.post("/api/agents/seo")
async def run_seo(req: SeoRequest):
    return orchestrator.run_seo_agent(
        dish_name=req.dish_name,
        video_type=req.video_type,
        current_title=req.current_title or "",
        ingredients=req.ingredients or "",
        key_secret=req.key_secret or "",
    )


@app.post("/api/agents/thumbnail")
async def run_thumbnail(req: ThumbnailRequest):
    return orchestrator.run_thumbnail_agent(
        dish_name=req.dish_name,
        badge_text=req.badge_text,
        sub_text=req.sub_text,
        color_theme=req.color_theme,
        generate_ai_image=req.generate_ai_image,
    )


@app.post("/api/agents/planner")
async def run_planner(req: PlannerRequest):
    return orchestrator.run_planner_agent(
        weekly_hours=req.weekly_hours,
        focus_pillar=req.focus_pillar,
    )


@app.post("/api/agents/full-package")
async def run_full_package(req: FullPipelineRequest):
    script_res = orchestrator.run_script_agent(
        dish_name=req.dish_name,
        ingredients=req.ingredients or "",
        key_secret=req.key_secret or "",
        include_mulayim=req.include_mulayim,
    )
    seo_res = orchestrator.run_seo_agent(
        dish_name=req.dish_name,
        video_type="Uzun Video + Shorts",
        ingredients=req.ingredients or "",
        key_secret=req.key_secret or "",
    )
    thumb_res = orchestrator.run_thumbnail_agent(
        dish_name=req.dish_name,
        badge_text=req.badge_text,
        sub_text="GASTROBİYOLOG SIRRI",
    )
    return {
        "dish_name": req.dish_name,
        "script": script_res,
        "seo": seo_res,
        "thumbnail": thumb_res,
    }


# ============================================================================
# 6. AJAN: OTOMATİK VİDEO MONTAJ, SES TEMİZLEME & SHORTS FABRİKASI UÇ NOKTALARI
# ============================================================================
@app.post("/api/video/demo-clips")
async def create_demo_clips():
    """Hemen test edebilmek için 3 parçalı örnek ham çekim klasörü oluşturur."""
    return video_agent.generate_demo_raw_clips("Zeytinyağlı Çanak Enginar")


@app.post("/api/video/scan-folder")
async def scan_video_folder(req: VideoScanRequest):
    return video_agent.scan_folder(req.folder_path, orchestrator.api_key)


@app.post("/api/video/upload-clips")
async def upload_video_clips(
    dish_name: str = Form(""),
    files: List[UploadFile] = File(...)
):
    """Tarayıcıdan seçilen/sürüklenen parça parça ham videoları sunucuya kaydeder, kare/ses analiziyle yemeği tespit eder."""
    slug = slugify_tr(dish_name or "yuklenen_yemek")
    batch_folder = UPLOADS_DIR / f"{slug}_{int(time.time())}"
    batch_folder.mkdir(parents=True, exist_ok=True)

    for idx, up in enumerate(files, start=1):
        safe_name = f"{idx:03d}_{Path(up.filename or f'clip_{idx}.mp4').name}"
        dest = batch_folder / safe_name
        with open(dest, "wb") as out_f:
            shutil.copyfileobj(up.file, out_f)

    scan = video_agent.scan_folder(str(batch_folder), orchestrator.api_key)
    if dish_name and dish_name.strip() and "enginar" not in dish_name.lower():
        if scan.get("detected_recipe"):
            scan["detected_recipe"]["dish_name"] = dish_name.strip()
    scan["message"] = f"{len(files)} adet ham video parçası yüklendi, kareleri çıkarıldı ve tüm ajanlarla senkronize edildi."
    return scan


@app.post("/api/video/auto-montage")
async def run_auto_montage(req: VideoMontageRequest):
    """Parçalı ham videoları otomatik temizler, sessizlikleri keser, Ana Video + Dikey Shorts üretir ve SEO başlıklarını da ekler."""
    montage_res = video_agent.process_multi_clip_project(
        dish_name=req.dish_name,
        folder_path=req.folder_path,
        clean_mic_noise=req.clean_mic_noise,
        trim_silence=req.trim_silence,
        silence_threshold_db=req.silence_threshold_db,
        min_silence_sec=req.min_silence_sec,
        speed_factor=req.speed_factor,
        generate_shorts=req.generate_shorts,
        target_resolution=req.target_resolution,
    )
    if montage_res.get("ok"):
        montage_res["seo_package"] = orchestrator.run_seo_agent(
            dish_name=req.dish_name,
            video_type="Uzun Video",
        )
    return montage_res


app.mount("/outputs", StaticFiles(directory=str(OUTPUTS_DIR)), name="outputs")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/")
async def serve_index():
    index_file = STATIC_DIR / "index.html"
    if index_file.exists():
        return FileResponse(str(index_file))
    return JSONResponse({"message": "Kraliçenin Renkleri AI Studio API aktif."})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=False)
