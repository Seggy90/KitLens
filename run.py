"""KitLens: local inference and repeatable evidence for Everyday Apps."""
import os, time, json, hashlib, platform, io, re, sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from importlib.metadata import version
from functools import lru_cache

ROOT = Path(__file__).resolve().parent
MODEL = 'qvac/VisionPsy2-850M'
REV = 'f394118eec4441c9a3f3e282402778f550ca8241'
PROMPT = ('Read the printed PART ID and QTY on this parcel. Ignore the lot and bin. '
          'If any character in a field is covered or unclear, use ? for that entire field. '
          'Do not guess. Output only PART ID and quantity separated by |, for example XY-345|7 or ?|7.')
EXPECTED = ['BK-218|12','BK-281|12','?|12']

def normalize(raw):
    match=re.fullmatch(r'(?:PART ID:\s*)?([A-Z]{2}-[0-9]{3}|[?])\s*\|\s*(?:QTY:\s*)?([1-9][0-9]{0,4}|[?])',raw.strip())
    return '|'.join(match.groups()) if match else raw.strip()

def verdict(raw):
    match = re.fullmatch(r'([A-Z]{2}-[0-9]{3})\s*\|\s*([1-9][0-9]{0,4})',normalize(raw))
    if not match:
        return 'RETAKE'
    return 'MATCH' if match.groups()==('BK-218','12') else 'HOLD'

@lru_cache(maxsize=1)
def load():
    import torch
    from transformers import AutoProcessor, AutoModelForImageTextToText
    torch.set_num_threads(min(4,os.cpu_count() or 1))
    device='cuda' if torch.cuda.is_available() else 'cpu'
    source=os.environ.get('KIT_MODEL',MODEL)
    opts={'revision':REV} if source==MODEL else {}
    processor=AutoProcessor.from_pretrained(source, **opts)
    dtype=torch.bfloat16 if device=='cuda' and torch.cuda.is_bf16_supported() else torch.float32
    model=AutoModelForImageTextToText.from_pretrained(source,dtype=dtype,**opts).to(device).eval()
    return processor, model

def scan(data):
    from PIL import Image, ImageOps
    import torch
    pic=Image.open(io.BytesIO(data),formats=['PNG','JPEG','WEBP'])
    if pic.width*pic.height>18000000:
        raise ValueError('Image too large')
    pic=ImageOps.exif_transpose(pic).convert('RGB')
    pic.thumbnail((576,576))
    proc,model=load()
    start=time.perf_counter()
    chat=[{'role':'user','content':[{'type':'image','image':pic},{'type':'text','text':PROMPT}]}]
    inputs=proc.apply_chat_template(chat,tokenize=True,add_generation_prompt=True,
             enable_thinking=False,return_dict=True,return_tensors='pt').to(model.device)
    with torch.inference_mode():
        output=model.generate(**inputs,max_new_tokens=40,do_sample=False)
    raw=proc.batch_decode(output[:,inputs['input_ids'].shape[1]:],skip_special_tokens=True)[0]
    return dict(input_size=pic.size,raw=raw,seconds=round(time.perf_counter()-start,3),sha256=hashlib.sha256(data).hexdigest(),
                model=MODEL,revision=REV if 'KIT_MODEL' not in os.environ else 'local checkpoint',
                prompt=PROMPT,device=str(model.device),dtype=str(model.dtype),system=platform.platform(),
                packages={p:version(p) for p in ['transformers','torch','torchvision','pillow']})

def batch():
    records=[]
    for i,expected in enumerate(EXPECTED):
        name=f'cases/{i}.png'
        result=scan((ROOT/name).read_bytes())
        result.update(normalized=normalize(result['raw']),image=name,expected=expected,decision=verdict(result['raw']),
                      target=verdict(expected),corrections=[])
        records.append(result)
        print(name,result['raw'],result['decision'],flush=True)
    (ROOT/'runs.json').write_text(json.dumps(records,indent=2))
    second=scan((ROOT/'cases/second.png').read_bytes())
    second.update(image='cases/second.png', expected='BK-218|12')
    (ROOT/'second.json').write_text(json.dumps(second,indent=2))
    report_for(records)

def report_for(records):
    report=['# Everyday Apps | KitLens','Order BK-218 × 12. Synthetic labels. No edits to model output.',
            'Reads after format normalization: %d/3. Correct routing: %d/3.'%(sum(normalize(r['raw'])==r['expected'] for r in records),sum(r['decision']==r['target'] for r in records))]
    for r in records:
        report.extend(['![Test label]('+r['image']+')','    '+json.dumps(r,ensure_ascii=False)])
    report.append('A fully formed but hallucinated ID may pass. Verify visually, especially where tape obscures print. A match refers only to the label, never to the contents.')
    (ROOT/'RESULTS.md').write_text('\n\n'.join(report)+'\n')

class Handler(BaseHTTPRequestHandler):
    def send(self,status,mime,body):
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        name=self.path[1:] or 'index.html'
        if name not in ['index.html','second.json','cases/second.png','runs.json','cases/0.png','cases/1.png','cases/2.png'] or not (ROOT/name).is_file():
            return self.send_error(404)
        self.send(200,{'html':'text/html; charset=utf-8','json':'application/json','png':'image/png'}[name.split('.')[-1]],(ROOT/name).read_bytes())
    def do_POST(self):
        if self.path!='/scan' or self.headers.get('Origin')!='http://127.0.0.1:8765' or self.headers.get('X-KitLens')!='1':
            return self.send_error(403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=8000000:
                return self.send_error(413)
            result=scan(self.rfile.read(size))
        except Exception as exc:
            print(exc,flush=True)
            return self.send_error(422)
        self.send(200,'application/json',json.dumps(result).encode())

if __name__=='__main__':
    if '--batch' in sys.argv:
        batch()
    else:
        print('Open http://127.0.0.1:8765',flush=True)
        HTTPServer(('127.0.0.1',8765),Handler).serve_forever()
