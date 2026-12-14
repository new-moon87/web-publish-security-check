# 배포 전 보안·개인정보 점검 스킬

바이브 코딩으로 만든 웹 앱을 공개하기 전에 **기술 보안 · 운영 안정성 · 한국 법규** 세 축으로 점검해 주는 Claude 스킬입니다. 「배포 전 점검해 줘」라고 말하면 켜지고, 위험한 곳을 치명·높음·중간·권장으로 나눠 고치는 방법과 함께 알려 줍니다.

- 스킬 이름: `web-publish-security-check` · 버전 1.1.0 · 법령 기준일 2026-12-14
- 대상: Claude 앱(웹·데스크톱·모바일), Claude Code, 그 밖의 스킬을 읽는 AI 코딩 도구

## 설치: 주소 한 줄

```
new-moon87/web-publish-security-check
```

### Claude 앱에서 (가장 쉬움)

1. [claude.ai/customize/plugins](https://claude.ai/customize/plugins) 를 엽니다.
2. **Add → Add marketplace** 를 누르고 위 주소 한 줄을 붙여 넣습니다.
3. 목록에 나온 `web-publish-security-check` 를 골라 **Add** 를 누릅니다.

같은 계정으로 쓰는 채팅, Cowork, Claude Code 에 함께 들어갑니다. 버튼 이름은 화면 언어에 따라 조금 다를 수 있습니다. 학교·기관 조직 계정이면 관리자가 이 기능을 막아 두었을 수 있습니다.

채팅에서 스킬을 쓰려면 코드 실행이 켜져 있어야 합니다. 개인 계정은 **설정 → Capabilities** 의 **Code execution and file creation**(Create and edit files 로 보일 수도 있음)을 켭니다.

### Claude Code 에서

Claude Code 를 열고 아래 한 줄을 입력합니다(Claude Code v2.1.337 이상).

```
/plugin install new-moon87/web-publish-security-check
```

버전이 낮거나 터미널에서 바로 깔려면(v2.1.292 이상):

```
claude plugin install web-publish-security-check --marketplace new-moon87/web-publish-security-check
```

Claude 앱에서 이미 추가했다면 Claude Code 에 따라 들어오므로 다시 깔지 않아도 됩니다.

### 다른 AI 코딩 도구에서 (Codex 등)

```
npx skills add new-moon87/web-publish-security-check
```

Node.js 가 필요합니다. `skills` 는 Anthropic 공식 도구가 아닌 공개 도구입니다.

### 파일로 직접 올리기

[web-publish-security-check.zip](https://github.com/new-moon87/web-publish-security-check/raw/main/dist/web-publish-security-check.zip) 을 받아, Claude 앱 **사용자 지정(Customize) → 스킬(Skills) → Add → Upload skill** 로 올립니다(메뉴에 Upload skill 이 없으면 **Upload plugin**). 이 방법은 새 버전이 나와도 자동으로 바뀌지 않으니, 위의 주소 한 줄 방법을 먼저 권합니다.

## 쓰는 법

| 이렇게 말하면 | 하는 일 |
|---|---|
| 「배포 전 점검해 줘」 + 코드 폴더나 저장소 | 세 축 전체 점검, 심각도별 보고서와 배포 판정(배포 금지 / 수정 후 배포 / 배포 가능) |
| 「간단히 봐 줘」 | 10대 치명 항목만 빠르게 진단 |
| 「개인정보 문제 없어?」 | 앱 성격(회원가입·14세 미만·유료·AI·위치 등)에 맞는 법규 항목만 골라 점검 |

점검은 방어 목적입니다. 확인은 본인 서비스에서 본인 계정으로만 합니다.

## 법령 기준일과 주의

- 법규 조문과 금액은 **2026-12-14** 국가법령정보센터(law.go.kr) 현행 조문으로 맞췄습니다. 그 뒤 개정이 있을 수 있으니 최종 판단 전에 다시 확인해 주세요.
- 형량·과태료·과징금은 법정 상한이며, 이 스킬은 법률 자문이 아닙니다.
- 학교 수업·업무로 학생 정보를 다루는 앱은 학교 개인정보 담당자와 먼저 상의해 주세요.

## 업데이트

새 버전을 낼 때 `.claude-plugin/plugin.json` 의 `version` 을 올립니다. Claude 앱에서 추가한 플러그인은 새 버전이 저절로 들어오고, 바로 받으려면 플러그인 화면의 **Check for updates** 를 누릅니다. Claude 앱에서 추가한 마켓플레이스는 Claude Code 에서도 자동 업데이트가 기본으로 켜져 있습니다. 터미널로 추가했다면 자동 업데이트가 꺼져 있으니 이렇게 받습니다:

```
claude plugin marketplace update web-publish-security-check
```

## 바뀐 내용

- **1.1.0 (2026-12-14)**: 2026년 개정 법령으로 금액과 조문을 고침(보호책임자 미지정 3천만원, 전자상거래 표시·기록 1천만원, 저작권 징역 7년·벌금 1억원, 개인정보 과징금 10% 단계 등), 시행령·고시 근거 추가, 심각도 표의 IDOR·/admin 등급을 점검표와 맞춤, 학교에서 쓰는 앱 참고 추가. 자세한 목록은 `skills/web-publish-security-check/references/korea-legal-compliance.md` 맨 아래.
- **1.0.0 (2026-07)**: 처음 만든 판.

## 파일

```
.claude-plugin/plugin.json        플러그인 정보(이름·버전)
.claude-plugin/marketplace.json   이 저장소를 「마켓플레이스」로 쓰게 하는 목록
skills/web-publish-security-check/
  SKILL.md                        점검 순서·심각도·보고서 형식
  references/                     기술 보안·운영 안정성·한국 법규 점검표
dist/web-publish-security-check.zip   파일로 직접 올릴 때 쓰는 zip (tools/build_zip.py 로 만듦)
```

---

© 2026 Lee-wonrae. All rights reserved.  ⓔ new_moon@kakao.com
