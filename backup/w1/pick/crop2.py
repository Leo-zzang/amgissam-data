from PIL import Image
import numpy as np, os, shutil
D='/tmp/claude-tool-results/1e36225f-a932-584b-906d-728ffbf850b9/mcp-claude-in-chrome-blob-'
S={'09':{0:'1796099402197-w7x2sv-7fa8ddc6',3:'1796099402198-rnxtyl-7c99a937',6:'1796099402198-bnwq7c-b7cea21c',9:'1796099402198-7iydw5-ad272014',12:'1796099402199-ycmgxi-5cd6eb11',15:'1796099402199-e2fiey-b1b44456',18:'1796099402199-jioeqm-e794c334'},
'10':{0:'1796099466314-thtef7-4a1b0247',3:'1796099466315-zdrcdc-60b4c89f',6:'1796099503388-tjuigh-624523e7',9:'1796099503389-q9kw15-092d5f32',12:'1796099466316-4ayllh-0e613b51',15:'1796099466316-l2yhfg-aa50ba8c',18:'1796099503389-wrrqqf-f480b3a4'},
'11':{0:'1796099466316-vcttd3-c56cdd9d',3:'1796099466317-y9v2kg-713c8b66',6:'1796099466317-7oxvl8-d9978d4f',9:'1796099466317-8ddi60-653b6547',12:'1796099466317-3q865p-af88206f',15:'1796099466317-onw2ju-bf0b58e6',18:'1796099466318-t8vs07-0c553123'}}
X=[(7,389),(394,776),(781,1163),(1167,1549)]
shutil.rmtree('img',ignore_errors=True);os.makedirs('img')
for song,m in S.items():
  for s,f in m.items():
    im=Image.open(D+f+'.jpg').convert('RGB');a=np.asarray(im).astype(int)
    on=a[:,100:300].mean(axis=(1,2))>30
    bands=[];y=0;H=len(on)
    while y<H:
      if on[y]:
        y0=y
        while y<H and on[y]: y+=1
        if y-y0>=180 and y0>0 and y<H: bands.append((y0,y))
      else: y+=1
    n=min(3,20-s); sel=bands[:n] if s<18 else bands[-n:]
    if len(sel)!=n: print('WARN',song,s,bands)
    for k,(y0,y1) in enumerate(sel):
      for j,(x0,x1) in enumerate(X):
        im.crop((x0,y0,x1,y1)).save(f'img/{song}_{s+k:02d}_{j}.jpg',quality=82)
print(len(os.listdir('img')))
ks=['09_05','09_19','10_06','10_08','10_11','10_18','11_19']
W=Image.new('RGB',(4*190,107*len(ks)))
for r,k in enumerate(ks):
  for j in range(4): W.paste(Image.open(f'img/{k}_{j}.jpg').resize((190,107)),(j*190,r*107))
W.save('/tmp/chk2.jpg')
