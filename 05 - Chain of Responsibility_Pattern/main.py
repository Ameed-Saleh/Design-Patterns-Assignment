from pathlib import Path

from handlers import ConsoleHandler, FileHandler, SmsHandler
from log_level import LogLevel
from sms_sender import SmsSender


def main() -> None:
    log_path = Path(__file__).with_name("application.log")

    sms_handler = SmsHandler(SmsSender(), "System administrator")
    file_handler = FileHandler(log_path, sms_handler)
    logger = ConsoleHandler(file_handler)

    print("ERROR example")
    logger.log(LogLevel.ERROR, "Could not save the report")

    print("\nFATAL example")
    logger.log(LogLevel.FATAL, "The application cannot continue")

    print(f"\nLog file: {log_path}")


if __name__ == "__main__":
    main()
