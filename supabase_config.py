"""Supabase 설정 파싱과 에러 메시지 생성 (순수 함수 모음).

Streamlit secrets는 넣는 방식에 따라 모양이 달라진다.
아래 두 형식과 환경변수를 모두 인식한다.

    [supabase]                      SUPABASE_URL = "https://....supabase.co"
    url = "https://...."            SUPABASE_SERVICE_ROLE_KEY = "..."
    service_role_key = "..."
"""

URL_KEYS = ("url", "SUPABASE_URL", "supabase_url")
KEY_KEYS = (
    "service_role_key",
    "SUPABASE_SERVICE_ROLE_KEY",
    "supabase_service_role_key",
    "SUPABASE_KEY",
    "supabase_key",
)


def _get(mapping, key):
    try:
        return mapping.get(key)
    except Exception:
        return None


def _clean(value):
    if value is None:
        return None
    text = str(value).strip().strip('"').strip("'").strip()
    return text or None


def _first(sources, keys):
    for source in sources:
        if source is None:
            continue
        for key in keys:
            value = _clean(_get(source, key))
            if value:
                return value
    return None


def parse_supabase_config(secrets=None, environ=None):
    """(url, key) 튜플을 반환하고, 둘 중 하나라도 없으면 None."""
    section = _get(secrets, "supabase") if secrets is not None else None
    sources = [section, secrets, environ]
    url = _first(sources, URL_KEYS)
    key = _first(sources, KEY_KEYS)
    if not url or not key:
        return None
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url.rstrip("/"), key


def missing_supabase_settings(secrets=None, environ=None):
    """빠진 설정 이름 목록. 값 자체는 절대 포함하지 않는다."""
    section = _get(secrets, "supabase") if secrets is not None else None
    sources = [section, secrets, environ]
    missing = []
    if not _first(sources, URL_KEYS):
        missing.append("SUPABASE_URL (또는 [supabase] url)")
    if not _first(sources, KEY_KEYS):
        missing.append("SUPABASE_SERVICE_ROLE_KEY (또는 [supabase] service_role_key)")
    return missing


def describe_supabase_error(status_code, body_text, key=None):
    """HTTP 에러를 키 노출 없이 이해하기 쉬운 한국어 문장으로 바꾼다."""
    detail = (body_text or "").strip()
    if key:
        detail = detail.replace(key, "***")
    if len(detail) > 300:
        detail = detail[:300] + "…"

    hints = {
        400: "요청 형식이 맞지 않습니다. watchlist 테이블 컬럼 이름이 README의 SQL과 같은지 확인하세요.",
        401: "키가 올바르지 않습니다. Streamlit secrets의 service_role_key 값을 다시 확인하세요.",
        403: "권한이 없습니다. anon 키가 아니라 service_role 키를 넣었는지 확인하세요.",
        404: "watchlist 테이블이 없을 수 있습니다. Supabase SQL Editor에서 README의 테이블 생성 SQL을 실행하세요.",
    }
    hint = hints.get(status_code, "Supabase 프로젝트 상태와 URL을 확인하세요.")
    message = f"Supabase 요청 실패 (HTTP {status_code}). {hint}"
    if detail:
        message += f" 응답: {detail}"
    return message
