from pathlib import Path
import json,base64
root=Path(__file__).resolve().parent
runs=json.loads((root/'runs.json').read_text())
photos=['data:image/png;base64,'+base64.b64encode((root/f'cases/{i}.png').read_bytes()).decode() for i in range(3)]
html=(root/'index.html').read_text().replace("'cases/'+i+'.png'",'window.KIT_IMAGES[i]')
second=json.loads((root/'second.json').read_text())
image='data:image/png;base64,'+base64.b64encode((root/'cases/second.png').read_bytes()).decode()
prefix='<script>window.KIT_SECOND='+json.dumps(second).replace('<',r'\u003c')+';window.KIT_SECOND_IMG='+json.dumps(image)+';window.KIT_RUNS='+json.dumps(runs).replace('<',r'\u003c')+';window.KIT_IMAGES='+json.dumps(photos)+'</script>'
(root/'KitLens.html').write_text(html.replace('<script>',prefix+'<script>',1))
