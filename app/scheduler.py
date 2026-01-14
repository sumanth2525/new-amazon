"""Background scheduler for periodic ingestion"""
import asyncio
import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.config import settings
from app.ingest.ingest_runner import IngestRunner

logger = logging.getLogger(__name__)

scheduler = AsyncIOScheduler()
ingest_runner = IngestRunner()


async def scheduled_ingestion():
    """Periodic ingestion task"""
    try:
        logger.info("Starting scheduled ingestion run")
        await ingest_runner.run_ingestion()
        logger.info("Scheduled ingestion completed")
    except Exception as e:
        logger.error(f"Scheduled ingestion failed: {e}", exc_info=True)


def start_scheduler():
    """Start the background scheduler"""
    interval_seconds = settings.INGEST_INTERVAL_SECONDS
    scheduler.add_job(
        scheduled_ingestion,
        'interval',
        seconds=interval_seconds,
        id='ingestion_job',
        replace_existing=True
    )
    scheduler.start()
    logger.info(f"Scheduler started with interval: {interval_seconds} seconds")


def stop_scheduler():
    """Stop the background scheduler"""
    scheduler.shutdown()
    logger.info("Scheduler stopped")

