"""Validate candidate metadata/catalogs, original ZIP hashes and clean packages."""
import gettext
import hashlib
import importlib.util
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PORTFOLIO = ROOT/'portfolio'
spec = importlib.util.spec_from_file_location('original_audit', PORTFOLIO/'scripts/audit_inventory.py')
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
candidates = json.loads((PORTFOLIO/'maintenance/candidates.json').read_text(encoding='utf-8'))
originals = json.loads((PORTFOLIO/'SOURCE_VERIFICATION.json').read_text(encoding='utf-8-sig'))
for original in originals:
    actual = hashlib.sha256((ROOT/'originals'/original['file']).read_bytes()).hexdigest()
    assert actual == original['sha256'], 'Original ZIP altered: '+original['file']
output = PORTFOLIO/'maintenance/packages'
output.mkdir(exist_ok=True)
results = []
owners = {}
for candidate in candidates:
    repo = ROOT/'repos'/candidate['slug']
    code = (repo/candidate['file']).read_text(encoding='utf-8')
    readme = (repo/'readme.txt').read_text(encoding='utf-8')
    assert audit.header(code,'Version') == audit.header(readme,'Stable tag') == candidate['version']
    assert audit.header(code,'Text Domain') == candidate['slug']
    assert len(audit.header(readme,'Tags').split(',')) <= 5
    assert not re.search(r'@[A-Z]+@', code), 'Unexpanded template marker'
    strings = set(re.findall(r"\b(?:esc_html__|esc_attr__|__)\(\s*'([^']*)'", code))
    catalogs = []
    for locale in ('en_US','es_ES'):
        path = repo/'languages'/(candidate['slug']+'-'+locale+'.mo')
        with path.open('rb') as stream:
            translations = gettext.GNUTranslations(stream)
        catalog = {k:v for k,v in translations._catalog.items() if k}
        assert catalog == audit.po_catalog(path.with_suffix('.po'))
        assert strings <= catalog.keys()
        assert all(catalog[s] for s in strings)
        catalogs.append({'locale':locale,'entries':len(catalog)})
    files = sorted([*repo.glob('*.php'), repo/'readme.txt', *repo.glob('languages/*')])
    package = output/(candidate['slug']+'-'+candidate['version']+'-candidate.zip')
    with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED) as archive:
        for file in files:
            assert file.is_file()
            archive.write(file,candidate['slug']+'/'+file.relative_to(repo).as_posix())
    for file in repo.glob('*.php'):
        for function in re.findall(r'\bfunction\s+(\w+)\s*\(',file.read_text(encoding='utf-8')):
            assert function not in owners, 'Duplicate global function '+function
            owners[function] = candidate['slug']
    results.append({'slug':candidate['slug'],'version':candidate['version'],'catalogs':catalogs,'package':package.name,'package_sha256':hashlib.sha256(package.read_bytes()).hexdigest(),'files':{file.relative_to(repo).as_posix():hashlib.sha256(file.read_bytes()).hexdigest() for file in files}})
(PORTFOLIO/'maintenance/candidate-validation.json').write_text(json.dumps({'original_zip_hashes_verified':len(originals),'candidates':results},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS: '+str(len(results))+' packages; '+str(len(results)*2)+' catalogs; original ZIP hashes unchanged; no duplicate functions.')
