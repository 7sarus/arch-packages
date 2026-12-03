#!/usr/bin/env python3
import os, re, subprocess, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

def parse_srcinfo(path):
    text = path.read_text()
    names = re.findall(r'^\s*pkgname = (.+)$', text, re.M)
    ver = ''
    m = re.search(r'^\s*pkgver = (.+)$', text, re.M)
    if m: ver = m.group(1).strip()
    rel = ''
    m = re.search(r'^\s*pkgrel = (.+)$', text, re.M)
    if m: rel = m.group(1).strip()
    url = ''
    m = re.search(r'^\s*url = (.+)$', text, re.M)
    if m: url = m.group(1).strip()
    return names, ver, rel, url

def maintainer_from_pkgbuild(path):
    text = path.read_text()
    m = re.search(r'^#\s*Maintainer:\s*(.+)$', text, re.M)
    if m:
        return re.sub(r'\s*<.*>', '', m.group(1)).strip()
    m = re.search(r'^#\s*Contributor:\s*(.+)$', text, re.M)
    if m:
        return re.sub(r'\s*<.*>', '', m.group(1)).strip()
    return ''

def package_rows():
    rows = {}
    for base in ('aurpkgbuilds', 'localpkgbuilds'):
        basepath = ROOT / base
        if not basepath.is_dir():
            continue
        for d in sorted(basepath.iterdir()):
            si = d / '.SRCINFO'
            pb = d / 'PKGBUILD'
            if not si.is_file():
                continue
            names, ver, rel, url = parse_srcinfo(si)
            maint = maintainer_from_pkgbuild(pb) if pb.is_file() else ''
            version = f"{ver}-{rel}" if ver and rel else (ver or '')
            link = f"[{url}]({url})" if url else ''
            today = datetime.date.today().isoformat()
            for name in names:
                rows[name] = f"| `{name}` | {version} | {link} | {maint or 'TBD'} | {today} |"
    return rows

def update_packages(text):
    start = text.index('## Packages')
    hdr = '| Package | Vendored snapshot |'
    i = text.index(hdr, start)
    j = text.index('\n\n', i)
    table = text[i:j]
    lines = table.splitlines()
    header = lines[0]
    sep = lines[1]
    existing = {}
    for line in lines[2:]:
        if not line.strip():
            continue
        m = re.match(r'\|\s*`([^`]+)`', line)
        if m:
            existing[m.group(1)] = line
    generated = package_rows()
    final_rows = []
    for name in sorted(set(existing) | set(generated)):
        if name in existing and name in generated:
            final_rows.append(existing[name])
        elif name in existing:
            continue
        else:
            final_rows.append(generated[name])
    new_table = header + '\n' + sep + '\n' + '\n'.join(final_rows)
    return text[:i] + new_table + text[j:]

def update_ci(text):
    marker = 'Last 10 workflow runs:'
    if marker not in text:
        return text
    start = text.index(marker)
    hdr = '| Run | Date/time (UTC) |'
    i = text.index(hdr, start)
    j = text.index('\n\n', i)
    table = text[i:j]
    lines = table.splitlines()
    header = lines[0]
    sep = lines[1]
    existing_rows = [l for l in lines[2:] if l.strip()]
    run_id = os.environ.get('RUN_ID', '')
    dup = any(run_id and run_id in r for r in existing_rows)
    if not dup and run_id:
        run_number = os.environ.get('RUN_NUMBER', run_id)
        repo = os.environ.get('REPO', '')
        trigger = os.environ.get('TRIGGER', 'push')
        commit_sha = os.environ.get('COMMIT_SHA', '')[:7]
        commit_msg = os.environ.get('COMMIT_MSG', '').splitlines()[0] if os.environ.get('COMMIT_MSG') else ''
        if not commit_msg:
            try:
                commit_msg = subprocess.check_output(['git','-C',str(ROOT),'log','-1','--format=%s'], text=True).strip()
            except Exception:
                commit_msg = ''
        now = datetime.datetime.now(datetime.timezone.utc)
        utc = now.strftime('%Y-%m-%d %H:%M')
        ist = (now + datetime.timedelta(hours=5, minutes=30)).strftime('%Y-%m-%d %H:%M')
        url = f"https://github.com/{repo}/actions/runs/{run_id}" if repo else ''
        trig = {'push':'push','schedule':'schedule','workflow_dispatch':'workflow_dispatch'}.get(trigger, trigger)
        result = '✅ success'
        row = f"| [#{run_number}]({url}) | {utc} | {ist} | {trig} | {result} | `{commit_sha}` {commit_msg} |"
        existing_rows.insert(0, row)
    existing_rows = existing_rows[:10]
    new_table = header + '\n' + sep + '\n' + '\n'.join(existing_rows)
    return text[:i] + new_table + text[j:]

def main():
    text = README.read_text()
    text = update_packages(text)
    text = update_ci(text)
    README.write_text(text)

if __name__ == '__main__':
    main()
