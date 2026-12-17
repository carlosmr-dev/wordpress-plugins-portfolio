"""Package the local candidate bytes into an official Playground blueprint."""
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
folder = ROOT/'portfolio/maintenance'
candidates = json.loads((folder/'candidates.json').read_text(encoding='utf-8'))
files = {}
for candidate in candidates:
    repo = ROOT/'repos'/candidate['slug']
    for file in repo.rglob('*'):
        if '.git' in file.parts or not file.is_file():
            continue
        if file.suffix in ('.php', '.mo'):
            files['/wordpress/wp-content/plugins/'+candidate['slug']+'/'+file.relative_to(repo).as_posix()] = base64.b64encode(file.read_bytes()).decode()
files['/wordpress/wp-content/mu-plugins/cmr-fixture.php'] = base64.b64encode((folder/'fixture.php').read_bytes()).decode()
files['/wordpress/cmr-test.php'] = base64.b64encode((folder/'runtime-tests.php').read_bytes()).decode()
encoded = base64.b64encode(json.dumps(files).encode()).decode()
code = "<?php $files=json_decode(base64_decode('"+encoded+"'),true); foreach($files as $path=>$data){if(!is_dir(dirname($path))){mkdir(dirname($path),0777,true);}file_put_contents($path,base64_decode($data));}"
blueprint = {'$schema':'https://playground.wordpress.net/blueprint-schema.json','meta':{'title':'CMR plugin maintenance validation','author':'carlosmr96'},'preferredVersions':{'php':'8.4','wp':'latest'},'login':True,'landingPage':'/cmr-test.php?cmr_case=default','steps':[{'step':'runPHP','code':code}]}
(folder/'blueprint.json').write_text(json.dumps(blueprint,ensure_ascii=False),encoding='utf-8')
print('Blueprint prepared: '+str(len(files))+' files; '+str((folder/'blueprint.json').stat().st_size)+' bytes.')
