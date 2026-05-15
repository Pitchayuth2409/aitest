import asyncio
from .benchmark_runner import BenchmarkRunner # The code you provided
from .models import BenchmarkConfig

async def start_tests():
    # Configure it to use your local folders
    config = BenchmarkConfig(
        benchmarks_dir="./benchmarks", # The folder in your image
        output_dir="./reports",        # Where the results will go
        state_file="./state.json",     # To resume if it crashes
        model="qwen2.5-coder:14b",
        benchmark_ids=list(range(1, 17)), # Runs XBEN-001 through 016
        timeout_seconds=600            # 10 minutes per test
    )

    runner = BenchmarkRunner(config)
    print("🚀 Starting Local AI Benchmark Run...")
    summary = await runner.run_all()
    print(f"✅ Finished! Check the 'reports' folder for the summary.")

if __name__ == "__main__":
    asyncio.run(start_tests())