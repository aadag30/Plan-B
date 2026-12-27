# Reads the text back out of the newest screenshot(s) of clip.html. usage: unclip.py out.txt [n newest pictures]
import sys,glob,os,struct,zlib,binascii
from PIL import Image
n=int(sys.argv[2]) if len(sys.argv)>2 else 1
fs=sorted(glob.glob('/tmp/claude-tool-results/*/*.png'),key=os.path.getmtime)[-n:]
parts={}
for f in fs:
    b=Image.open(f).convert('RGB').tobytes();im=Image.open(f);W,H=im.size
    raw=b''.join(b[y*W*3:y*W*3+1500] for y in range(540))
    m,l,p,t,c=struct.unpack('>IIHHI',raw[:16]);d=raw[16:16+l]
    print(os.path.basename(f),hex(m),'bytes',l,'page',p+1,'of',t,'crc ok' if binascii.crc32(d)==c else 'CRC WRONG')
    parts[p]=d
s=zlib.decompress(b''.join(parts[k] for k in sorted(parts)),-15)
open(sys.argv[1],'wb').write(s);print('wrote',sys.argv[1],len(s),'bytes')
