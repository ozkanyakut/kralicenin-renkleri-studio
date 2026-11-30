"""
Kraliçenin Renkleri (@kraliceninrenkleri) — AI YouTube Büyüme & Ajan Stüdyosu
FastAPI Backend Sunucusu
"""

from pathlib import Path
from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from channel_data import CHANNEL_PROFILE, TOP_VIDEOS, RESCUE_VIDEOS, SPRINT_PLAN_1000_SUBS
from agents import KraliceAgentOrchestrator

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
STATIC_DIR.mkdir(exist_ok=True)

app = FastAPI(
    title="Kraliçenin Renkleri — AI YouTube Ajan Stüdyosu",
    description="@kraliceninrenkleri YouTube kanalı için 5 uzman yapay zeka ajanı ile içerik, SEO, senaryo ve kapak üretim platformu.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = KraliceAgentOrchestrator()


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


@app.get("/api/dashboard")
async def get_dashboard():
    return {
        "channel": CHANNEL_PROFILE,
        "top_videos": TOP_VIDEOS,
        "rescue_videos": RESCUE_VIDEOS,
        "sprint_plan": SPRINT_PLAN_1000_SUBS,
        "agent_status": orchestrator.get_status(),
    }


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
    """Tek tıkla bir yemek için 4 ajanı aynı anda çalıştırıp tam çekim & yayın paketi üretir."""
    script_res = orchestrator.run_script_agent(
        dish_name=req.dish_name,
        ingredients=req.ingredients or "",
        key_secret=req.key_secret or "",
        include_mulayim=req.include_mulayim,
    )
    seo_res = orchestrator.run_seo_agent(
        dish_name=req.dish_name,
        video_type="Uzun Video + Shorts",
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
