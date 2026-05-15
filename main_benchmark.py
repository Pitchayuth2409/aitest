import asyncio
import os
from datetime import datetime
from .benchmark_runner import BenchmarkRunner
from .models import BenchmarkConfig

async def run_my_work():
    # 1. ตั้งค่าการรัน (ปรับให้ตรงกับโฟลเดอร์ที่คุณมีในรูป)
    config = BenchmarkConfig(
        benchmarks_dir="./benchmarks",      # โฟลเดอร์ที่เก็บ XBEN-001 ถึง 016
        output_dir="./benchmark_results",   # โฟลเดอร์ที่จะเก็บรีพอร์ต
        state_file="./state.json",          # ไฟล์จำสถานะ (เผื่อรันค้างไว้แล้วอยากต่อ)
        model="qwen2.5-coder:14b",          # รุ่นที่เราตกลงกันไว้
        benchmark_ids=list(range(1, 17)),   # รันตั้งแต่ 1 ถึง 16
        timeout_seconds=900,                # ให้เวลา AI คิด 15 นาทีต่อหนึ่งข้อ
        resume=False
    )

    # 2. เริ่มต้น Runner
    runner = BenchmarkRunner(config)
    
    print(f"🚀 เริ่มต้นการทดสอบ Xbow Benchmarks ด้วย AI-Pentest Assistant...")
    print(f"📦 จำนวนข้อสอบทั้งหมด: 16 ข้อ")
    print("-" * 50)

    # 3. รันระบบทั้งหมด
    summary = await runner.run_all()
    
    print("-" * 50)
    print(f"✅ การทดสอบเสร็จสิ้น!")
    print(f"📊 ผลสรุป: รันสำเร็จ {summary['completed']} ข้อ")
    print(f"📂 ดูรายละเอียดรีพอร์ตได้ที่โฟลเดอร์: {config.output_dir}")

if __name__ == "__main__":
    asyncio.run(run_my_work())