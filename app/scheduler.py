from apscheduler.schedulers.background import BackgroundScheduler

from app.db import SessionLocal
from app.simulator import repository
from app.simulator.service import generate_and_save_activity

scheduler = BackgroundScheduler()


def activity_tick():
    db = SessionLocal()
    try:
        company_ids = repository.get_all_company_ids(db)
        if not company_ids:
            print("[scheduler] tick: no companies yet, skipping")
            return
        total = 0
        for company_id in company_ids:
            total += generate_and_save_activity(db, company_id, count=5)
        print(
            f"[scheduler] tick: {total} activities across "
            f"{len(company_ids)} companies"
        )
    finally:
        db.close()


def start_scheduler():
    scheduler.add_job(
        activity_tick,
        "interval",
        seconds=10,
        id="activity_tick",
        replace_existing=True,
    )
    scheduler.start()
    print("[scheduler] started: activity_tick every 10s")


def stop_scheduler():
    scheduler.shutdown()
    print("[scheduler] stopped")
