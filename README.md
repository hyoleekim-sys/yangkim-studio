# 양킴스튜디오 포트폴리오 사이트

주소: https://hyoleekim-sys.github.io/yangkim-studio/

단일 파일(`index.html`) 사이트입니다. HTML·CSS·JS가 모두 한 파일에 들어 있어서
GitHub에서 `index.html`만 고치면 바로 반영됩니다(반영까지 1~2분).

## 구성
- `index.html` — 사이트 전체
- `og.png` — 카카오톡·SNS 공유 시 보이는 미리보기 이미지(1200×630)
- `favicon.svg` — 탭 아이콘

## 실제 작업 사진·영상 넣기
1. `images/` 폴더를 만들고 작업 파일을 올립니다. (예: `images/work-01.jpg`)
2. `index.html`에서 해당 작품 카드의
   ```html
   <div class="frame-art art-1" aria-hidden="true"></div>
   ```
   를 지우고
   ```html
   <img src="images/work-01.jpg" alt="칠갑마루 캐릭터 홍보영상 스틸">
   ```
   또는 영상이면
   ```html
   <video src="images/work-01.mp4" autoplay muted loop playsinline></video>
   ```
   로 바꿉니다. 프레임 비율(PC 16:10 / 모바일 4:3)은 자동으로 맞춰집니다.

## 문구 바꾸기
- 히어로: `h1` 안의 네 줄, `.hero-lead`
- 누구를 위한 페이지인가: `.who` 섹션
- 1장 어려움: `#difficulty` 섹션
- 2장 대안(1:1): `#answer` 섹션
- 3장 작업: `#works` 섹션
- 4장 과정: `#process` 섹션
- 5장 문의: `#contact` 섹션

연락처·주소·사업자번호는 `#contact`와 `footer`에 있습니다.
