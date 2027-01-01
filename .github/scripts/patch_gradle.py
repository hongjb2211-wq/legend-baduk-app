#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Capacitor가 생성한 android/app/build.gradle을 CI에서 패치한다.

사용:
  python3 patch_gradle.py android/app/build.gradle version
  python3 patch_gradle.py android/app/build.gradle signing
"""
import re, sys

SIGNING_BLOCK = '''
// ---- Play 업로드 서명 (GitHub Actions) ----
android {
    signingConfigs {
        release {
            storeFile file("upload-keystore.jks")
            storePassword System.getenv("KEYSTORE_PASSWORD")
            keyAlias System.getenv("KEY_ALIAS")
            keyPassword System.getenv("KEY_PASSWORD")
        }
    }
    buildTypes {
        release {
            signingConfig signingConfigs.release
        }
    }
}
'''


def main():
    path, mode = sys.argv[1], sys.argv[2]
    s = open(path, encoding='utf-8').read()
    if mode == 'version':
        s2 = re.sub(r'versionCode\s+\d+', 'versionCode 1', s, count=1)
        s2 = re.sub(r'versionName\s+"[^"]*"', 'versionName "3.7.1"', s2, count=1)
        print('version ->', [l.strip() for l in s2.splitlines() if 'versionCode' in l or 'versionName' in l][:2])
        s = s2
    elif mode == 'signing':
        if 'upload-keystore.jks' not in s:
            s += SIGNING_BLOCK
            print('signing config appended')
        else:
            print('signing config already present')
    else:
        raise SystemExit('unknown mode: ' + mode)
    open(path, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    main()
