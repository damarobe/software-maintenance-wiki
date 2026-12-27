"""Incremental extraction. Source PDFs are read, never copied to the output."""
import argparse,concurrent.futures,hashlib,json,os,re,shutil,subprocess,tempfile
from pathlib import Path
import fitz
from PIL import Image

def extract(task):
 source,digest,index,out,cache=task;key=f'{digest[:20]}-{index+1:04}';record=cache/(key+'.json');image=out/'images'/(key+'.webp')
 if record.exists() and image.exists():return json.loads(record.read_text())
 with fitz.open(source) as doc:
  page=doc[index];native=page.get_text().strip();pix=page.get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False)
  im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.save(image,quality=83);ocr='';warning=''
  if shutil.which('tesseract'):
   with tempfile.TemporaryDirectory() as tmp:
    png=Path(tmp)/'page.png';im.save(png)
    result=subprocess.run(['tesseract',str(png),'stdout','--psm','3'],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
    if result.returncode==0:ocr=result.stdout.strip()
    else:warning='OCR failed: '+result.stderr[-300:]
  else:warning='Tesseract unavailable; native extraction only.'
 text=ocr if len(ocr)>1.15*len(native) else native
 data={'source':Path(source).name,'sha256':digest,'slide':index+1,'text':text,'image':str(image.relative_to(out)),'method':'ocr' if text==ocr else 'native','review':len(text)<60 or bool(warning),'warning':warning}
 temp=record.with_suffix('.tmp');temp.write_text(json.dumps(data,ensure_ascii=False));temp.replace(record);return data

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--workers',type=int,default=4);a=p.parse_args();out=a.output.resolve();out.mkdir(parents=True,exist_ok=True);(out/'images').mkdir(exist_ok=True);cache=out/'.cache-conversion';cache.mkdir(exist_ok=True)
 files=sorted(a.input.glob('*.pdf')) if a.input.is_dir() else [a.input]
 if not files:raise SystemExit('No PDF input files found.')
 tasks=[];sources=[]
 for f in files:
  digest=hashlib.sha256(f.read_bytes()).hexdigest()
  with fitz.open(f) as d:count=len(d)
  sources.append({'filename':f.name,'sha256':digest,'pages':count});tasks.extend((str(f),digest,i,out,cache) for i in range(count))
 with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,a.workers)) as pool:records=list(pool.map(extract,tasks))
 (out/'slides.json').write_text(json.dumps(records,indent=2,ensure_ascii=False));(out/'sources.json').write_text(json.dumps(sources,indent=2));print(f'Extracted {len(records)} slides. Review {sum(r["review"] for r in records)} flagged pages. No PDFs copied.')
if __name__=='__main__':main()
