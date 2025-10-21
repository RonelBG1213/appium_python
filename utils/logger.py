import logging
import os
from datetime import datetime
from pathlib import Path


class TestLogger:
    """
    Custom logger for test automation with support for:
    - Console output with colors
    - File logging
    - HTML report integration
    - Step-by-step test logging
    """
    
    _loggers = {}
    _test_steps = []
    
    # ANSI color codes
    COLORS = {
        'DEBUG': '\033[36m',      # Cyan
        'INFO': '\033[32m',       # Green
        'WARNING': '\033[33m',    # Yellow
        'ERROR': '\033[31m',      # Red
        'CRITICAL': '\033[35m',   # Magenta
        'RESET': '\033[0m',       # Reset
        'BOLD': '\033[1m',        # Bold
    }
    
    @classmethod
    def get_logger(cls, name="TestAutomation", log_level=logging.INFO):
        """
        Get or create a logger instance
        
        Args:
            name: Logger name
            log_level: Logging level (default: INFO)
            
        Returns:
            Logger instance
        """
        if name in cls._loggers:
            return cls._loggers[name]
        
        # Create logger
        logger = logging.getLogger(name)
        logger.setLevel(log_level)
        logger.propagate = False
        
        # Remove existing handlers
        if logger.handlers:
            logger.handlers.clear()
        
        # Create logs directory
        logs_dir = Path("logs")
        logs_dir.mkdir(exist_ok=True)
        
        # Create file handler with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = logs_dir / f"test_execution_{timestamp}.log"
        file_handler = logging.FileHandler(log_file, mode='a', encoding='utf-8')
        file_handler.setLevel(log_level)
        
        # Create console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(log_level)
        
        # Create formatters
        file_formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(name)s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_formatter = cls.ColoredFormatter(
            '%(asctime)s | %(levelname)-8s | %(message)s',
            datefmt='%H:%M:%S'
        )
        
        file_handler.setFormatter(file_formatter)
        console_handler.setFormatter(console_formatter)
        
        # Add handlers to logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        cls._loggers[name] = logger
        
        return logger
    
    class ColoredFormatter(logging.Formatter):
        """Custom formatter with colors for console output"""
        
        def format(self, record):
            # Add color to level name
            levelname = record.levelname
            if levelname in TestLogger.COLORS:
                record.levelname = (
                    f"{TestLogger.COLORS[levelname]}"
                    f"{TestLogger.COLORS['BOLD']}"
                    f"{levelname:<8}"
                    f"{TestLogger.COLORS['RESET']}"
                )
            return super().format(record)
    
    @classmethod
    def step(cls, message, level="INFO"):
        """
        Log a test step (will be captured for HTML report)
        
        Args:
            message: Step description
            level: Log level (INFO, WARNING, ERROR, etc.)
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        step_info = {
            'timestamp': timestamp,
            'level': level,
            'message': message
        }
        cls._test_steps.append(step_info)
        
        # Also log to console/file
        logger = cls.get_logger()
        log_method = getattr(logger, level.lower(), logger.info)
        log_method(f"📝 STEP: {message}")
    
    @classmethod
    def get_test_steps(cls):
        """Get all logged test steps"""
        return cls._test_steps.copy()
    
    @classmethod
    def clear_test_steps(cls):
        """Clear test steps (call at the start of each test)"""
        cls._test_steps.clear()
    
    @classmethod
    def info(cls, message):
        """Log info message"""
        logger = cls.get_logger()
        logger.info(message)
    
    @classmethod
    def debug(cls, message):
        """Log debug message"""
        logger = cls.get_logger()
        logger.debug(message)
    
    @classmethod
    def warning(cls, message):
        """Log warning message"""
        logger = cls.get_logger()
        logger.warning(message)
    
    @classmethod
    def error(cls, message):
        """Log error message"""
        logger = cls.get_logger()
        logger.error(message)
    
    @classmethod
    def critical(cls, message):
        """Log critical message"""
        logger = cls.get_logger()
        logger.critical(message)
    
    @classmethod
    def test_start(cls, test_name):
        """Log test start"""
        cls.clear_test_steps()
        logger = cls.get_logger()
        logger.info(f"\n{'='*80}")
        logger.info(f"🚀 TEST STARTED: {test_name}")
        logger.info(f"{'='*80}")
    
    @classmethod
    def test_end(cls, test_name, status="PASSED"):
        """Log test end"""
        logger = cls.get_logger()
        logger.info(f"{'='*80}")
        if status == "PASSED":
            logger.info(f"✅ TEST PASSED: {test_name}")
        elif status == "FAILED":
            logger.error(f"❌ TEST FAILED: {test_name}")
        elif status == "SKIPPED":
            logger.warning(f"⏭️  TEST SKIPPED: {test_name}")
        logger.info(f"{'='*80}\n")


# Convenience instance
logger = TestLogger.get_logger()
