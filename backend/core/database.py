import asyncpg
from contextlib import asynccontextmanager
from loguru import logger
from typing import AsyncGenerator

from core.config import settings

db_pool = None


async def init_db():
    """Initialize database connection pool"""
    global db_pool
    try:
        db_pool = await asyncpg.create_pool(
            settings.database_url,
            min_size=5,
            max_size=20,
            command_timeout=60,
        )
        logger.info("Database connection pool initialized")
    except Exception as e:
        logger.error(f"Failed to initialize database: {str(e)}")
        raise


async def close_db():
    """Close database connection pool"""
    global db_pool
    if db_pool:
        try:
            await db_pool.close()
            logger.info("Database connection pool closed")
        except Exception as e:
            logger.error(f"Error closing database pool: {str(e)}")


@asynccontextmanager
async def get_db_connection():
    """Get a database connection from the pool"""
    if not db_pool:
        raise RuntimeError("Database not initialized")
    
    async with db_pool.acquire() as connection:
        yield connection


async def get_db_connection_direct() -> asyncpg.Connection:
    """Get a direct database connection"""
    if not db_pool:
        raise RuntimeError("Database not initialized")
    
    return await db_pool.acquire()
