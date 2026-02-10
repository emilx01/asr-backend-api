from ninja import Router

router = Router()

@router.get("/health")
def health_check(request):
    return {"status": "ok"}

@router.get("/version")
def version(request):
    return {"version": "1.0.0"}