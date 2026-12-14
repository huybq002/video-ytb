# 2. Công cụ & repo GitHub giúp Claude Code dựng video

Số sao lấy từ GitHub API ngày 2026-12-14. **Chưa audit mã nguồn từng repo** — đọc code & license trước khi cài vào máy có credential (nhất là các "skill" chạy shell).

## 2.1 Repo đáng xem (đã thấy qua tìm kiếm GitHub)
| Repo | ★ | Dùng để làm gì |
|---|---|---|
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | ~87K | Hệ thống "agentic video production" 12 pipeline, 100+ tool cho coding agent. Là lựa chọn "full" nếu muốn thay vì tự xây. Nặng, nhiều phụ thuộc. |
| [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | ~4K | Skill Claude Code: chủ đề → video explainer có TTS + phụ đề, vẽ bằng **Remotion**. Gần với format kênh này nhất. |
| [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | ~2.8K | Skill motion-design, đồng bộ từng từ với voiceover (Remotion). |
| [digitalsamba/agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit) | ~3K | Script + voiceover + nhạc + clip + render bằng model open-source chi phí thấp. |
| [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | ~3.8K | Danh sách 180 repo skill làm video, có chấm điểm bảo mật — nơi tra cứu tốt. |
| [sasharun/awesome-faceless](https://github.com/sasharun/awesome-faceless) | 63 | Danh sách tool faceless (TTS, video gen, editing). Nhỏ, tham khảo. |
| [jdepoix/youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) | ~8.7K | Lấy transcript video đối thủ để phân tích cấu trúc/hook (không copy). |
| [pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) | ~3.8K | **Giọng tiếng Việt của kênh**. SDK `pip install vieneu`, 25 giọng preset, 48 kHz, chạy CPU (ONNX, RTF≈0.5) hoặc GPU. Code Apache-2.0; đọc license model trên Hugging Face trước khi dùng thương mại. Chỉ dùng giọng preset, **không clone giọng người thật**. Đã test trong repo này (CPU). |
| [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) | ~5.8K | TTS Kokoro chạy local (OpenAI-compatible), có timestamps. |
| [rhasspy/piper-voices (HF)](https://huggingface.co/rhasspy/piper-voices) | – | Giọng offline cho Piper — dùng làm fallback (đã test trong repo này). |

## 2.2 Stack được chọn cho repo này (và lý do)
| Khâu | Chọn | Vì sao | Thay thế khi cần chất lượng cao hơn |
|---|---|---|---|
| Research xu hướng | `tools/research.py` + WebSearch của Claude Code + vidIQ MCP (`outliers`, `keyword_research`) | Miễn phí/đã có; outlier = bằng chứng cầu | YouTube Data API key |
| Kịch bản | Claude Code (slash command + schema ép dẫn nguồn) | Kiểm soát chất lượng & policy | – |
| Giọng đọc | **EN: edge-tts** (`en-US-AndrewMultilingualNeural`, có word timing) · **VI: VieNeu** (giọng preset `Thiện Minh`, kể chuyện miền Bắc) | Chất lượng tốt/giá 0 | ElevenLabs; Piper chỉ để test offline |
| Visual | **Minh họa SVG + sơ đồ tự vẽ** (`tools/vpipe/icons.py`, `scenes.py`: grid/flow/bars/donut/timeline/list/people...) chụp bằng Playwright, nền kem; ảnh public-domain/CC khi có mạng | Không tốn tiền, khác biệt hoá video, hợp ngách số liệu | Remotion (animation thật), video-gen (Veo/Seedance/Kling) cho cảnh minh hoạ ngắn |
| Dựng | **ffmpeg** (Ken Burns, concat, mix nhạc) + ASS captions | Ổn định, nhanh, test được | Remotion khi cần motion phức tạp |
| Thumbnail | Pillow 2 biến thể A/B | Nhanh | `vidiq_generate_thumbnail`, ảnh AI |
| Upload | Thủ công qua Studio (ban đầu) | Tránh rủi ro API/quota & giữ review của người | YouTube Data API `videos.insert` |

## 2.3 Công cụ vidIQ MCP đã kết nối sẵn trong môi trường này
`vidiq_outliers`, `vidiq_keyword_research` (mode `rising`), `vidiq_trending_videos`, `vidiq_generate_thumbnail`, `vidiq_score_title`, `vidiq_youtube_search`, `vidiq_video_transcript`, `vidiq_generate_video`… Mỗi lệnh tốn credit (5/lần cho outlier/keyword); tài khoản hiện chỉ còn 2 credit → cần nạp để chạy `/daily-research` đầy đủ.

## 2.4 Nên hay không dùng video-gen AI (Veo/Seedance/…)?
Chưa cần cho ngách business/history: tốn credit, dễ bị coi "AI slop" và phải khai báo synthetic. Dùng chọn lọc 1–2 cảnh minh hoạ/video sau khi kênh ổn.
