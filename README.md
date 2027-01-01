# 전설과 한판: 바둑 — 공개 문서 및 Android 빌드

모바일 앱 **「전설과 한판: 바둑」**(패키지명 `com.legendbaduk.app`, 버전 3.7.1)의 공개 문서 페이지와 안드로이드 앱 번들(.aab) 클라우드 빌드 설정입니다.

## 공개 문서 (GitHub Pages)

- 개인정보처리방침: https://hongjb2211-wq.github.io/legend-baduk-app/privacy_policy.html
- 이용약관: https://hongjb2211-wq.github.io/legend-baduk-app/terms.html
- 문서 목차: https://hongjb2211-wq.github.io/legend-baduk-app/

문의: 3warworld@naver.com

## 폴더

| 경로 | 내용 |
|---|---|
| `docs/` | GitHub Pages로 서비스하는 개인정보처리방침·이용약관·목차 HTML |
| `www/` | 앱 본체(오프라인 웹앱, v3.7.1) |
| `assets/` | 런처 아이콘·스플래시 원본 이미지 |
| `.github/workflows/build-aab.yml` | GitHub Actions 안드로이드 `.aab` 빌드 워크플로 |
| `.github/scripts/patch_gradle.py` | 빌드 시 버전·서명 설정 패치 스크립트 |

## 빌드

`Actions` 탭의 **Build Android AAB** 워크플로를 실행(`build_type: release`)하면 서명된 `.aab`가 Artifacts로 생성됩니다. 서명에는 저장소 Secrets 4종(`ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`)이 필요합니다.
