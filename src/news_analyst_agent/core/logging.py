# src/news_analyst_agent/core/logging.py
import logging
import sys
import structlog

from news_analyst_agent.config import get_settings


def configure_logging() -> None:
    """프로세스 시작 시 한 번 호출. 로깅 포맷을 환경에 맞게 설정."""
    settings = get_settings()

    # 표준 logging 모듈의 기본 설정 — structlog가 이걸 통해 출력함
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=settings.log_level,
    )

    # 공통 processor chain — 모든 로그가 거쳐 가는 변환 단계들
    processors = [
        structlog.contextvars.merge_contextvars,  # 컨텍스트 변수 병합 (trace_id 등)
        structlog.processors.add_log_level,  # 로그 레벨 추가
        structlog.processors.TimeStamper(fmt="iso", utc=True),  # UTC ISO 타임스탬프
        structlog.processors.StackInfoRenderer(),  # 스택 정보 포맷
        structlog.processors.format_exc_info,  # 예외 포맷
    ]

    # 환경에 따라 마지막 렌더러만 바꿈
    if settings.app_env == "production":
        processors.append(structlog.processors.JSONRenderer())
    else:
        processors.append(structlog.dev.ConsoleRenderer(colors=True))

    structlog.configure(
        processors=processors,
        wrapper_class=structlog.make_filtering_bound_logger(getattr(logging, settings.log_level)),
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )


def get_logger(name: str) -> structlog.stdlib.BoundLogger:
    """모듈에서 `log = get_logger(__name__)` 식으로 사용."""
    return structlog.get_logger(name)
