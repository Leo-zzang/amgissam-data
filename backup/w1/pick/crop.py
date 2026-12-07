from PIL import Image
import numpy as np, json, os
D='/tmp/claude-tool-results/1e36225f-a932-584b-906d-728ffbf850b9/'
S={'09':['mcp-claude-in-chrome-blob-1796098595313-rfx4v9-6153271c.jpg','mcp-claude-in-chrome-blob-1796098631908-9yncmg-4d8e9027.jpg','mcp-claude-in-chrome-blob-1796098641152-snbadd-02950f0b.jpg','mcp-claude-in-chrome-blob-1796098726427-4yr6kr-e1c14db5.jpg','mcp-claude-in-chrome-blob-1796098726428-6dmyxh-71e695e0.jpg'],
'10':['mcp-claude-in-chrome-blob-1796098774650-0l7bik-a4e313da.jpg','mcp-claude-in-chrome-blob-1796098774651-n45ceu-be095db3.jpg','mcp-claude-in-chrome-blob-1796098774651-8blvbn-ce7cd161.jpg','mcp-claude-in-chrome-blob-1796098774652-wl18hn-ef4e7200.jpg','mcp-claude-in-chrome-blob-1796098774652-jifdzx-2e0d0405.jpg'],
'11':['mcp-claude-in-chrome-blob-1796098823112-fp62f4-b03accd1.jpg','mcp-claude-in-chrome-blob-1796098823112-7g3v36-beba0117.jpg','mcp-claude-in-chrome-blob-1796098823113-aap1na-20ec6f7b.jpg','mcp-claude-in-chrome-blob-1796098823113-ibz1ik-d0eb8a60.jpg','mcp-claude-in-chrome-blob-1796098823113-aww3hr-5e5f9433.jpg']}
X=[(13,253),(260,500),(506,746),(753,993)]
os.makedirs('img',exist_ok=True)
for song,fs in S.items():
  for si,f in enumerate(fs):
    im=Image.open(D+f).convert('RGB');a=np.asarray(im).astype(int)
    col=a[:,120:240].mean(axis=(1,2))  # tile column brightness
    on=col>30
    bands=[];y=0;H=len(on)
    while y<H:
      if on[y]:
        y0=y
        while y<H and on[y]: y+=1
        bands.append((y0,y))
      else: y+=1
    full=[b for b in bands if b[1]-b[0]>=125 and b[0]>0 and b[1]<H]
    full=[b for b in full if b[1]-b[0]<=140]
    s=si*4
    sel=full[:4] if si<4 else full[-4:]
    if len(sel)!=4: print('WARN',song,si,[(b[0],b[1]) for b in bands])
    for k,(y0,y1) in enumerate(sel):
      for m,(x0,x1) in enumerate(X):
        im.crop((x0,y0,x1,y1)).save(f'img/{song}_{s+k:02d}_{m}.jpg',quality=78)
print(len(os.listdir('img')))
