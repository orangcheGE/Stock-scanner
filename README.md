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

## Supabase 설정 (관찰 목록 영구 저장)

설정하지 않으면 관찰 목록은 임시 SQLite에 저장되며,
Streamlit Cloud 재시작 후 사라집니다. 영구 저장하려면 아래 두 단계가 모두 필요합니다.

### 1) watchlist 테이블 만들기

Supabase 프로젝트의 **SQL Editor**에서 실행하세요.

```sql
create table if not exists public.watchlist (
    code text primary key,
    name text not null,
    market text not null,
    added_at text not null,
    baseline_date text not null,
    baseline_price double precision not null
);
```

### 2) Streamlit secrets 넣기

Streamlit Cloud 앱의 **Settings → Secrets**에 아래 둘 중 한 형식으로 넣으세요.
값은 Supabase 프로젝트의 **Settings → API**에서 확인할 수 있습니다
(URL은 Project URL, 키는 `service_role` 키).

평평한 형식:

```toml
SUPABASE_URL = "https://프로젝트ID.supabase.co"
SUPABASE_SERVICE_ROLE_KEY = "service_role 키"
```

섹션 형식:

```toml
[supabase]
url = "https://프로젝트ID.supabase.co"
service_role_key = "service_role 키"
```

넣은 뒤 앱을 재시작(Reboot)하면 관찰 목록 화면에
"저장소: Supabase 영구 DB (연결됨)"이 표시됩니다.
로컬 실행 시에는 환경변수 `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`나
`.streamlit/secrets.toml`을 써도 됩니다.

> ⚠️ `service_role` 키는 DB 보안 규칙(RLS)을 우회하는 관리자 키입니다.
> 코드나 저장소에 커밋하지 말고 Streamlit secrets에만 넣으세요.
> 앱 주소만 알면 누구나 관찰 목록을 바꿀 수 있으니, 앱 공유 범위를 확인하세요.

## 면책

이 프로그램은 개인적인 분석 보조 도구이며, 투자 조언이 아닙니다.
표시되는 신호(적극매수/적극매도 등)는 과거 데이터 기반의 기계적 계산 결과일 뿐,
미래 수익을 보장하지 않습니다. 투자 판단과 그 결과는 전적으로 본인 책임입니다.
