from fastapi import APIRouter
from ...models.schemas import BenchmarkRunRequest, BenchmarkSummaryResponse
from ...services.benchmark_service import benchmark_service

router = APIRouter(prefix="/v1/benchmark", tags=["Diagnostic Benchmarking"])

@router.get("/tests")
def get_diagnostic_tests():
    return benchmark_service.get_test_items()

@router.post("/run", response_model=BenchmarkSummaryResponse)
def run_benchmark(req: BenchmarkRunRequest):
    return benchmark_service.run_benchmark(req)
