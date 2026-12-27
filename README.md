# BiBi Model AI Benchmark & Usable-Cost Dataset (v2.0.0)

[![BiBi Score v2.0](https://www.bibimodel.com/badges/bibimodel-benchmark.svg)](https://www.bibimodel.com/leaderboard/)
[![GPT Image 2.6 Pro #1 Image](https://www.bibimodel.com/badges/gpt-image-2-6.svg)](https://www.bibimodel.com/models/gpt-image-2-6/)
[![Seedance 2.6 #1 Video](https://www.bibimodel.com/badges/seedance-2-6.svg)](https://www.bibimodel.com/models/seedance-2-6/)
[![Kling 4.5 Preview #2 Video](https://www.bibimodel.com/badges/kling-4-5.svg)](https://www.bibimodel.com/models/kling-4-5/)
[![Nano Banana 3 #2 Image](https://www.bibimodel.com/badges/nano-banana-3.svg)](https://www.bibimodel.com/models/nano-banana-3/)

Open **CC BY 4.0** benchmark data from **[BiBi Model AI Benchmark Lab](https://www.bibimodel.com/)** comparing **36 active AI image (18) and video (18) generation models** across **8 capability dimensions each** — updated **2026-12-27**.

- **Interactive Side-by-Side Portal (Synced Videos & Images):** [https://www.bibimodel.com/leaderboard/](https://www.bibimodel.com/leaderboard/)
- **Open Data Explorer (GitHub Pages):** [https://fobell.github.io/bibimodel-ai-benchmark/](https://fobell.github.io/bibimodel-ai-benchmark/)
- **Live JSON API (CORS-Enabled, Zero Auth):** [https://www.bibimodel.com/data/v1/leaderboard.json](https://www.bibimodel.com/data/v1/leaderboard.json)
- **Flat CSV Download:** [https://www.bibimodel.com/leaderboard/bibimodel-v2.csv](https://www.bibimodel.com/leaderboard/bibimodel-v2.csv)
- **Hugging Face Dataset Mirror:** [https://huggingface.co/datasets/fobell/bibimodel-ai-benchmark](https://huggingface.co/datasets/fobell/bibimodel-ai-benchmark)
- **Kaggle Dataset (CC BY 4.0):** [https://www.kaggle.com/datasets/fobellfan/bibi-model-ai-benchmark](https://www.kaggle.com/datasets/fobellfan/bibi-model-ai-benchmark)
- **Official YouTube Lab Clips (1080p + Native Audio):** [https://www.youtube.com/@bibimodellab](https://www.youtube.com/@bibimodellab)

## Why BiBi Score v2.0?

Composite AI leaderboards often blend API price directly into quality scores—making cheap budget models outrank higher-craft flagships—or keep retired endpoints sitting in the top three. **BiBi Score v2.0** fixes both:

- **Pure Capability (`overallScore`, 0–100):** Weighted mean across 8 Image or 8 Video quality dimensions.
- **Dollar Efficiency (`valueScore`, 0–100):** Reported separately from capability, normalized against verified USD cost per usable output.
- **Retired Endpoints Excluded:** Retired models (e.g., Gemini Omni 1.1 Flash, retired Dec 5, 2026) are excluded from active rankings.
- **Transparent Evidence Labels:** `Human+AI Lab` preserves historical Round 1–2 blind human panel anchors; `AI Lab Verified` denotes standardized multimodal frame, pixel, OCR, alpha, and `ffprobe` audio checks.

## Top 10 AI Image Models (BiBi Score v2.0)

| Rank | Model | Tier | Overall | Value | Typical USD | Method |
|---:|---|---|---:|---:|---|---|
| 1 | [**GPT Image 2.6 Pro**](https://www.bibimodel.com/models/gpt-image-2-6/) | S | **93.3** | 74.6 | $0.045 / img | AI Lab Verified |
| 2 | [**Nano Banana 3**](https://www.bibimodel.com/models/nano-banana-3/) | S | **93.0** | 71.0 | $0.060 / img | AI Lab Verified |
| 3 | [**Seedream 5.5**](https://www.bibimodel.com/models/seedream-5-5/) | S | **91.6** | 73.5 | $0.045 / img | AI Lab Verified |
| 4 | [**GPT Image 2.5**](https://www.bibimodel.com/compare/best-ai-image-model/) | S | **90.3** | 77.6 | $0.025–$0.030 / img | Human+AI Lab |
| 5 | [**Midjourney V8.2**](https://www.bibimodel.com/models/midjourney-v8-2/) | S | **89.0** | 70.5 | $0.050 / img (sub) | AI Lab Verified |
| 6 | [**Nano Banana Pro**](https://www.bibimodel.com/compare/nano-banana-vs-nano-banana-pro/) | S | **89.0** | 58.6 | $0.134 / img ($0.24 4K) | AI Lab Verified |
| 7 | [**GPT Image 2.6 Fast**](https://www.bibimodel.com/models/gpt-image-2-6/) | A | **87.5** | 80.7 | $0.020 / img (est) | AI Lab Verified |
| 8 | [**Qwen Image 3.0**](https://www.bibimodel.com/models/qwen-image-3-0/) | A | **87.1** | 73.4 | $0.035 / img | AI Lab Verified |
| 9 | [**Kling Image 4.0**](https://www.bibimodel.com/models/kling-image-4-0/) | A | **86.3** | 75.7 | $0.028 / img | AI Lab Verified |
| 10 | [**Seedream 5.0 Pro**](https://www.bibimodel.com/compare/seedream-5-5-vs-5-0-pro/) | A | **85.6** | 63.0 | $0.063–$0.075 / img | Human+AI Lab |

Full 18-model matrix: [Image Benchmark Matrix](https://fobell.github.io/bibimodel-ai-benchmark/image-models.html) · [Best AI Image Model Guide](https://www.bibimodel.com/compare/best-ai-image-model/)

## Top 10 AI Video Models (BiBi Score v2.0)

| Rank | Model | Tier | Overall | Value | Typical USD | Method |
|---:|---|---|---:|---:|---|---|
| 1 | [**Seedance 2.6**](https://www.bibimodel.com/models/seedance-2-6/) | S | **92.4** | 64.3 | $1.26 720p · $3.11 1080p | AI Lab Verified |
| 2 | [**Kling 4.5 Preview**](https://www.bibimodel.com/models/kling-4-5/) | S | **91.0** | 63.7 | $0.33 draft · $1.25 1080p | AI Lab Verified |
| 3 | [**HappyWan Prime**](https://www.bibimodel.com/video/happywan-prime/) | S | **89.3** | 63.3 | $0.81–$1.20 / 5s 1080p | AI Lab Verified |
| 4 | [**Seedance 2.6 Flash**](https://www.bibimodel.com/models/seedance-2-6/) | S | **88.0** | 77.2 | $0.65 720p · $1.30 1080p | AI Lab Verified |
| 5 | [**Wan 3.0 Prime**](https://www.bibimodel.com/video/wan-3-0-prime/) | A | **86.5** | 67.1 | $0.70 720p · $0.95 1080p | AI Lab Verified |
| 6 | [**PixVerse V7**](https://www.bibimodel.com/models/pixverse-v7/) | A | **85.8** | 69.4 | $0.18–$0.85 / 5s 1080p | AI Lab Verified |
| 7 | [**Seedance 2.5**](https://www.bibimodel.com/models/seedance-2-5/) | A | **84.9** | 61.5 | $1.16 / 5s 720p | Human+AI Lab |
| 8 | [**MiniMax H3 Max**](https://www.bibimodel.com/models/minimax-h3-max/) | A | **84.5** | 67.2 | $0.90 / 5s 1080p | AI Lab Verified |
| 9 | [**Kling 4.0**](https://www.bibimodel.com/models/kling-4-0/) | A | **84.3** | 60.4 | $0.79 720p · $1.18 1080p | Human+AI Lab |
| 10 | [**FLUX 3.1 Video**](https://www.bibimodel.com/compare/flux-3-1-video-vs-flux-3/) | A | **83.1** | 60.3 | $1.15 / 5s 1080p | AI Lab Verified |

Full 18-model matrix: [Video Benchmark Matrix](https://fobell.github.io/bibimodel-ai-benchmark/video-models.html) · [Best AI Video Model Guide](https://www.bibimodel.com/compare/best-ai-video-model/)

## 12 Use-Case Recommendations

- **Image — All-around image leader:** [GPT Image 2.6 Pro](https://www.bibimodel.com/models/gpt-image-2-6/) (93.3, $0.045 / img) — Top accuracy on text, RGBA alpha stickers, charts & complex multi-constraint briefs.
- **Image — Natural optics & portraits:** [Nano Banana 3](https://www.bibimodel.com/models/nano-banana-3/) (96, $0.060 / img) — Crisp studio lighting, natural skin textures, and zero waxy highlights on US lifestyle scenes.
- **Image — Multi-line copy & flyers:** [GPT Image 2.6 Pro](https://www.bibimodel.com/image/ai-flyer-generator/) (96, $0.045 / img) — 20/20 R3 covers & 12/12 flyer lines verbatim with clean typographic hierarchy.
- **Image — Editorial mood & film grain:** [Midjourney V8.2](https://www.bibimodel.com/models/midjourney-v8-2/) (98, $0.050 / img) — Unmatched color grading, composition & organic atmosphere—now with cleaner plaque text.
- **Image — Manga & cel-shaded scenes:** [Niji 8](https://www.bibimodel.com/models/niji-8/) (97, $0.050 / img) — Purpose-built anime linework, readable background signage, and expressive action lighting.
- **Image — Low-cost scale & open weights:** [GPT Image 2.5](https://www.bibimodel.com/compare/gpt-image-2-5-vs-seedream-5-0-pro/) (77.6, $0.025–$0.030) — 98% R1–R2 pass rate at $0.025/1K; pair with Z-Image Turbo ($0.008) for self-hosted scale.
- **Video — All-around video leader:** [Seedance 2.6](https://www.bibimodel.com/models/seedance-2-6/) (92.4, $1.26 / 5s 720p) — Highest overall physics, 1080p/4K fidelity, 70 multimodal refs & clean 32 kHz native audio.
- **Video — 15s–45s unbroken shots:** [Kling 4.5 Preview](https://www.bibimodel.com/models/kling-4-5/) (94, $0.33 draft · $1.25) — Unbroken 15s Steadicam lighting continuity + first/last frame interpolation & 480p drafts.
- **Video — Production speed + quality:** [Seedance 2.6 Flash](https://www.bibimodel.com/compare/seedance-2-6-vs-2-6-flash/) (88, $0.65 720p · $1.30) — Native 1080p framing matching Flagship with 32 kHz audio at ~50% lower token billing.
- **Video — Under-$0.50 clips & 9:16 ads:** [MiniMax H3](https://www.bibimodel.com/models/minimax-h3/) (79.2, $0.50 / 5s 2K) — Best dollar efficiency for high-volume ads (8/8 R2 human pass). Pair w/ Gemini Omni 1.2 ($0.35).
- **Video — Character & prop consistency:** [Seedance 2.6](https://www.bibimodel.com/compare/seedance-2-6-vs-kling-4-5/) (93, $1.26 / 5s 720p) — Up to 70 mixed inputs; use Kling 4.0 when you specifically need 15-asset Omni Ref & 4K HDR.
- **Video — Music, atmosphere & low $/s:** [PixVerse V7](https://www.bibimodel.com/models/pixverse-v7/) (87, $0.85 / 5s 1080p) — Rich stylized color, brass/jazz ambience & long-duration headroom for music visuals.

## Featured Matched-Prompt Comparisons

- [Seedance 2.6 vs 2.5 (3 English scenarios, 9 synced clips)](https://www.bibimodel.com/compare/seedance-2-6-vs-2-5/)
- [Midjourney V8.2 vs ChatGPT / GPT Image 2.6 Pro](https://www.bibimodel.com/compare/midjourney-vs-chatgpt/)
- [Midjourney V8.2 vs Google Nano Banana 3](https://www.bibimodel.com/compare/midjourney-vs-nano-banana/)
- [Nano Banana 3 vs Pro vs 2.1 (3-way English suites)](https://www.bibimodel.com/compare/nano-banana-vs-nano-banana-pro/)
- [Kling 4.5 Preview vs Kling 4.0](https://www.bibimodel.com/compare/kling-4-5-vs-kling-4-0/)
- [PixVerse V7 vs Kling 4.5 Preview](https://www.bibimodel.com/compare/pixverse-v7-vs-kling-4-5/)
- [GPT Image 2.5 vs Seedream 5.0 Pro (18 blind briefs)](https://www.bibimodel.com/compare/gpt-image-2-5-vs-seedream-5-0-pro/)

## Quickstart (Python, Zero Dependencies)

```bash
python3 scripts/query_bibimodel.py --category video --top 10
python3 scripts/query_bibimodel.py --category image --sort value --top 8
python3 scripts/query_bibimodel.py --live --category video --top 5
```

## Files in `data/`

| File | Description |
|---|---|
| `data/overall_leaderboard_v2.csv` | Flat CSV of all 36 active Image + Video models |
| `data/overall_image_leaderboard_v2.jsonl` | 18 active Image models with 8-dimension sub-scores |
| `data/overall_video_leaderboard_v2.jsonl` | 18 active Video models with 8-dimension sub-scores |
| `data/scenario_recommendations.jsonl` | 12 scenario-based winner recommendations |
| `data/blind_scores.csv` / `.jsonl` | Historical Rounds 1–2 blind-graded scores (47 model-job rows) |
| `data/objective_checks.jsonl` | Objective file, OCR, alpha, chart & audio checks |
| `data/pricing_changelog.jsonl` | Verified USD API price-change & retirement log |
| `data/models_catalog.json` | Full tested AI model catalog |

## Citation (BibTeX)

```bibtex
@dataset{bibimodel_benchmark_2026,
  author = {{BiBi Model AI Benchmark Lab}},
  title = {{BiBi Score v2.0: Open Multi-Dimension AI Image and Video Benchmark Dataset}},
  year = {2026},
  version = {2.0.0},
  url = {https://www.bibimodel.com/leaderboard/},
  note = {Licensed under CC BY 4.0. Mirror: https://github.com/fobell/bibimodel-ai-benchmark}
}
```

## License

Published under **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**. Free for research, FinOps dashboards, benchmarks, and commercial articles with attribution and a link to [https://www.bibimodel.com/leaderboard/](https://www.bibimodel.com/leaderboard/).
