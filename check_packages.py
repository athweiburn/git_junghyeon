import re

# requirements.txt 읽기
with open('e:/git_junghyeon/requirements.txt', 'r', encoding='utf-8') as f:
    req = {}
    for line in f:
        line = line.strip()
        if '==' in line:
            name, ver = line.split('==')
            req[name.lower()] = ver

# 설치된 패키지 읽기
with open('e:/git_junghyeon/installed_packages.txt', 'r', encoding='utf-8') as f:
    installed = {}
    for line in f:
        line = line.strip()
        if '==' in line:
            name, ver = line.split('==')
            installed[name.lower()] = ver

# 회사 내부 패키지 제외
internal = ['dms-analysis', 'dms-api', 'dms-core', 'rardfilter', 'openpy']

print('='*60)
print('패키지 버전 비교 (requirements vs 설치됨)')
print('='*60)

mismatch = []
missing = []
matched = []

for name, req_ver in req.items():
    if name in internal:
        continue
    if name in installed:
        inst_ver = installed[name]
        if inst_ver == req_ver:
            matched.append(name)
        else:
            mismatch.append((name, req_ver, inst_ver))
    else:
        missing.append((name, req_ver))

print(f'\n✅ 버전 일치: {len(matched)}개')
print(f'⚠️ 버전 불일치: {len(mismatch)}개')
print(f'❌ 미설치: {len(missing)}개')

if mismatch:
    print('\n--- 버전 불일치 목록 ---')
    for name, req_v, inst_v in sorted(mismatch):
        print(f'  {name}: 요청={req_v} -> 설치={inst_v}')

if missing:
    print('\n--- 미설치 목록 ---')
    for name, req_v in sorted(missing):
        print(f'  {name}=={req_v}')

print('\n' + '='*60)
