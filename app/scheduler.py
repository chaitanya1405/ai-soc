import random

from apscheduler.schedulers.background import BackgroundScheduler

from app.db import SessionLocal
from app.detection.service import run_and_save_detection
from app.simulator import repository
from app.simulator.attacks import generate_brute_force
from app.simulator.service import generate_and_save_activity

scheduler = BackgroundScheduler()

ATTACK_PROBABILITY = 0.5


def activity_tick():
    db = SessionLocal()
    try:
        company_ids = repository.get_all_company_ids(db)
        if not company_ids:
            print("[scheduler] tick: no companies yet")
            return
        activities = 0
        incidents = 0
        for company_id in company_ids:
            activities += generate_and_save_activity(db, company_id, count=5)
            incidents += run_and_save_detection(db, company_id)
        print(
            f"[scheduler] tick: {activities} activities, "
            f"{incidents} new incident(s)"
        )
    finally:
        db.close()


def attack_tick():
    db = SessionLocal()
    try:
        company_ids = repository.get_all_company_ids(db)
        if not company_ids:
            return
        if random.random() >= ATTACK_PROBABILITY:
            return
        company_id = random.choice(company_ids)
        employee_ids = repository.get_employee_ids(db, company_id)
        if not employee_ids:
            return
        victim = random.choice(employee_ids)
        logs, _ = generate_brute_force(victim)
        repository.save_logs(db, logs)
        print(
            f"[scheduler] ATTACK: brute force on company "
            f"{company_id}, employee {victim}"
        )
    finally:
        db.close()


def start_scheduler():
    scheduler.add_job(
        activity_tick, "interval", seconds=10, id="activity_tick",
        replace_existing=True,
    )
    scheduler.add_job(
        attack_tick, "interval", seconds=25, id="attack_tick",
        replace_existing=True,
    )
    scheduler.start()
    print("[scheduler] started: activity+detect every 10s, attack check every 25s")


def stop_scheduler():
    scheduler.shutdown()
    print("[scheduler] stopped")
