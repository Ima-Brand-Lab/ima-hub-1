import math
from PIL import Image, ImageDraw, ImageFont
F=r"C:/Users/USUARIO/.claude/skills/canvas-design/canvas-fonts/"
S=2; W,H=1600,2240; M=130
paper=(201,214,218); ink=(23,53,48); red=(158,27,50)
im=Image.new("RGB",(W*S,H*S),paper); d=ImageDraw.Draw(im)
def mix(a,b,t): return tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))
def ridge(x,k):
    t=(x-M)/(W-2*M)
    g=lambda c,w: math.exp(-((t-c)/w)**2)
    return -(190*g(.30+.0022*k,.16)+270*g(.74-.0016*k,.19))*(1-k/95)-14*math.sin(t*11+k*.11)
N=72
# sun: single red disc, split by one slow curve (coffee bean seam)
cx,cy,r=int(W*.69),700,118
d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=red)
# second pass: seam stamped as overlapping discs (no jagged joints), tapered at both ends
for u in range(1201):
    q=u/1200; x=(cx+24*math.sin(q*math.pi*2))*S; y=(cy-r-2+(2*r+4)*q)*S
    w=(2.6+2.4*math.sin(q*math.pi))*S
    d.ellipse([x-w,y-w,x+w,y+w],fill=paper)
for k in range(N):
    base=1200+k*10.4
    pts=[(x*S,(base+ridge(x,k))*S) for x in range(M,W-M+1,4)]
    # opaque body hides lines behind
    d.polygon(pts+[((W-M)*S,1990*S),(M*S,1990*S)],fill=paper)
    d.line(pts,fill=mix((101,133,132),ink,(k/(N-1))**.8),width=int((1.4+2.4*k/N)*S),joint="curve")
d.rectangle([0,1956*S,W*S,H*S],fill=paper)
def font(n,s): return ImageFont.truetype(F+n,s*S)
def text(x,y,s,f,fill=ink,track=0,right=False):
    w=sum(d.textlength(c,font=f) for c in s)+track*S*(len(s)-1)
    cur=x*S-(w if right else 0)
    for c in s:
        d.text((cur,y*S),c,font=f,fill=fill); cur+=d.textlength(c,font=f)+track*S
text(M,140,"Café",font("Italiana-Regular.ttf",120))
text(M,272,"Serra Quieta",font("Italiana-Regular.ttf",150))
d.line([(M*S,510*S),((W-M)*S,510*S)],fill=ink,width=S)
mono=font("DMMono-Regular.ttf",24)
text(M,530,"estratos 01–72",mono)
d.line([(M*S,2010*S),((W-M)*S,2010*S)],fill=ink,width=S)
for k in range(0,N,1):
    x=M+k*(W-2*M)/(N-1); h=22 if k%12==0 else 10
    d.line([(x*S,2010*S),(x*S,(2010+h)*S)],fill=ink,width=S)
text(M,2062,"sem pressa",font("InstrumentSerif-Italic.ttf",46))
text(W-M,2078,"marca fictícia",mono,right=True)
im.resize((W,H),Image.LANCZOS).save("canvas-design.png")
print("ok")
