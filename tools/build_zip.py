# Claude 앱 「스킬 업로드」용 zip 을 만든다: dist/web-publish-security-check.zip
# zip 바로 안에 web-publish-security-check/ 폴더가 있고, 그 안에 SKILL.md 와 references/ 가 있다.
# 사용: python tools/build_zip.py   (스킬 문서를 고친 뒤 다시 돌린다)
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "web-publish-security-check"
SRC = os.path.join(ROOT, "skills", NAME)
OUT = os.path.join(ROOT, "dist", NAME + ".zip")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
files = []
for base, dirs, names in os.walk(SRC):
    dirs.sort()
    for n in sorted(names):
        full = os.path.join(base, n)
        files.append((full, os.path.join(NAME, os.path.relpath(full, SRC)).replace(os.sep, "/")))

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for full, arc in files:
        info = zipfile.ZipInfo(arc, date_time=(2026, 12, 14, 0, 0, 0))  # 날짜를 고정해 같은 내용이면 같은 zip
        info.compress_type = zipfile.ZIP_DEFLATED
        with open(full, "rb") as f:
            z.writestr(info, f.read())

print(OUT, len(files), "개 파일", os.path.getsize(OUT), "바이트")
for _, arc in files:
    print(" ", arc)
