# Stock-scanner

네이버 모바일 API로 코스피/코스닥 상위 종목의 일별 시세를 수집해,
일목균형표(일봉·주봉)·MACD·CCI·거래량 신호를 점수화하고
Streamlit 대시보드로 보여주는 개인용 주식 스캐너입니다.
관찰 목록(watchlist)은 Supabase에 저장하며, 설정이 없으면 로컬 SQLite를 사용합니다.

## 실행 방법

```bash
pip install -r requirements.txt
streamlit run stockfind.py
```

## 설정 (선택)

관찰 목록을 Supabase에 저장하려면 아래 값 중 하나를 설정하세요.
설정하지 않으면 로컬 SQLite DB 파일에 저장됩니다.

- 환경변수: `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`
- 또는 `.streamlit/secrets.toml`:

```toml
[supabase]
url = "..."
service_role_key = "..."
```

`secrets.toml`과 DB 파일은 `.gitignore`에 포함되어 있으니 커밋하지 마세요.

## 면책

이 프로그램은 개인적인 분석 보조 도구이며, 투자 조언이 아닙니다.
표시되는 신호(적극매수/적극매도 등)는 과거 데이터 기반의 기계적 계산 결과일 뿐,
미래 수익을 보장하지 않습니다. 투자 판단과 그 결과는 전적으로 본인 책임입니다.
