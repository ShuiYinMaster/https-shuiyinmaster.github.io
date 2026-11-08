"""Sync module READMEs from a local PDPS_TxTools checkout: python scripts/sync-docs.py <checkout>.
Existing legacy URLs are kept. Relative links are resolved to site docs or pinned upstream files.
"""
from pathlib import Path
import sys, json, re, subprocess, posixpath, shutil
from datetime import datetime, timezone, timedelta
sync_date = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
from urllib.parse import quote, unquote
site = Path(__file__).resolve().parents[1]
source = Path(sys.argv[1]).resolve()
modules = json.loads((site/'data/modules.json').read_text(encoding='utf-8'))
revision = subprocess.check_output(['git', '-C', str(source), 'rev-parse', 'HEAD'], text=True).strip()
urls = {m['module']+'/README.md': '/plugins/'+m['slug']+'/' for m in modules}
urls['docs/undo-safety.md'] = '/guides/undo-safety/'
def rewrite(body, folder):
    def resolve(url, image=False):
        if re.match(r'^(?:[a-z]+:|/|#)', url): return url
        path, sep, anchor = url.partition('#')
        target = posixpath.normpath(posixpath.join(folder, unquote(path)))
        if target in urls and not image: return urls[target]+(sep+anchor if sep else '')
        kind = 'raw.githubusercontent.com/ShuiYinMaster/PDPS_TxTools/' if image else 'github.com/ShuiYinMaster/PDPS_TxTools/blob/'
        return 'https://'+kind+revision+'/'+quote(target)+(sep+anchor if sep else '')
    body = re.sub(r'(!?\[[^\]\n]*\]\()([^\s)]+)(\))', lambda m: m[1]+resolve(m[2], m[1].startswith('!'))+m[3], body)
    body = '\n'.join(line.rstrip() for line in body.splitlines()) + '\n'
    return re.sub(r'(src=["\'])([^"\']+)(["\'])', lambda m: m[1]+resolve(m[2], True)+m[3], body)
def write_doc(module):
    if module.get('manual', False):
        output = site/'content/plugins'/(module['slug']+'.md')
        if not output.is_file():
            raise FileNotFoundError(f'Manually maintained guide missing: {output}')
        print('Preserved manually maintained guide:', module['slug'])
        return
    path = source/module['module']/'README.md'
    body = path.read_text(encoding='utf-8-sig')
    body = re.sub(r'^# .+\n', '', body, count=1).lstrip()
    # Old AutoPath README uses unmarked section labels. Make them navigable.
    body = re.sub(r'^(主要特性|快速上手（使用前须知）|公共接口（可在外部调用）|算法概览（重要行为与安全策略）)\s*$', r'## \1', body, flags=re.M)
    meta = {k: module[k] for k in ('title', 'summary', 'category', 'module')}
    meta.update(date=sync_date, sourceRevision=revision, repo='https://github.com/ShuiYinMaster/PDPS_TxTools/blob/'+revision+'/'+module['module']+'/README.md')
    output = site/'content/plugins'/ (module['slug']+'.md')
    output.write_text('---\n'+'\n'.join(k+': '+json.dumps(v, ensure_ascii=False) for k,v in meta.items())+'\n---\n\n'+rewrite(body, module['module']), encoding='utf-8')
for module in modules: write_doc(module)
undo = (source/'docs/undo-safety.md').read_text(encoding='utf-8-sig')
(site/'content/guides').mkdir(exist_ok=True)
(site/'content/guides/undo-safety.md').write_text('---\ntitle: "撤销与恢复"\ndate: '+sync_date+'\n---\n'+rewrite(re.sub(r'^# .+\n', '', undo, count=1), 'docs'), encoding='utf-8')
assets = site/'static/images'
assets.mkdir(parents=True, exist_ok=True)
for name in ('recipe-controls-preview.png', 'feature-map.svg'):
    shutil.copy2(source/'docs/assets'/name, assets/name)
print('Processed', len(modules), 'modules at', revision, '(manual guides preserved)')
