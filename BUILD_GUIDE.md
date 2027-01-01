# 전설과 한판: 바둑 — Android `.aab` 빌드 안내 (v3.7.1)

이 폴더는 **Capacitor 안드로이드 껍데기 프로젝트**입니다. 안에 있는 `www/`가 곧 앱 본체(v3.7.1, md5 `a7a3bdc16bd66fa65f27ae09cc9651ec`)이고, Capacitor가 이 웹앱을 안드로이드 WebView 앱으로 감싸 `.aab`(App Bundle)를 만들어 줍니다.

- 앱 ID(패키지명): `com.legendbaduk.app`
- 앱 이름: `전설과 한판: 바둑`
- 버전: `versionName 3.7.1` · `versionCode 1`
- 권한: **없음** (인터넷 권한조차 요청하지 않음 · 광고 SDK 없음 · v3.7.1은 기기 로컬 저장만 사용)

> 이 서버(작업 컨테이너)에는 Java·Node·Android SDK가 없어서 `.aab`를 여기서 직접 만들지 못했습니다.
> 대신 **GitHub Actions 클라우드 빌드**를 붙여 두었으니, PC에 안드로이드 스튜디오를 설치하지 않아도
> GitHub에서 버튼 한 번으로 진짜 서명된 `.aab`를 받을 수 있습니다.

---

> **현재 상태(2027-01-01)**: Play 업로드 키(`upload-keystore.jks`)는 이미 별도로 생성해 보관 중이며, 서명된 v3.7.1 `.aab`도 빌드 완료되었습니다. 이 공개 저장소에는 아래 `Build Android AAB` 워크플로 파일(`.github/workflows/build-aab.yml`)만 두는 것을 권장합니다. `Create Upload Keystore (1회용)` 워크플로는 공개 저장소 Artifacts로 키가 노출될 수 있어 포함하지 않았습니다.

## 방법 A — GitHub Actions로 클라우드 빌드 (권장 · 설치 0)

### 0) 저장소 만들기
1. GitHub에 **비공개(Private) 저장소** 하나를 만듭니다. 예: `legend-baduk-android`
2. 이 `android_project/` 폴더 **안의 내용 전부**를 저장소 루트에 올립니다.
   - ⚠️ `.github` 폴더(숨김 폴더)도 반드시 함께 올려야 워크플로가 동작합니다.
   - 올리면 안 되는 것: `node_modules/`, `android/`(CI가 매번 새로 만듦), `*.jks`(키는 Secret으로만).

### 1) 업로드 키(keystore) 만들기 — 딱 한 번
PC에 JDK가 없어도 됩니다. 저장소 **Actions 탭 → `Create Upload Keystore (1회용)` → Run workflow** 실행 →
끝나면 실행 화면 아래 **Artifacts**에서 `upload-keystore-DOWNLOAD-AND-KEEP-SAFE.zip`을 내려받습니다.
zip 안에 키 원본(`upload-keystore.jks`), base64 텍스트, 비밀번호, 안내문이 들어 있습니다.

> PC에 `keytool`이 있다면 직접 만들어도 같습니다:
> ```bash
> keytool -genkeypair -v -keystore upload-keystore.jks -storetype PKCS12 -alias upload \
>   -keyalg RSA -keysize 2048 -validity 10000
> ```

### 2) 저장소 Secrets 4개 등록
저장소 **Settings → Secrets and variables → Actions → New repository secret**:

| Secret 이름 | 값 |
|---|---|
| `ANDROID_KEYSTORE_BASE64` | `upload-keystore.jks.base64` 파일 내용 전체(한 줄) |
| `ANDROID_KEYSTORE_PASSWORD` | keystore 비밀번호 |
| `ANDROID_KEY_ALIAS` | `upload` |
| `ANDROID_KEY_PASSWORD` | keystore 비밀번호(동일) |

### 3) 빌드 실행 → `.aab` 내려받기
**Actions 탭 → `Build Android AAB` → Run workflow → `build_type: release` → Run workflow**.
3~6분쯤 뒤 성공하면 실행 화면 아래 **Artifacts**의 `legend-baduk-aab-release`를 내려받습니다.
그 안의 **`legend-baduk-v3.7.1-release.aab`**가 Play Console에 올릴 파일입니다.

- `build_type: debug-test`로 돌리면 디버그 키로 서명한 테스트용 `.aab`가 나옵니다(Play 업로드용 아님).
- 빌드는 `v*` 태그를 push해도 자동 실행됩니다.

---

## 방법 B — 내 PC에서 직접 빌드 (Android Studio)

준비물: Node.js 20+, JDK 21, Android SDK(compileSdk 35 / Build-Tools 최신)

```bash
cd android_project
npm install
npx cap add android            # android/ 폴더 생성 (최초 1회)
npx cap sync android           # www/ 최신본 반영
npm run assets:android         # 16W 아이콘·스플래시 생성
npm run aab:debug              # (선택) 디버그 .aab — 구조 확인용
# 서명 설정 후:
npm run aab:release            # → android/app/build/outputs/bundle/release/app-release.aab
```

릴리스 서명은 `android/app/build.gradle`에 `signingConfigs.release`를 추가하거나
Android Studio의 **Build → Generate Signed App Bundle**로 하면 됩니다.
(서명 정보는 `keystore.properties`로 빼고 `.gitignore`에 꼭 추가하세요.)

---

## 빌드가 하는 일 (CI 기준)

1. `npm install` — `@capacitor/core · android · cli · assets` 설치
2. `npx cap add android`(없을 때) + `npx cap sync android` — `www/`를 `android/app/src/main/assets/public/`으로 복사
3. `@capacitor/assets generate --android …` — 런처 아이콘·스플래시를 16W `신의 손` 로고로 생성 (배경 `#0B0B0C`)
4. `.github/scripts/patch_gradle.py version` — `versionCode 1`, `versionName "3.7.1"`
5. `.github/scripts/patch_gradle.py signing` — Secret의 업로드 키로 release 서명
6. `./gradlew bundleRelease` → `legend-baduk-v3.7.1-release.aab`

## 다음 버전(v3.8·KataGo 업그레이드 등) 때

1. 새 `index.html`·에셋을 `www/`에 덮어쓰기 (웹앱 버전 배지도 함께 올리기)
2. `.github/scripts/patch_gradle.py`의 `versionCode 1`·`versionName "3.7.1"`을 올리기
   (Play는 **이미 올린 versionCode보다 1 이상 큰 값**만 받습니다: 2, 3, …)
3. 같은 워크플로 `release` 재실행 → 새 `.aab` 업로드

## 자주 막히는 곳

- **Secret 4종이 없다는 오류** → 2)단계 등록 후 다시 실행
- **`cap add android` 실패** → Node 20 미만이거나 네트워크 문제. CI는 Node 20 고정입니다
- **서명 오류(`storePassword` 등)** → Secret 값에 줄바꿈·공백이 섞이지 않았는지 확인. base64는 **한 줄 전체**
- **업로드 키 분실** → Play Console → 앱 → 테스트 및 출시 → 설정 → 앱 무결성 → **업로드 키 재설정** 요청
  (앱 서명 키 자체는 Google(Play App Signing)이 보관하므로 앱을 다시 배포할 수 있습니다)
- **키 파일 보관** → `upload-keystore.jks`와 비밀번호는 비밀번호 관리자·USB 등에 영구 보관. git에 절대 커밋 금지
