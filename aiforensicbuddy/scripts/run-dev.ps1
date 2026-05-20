# Run AiForensicbuddy locally (two terminals recommended)
# Terminal 1 — API:
#   uvicorn aiforensicbuddy.backend.api:app --reload --port 8000
# Terminal 2 — UI:
#   cd aiforensicbuddy/frontend; npm install; npm run dev

Write-Host "AiForensicbuddy dev"
Write-Host "1) From project root: uvicorn aiforensicbuddy.backend.api:app --reload --port 8000"
Write-Host "2) cd aiforensicbuddy/frontend && npm install && npm run dev"
Write-Host "Open http://localhost:5173"
