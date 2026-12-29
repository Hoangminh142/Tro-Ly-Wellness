import skia, math, os, sys, subprocess
W,H,FPS,DUR=1080,1920,30,36.4
HM=os.path.expanduser('~/w/')
_tf=skia.Typeface.MakeFromFile(HM+'dl/font/Baloo2.ttf')
def _bold(tf):
    try:
        a=skia.FontArguments(); c=skia.FontArguments.VariationPosition.Coordinates([skia.FontArguments.VariationPosition.Coordinate(0x77676874,800.0)])
        p=skia.FontArguments.VariationPosition(c); a.setVariationDesignPosition(p); return tf.makeClone(a) or tf
    except Exception as e: return tf
TF=_bold(_tf)
INK=0xFF22242B; NAVY=0xFF1D3A6B; RED=0xFFE5383B
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ss(x): x=cl(x); return x*x*(3-2*x)
def lerp(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b)) if isinstance(a,(tuple,list)) else a+(b-a)*u
def kf(t,ks,e=ss):
    if t<=ks[0][0]: return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b: return lerp(x,y,e((t-a)/(b-a)))
    return ks[-1][1]
def rgb(h,a=255): return skia.Color((h>>16)&255,(h>>8)&255,h&255,a)
def mix(a,b,u): return sum(int(((a>>s)&255)+(((b>>s)&255)-((a>>s)&255))*u)<<s for s in (16,8,0))
SEED=[0]
def stroke(col,w,wob=1.3):
    p=skia.Paint(AntiAlias=True,Color=col,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
    if wob: p.setPathEffect(skia.DiscretePathEffect.Make(26,wob,SEED[0]))
    return p
def fill(col): return skia.Paint(AntiAlias=True,Color=col)
def path(pts,close=False):
    p=skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        (p.quadTo if len(q)==4 else p.lineTo)(*q)
    if close: p.close()
    return p
def shape(c,pts,f,s=INK,w=9):
    p=path(pts,True); c.drawPath(p,fill(f)); 
    if w: c.drawPath(p,stroke(s,w))
def line(c,pts,col=INK,w=15): c.drawPath(path(pts),stroke(col,w))
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1e-3
    if d>=l1+l2: return (a[0]+dx*l1/(l1+l2),a[1]+dy*l1/(l1+l2)),b
    d=max(d,abs(l1-l2)+1); k=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-k*k))
    ux,uy=dx/d,dy/d; return (a[0]+ux*k-uy*h*bend,a[1]+uy*k+ux*h*bend),b
def limb(c,a,b,l,bend,col,w):
    k,e=ik(a,b,l,l,bend); line(c,[a,k,e],col,w)
def text(c,s,x,y,size,col=0xFFFFFFFF,out=INK,ow=0,al=.5):
    f=skia.Font(TF,size); f.setEdging(skia.Font.Edging.kAntiAlias); w=f.measureText(s); x-=w*al; b=skia.TextBlob.MakeFromString(s,f)
    if ow: c.drawTextBlob(b,x,y,skia.Paint(AntiAlias=True,Color=out,Style=skia.Paint.kStroke_Style,StrokeWidth=ow,StrokeJoin=skia.Paint.kRound_Join))
    c.drawTextBlob(b,x,y,fill(col)); return w
# ---------- timeline
FX=[(0,40),(.55,60),(2.2,335),(6.5,348),(8.95,352),(9.25,392),(11.55,396),(11.85,436),(14.8,440),(18.2,450),(21.7,466),(21.95,385),(22.7,385),(25.5,470),(28,508),(29.5,516),(29.72,800),(30.9,1078)]
CLOCK=[(5.2,7*60+15),(6.6,8*60),(9.0,8*60),(9.4,630),(11.6,630),(12.0,720),(14.6,720),(18.2,15*60),(25.5,17*60+20),(28,17*60+59),(30.7,17*60+59),(30.9,18*60)]
def mins(t): return kf(t,CLOCK)
def sky(m):
    K=[(420,(0xBFE3F5,0xFFF1D6)),(720,(0x8FD3F4,0xEAF8FF)),(930,(0x9AD0EE,0xFFF0CF)),(1040,(0xFFB56B,0xFFE3A8)),(1080,(0x7A5BA6,0xFF9A6B))]
    if m<=420: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if m<b: u=(m-a)/(b-a); return mix(x[0],y[0],u),mix(x[1],y[1],u)
    return K[-1][1]
def cam(t):
    wide=(560,-430,.78)
    return kf(t,[(0,(360,-430,1.08)),(2.2,(420,-430,1.22)),(3.3,(515,-430,1.5)),(5.2,(515,-430,1.5)),(6.5,wide),(14.8,wide),(15.9,(560,-390,1.0)),(18.2,(560,-390,1.0)),(19.0,(600,-360,1.22)),(20.7,(600,-360,1.22)),(21.4,(490,-385,.98)),(23.4,(490,-385,.98)),(24.2,(620,-360,1.2)),(25.4,(620,-360,1.2)),(26.6,(520,-410,1.05)),(29.45,(560,-430,1.25)),(30.3,(720,-520,.79)),(32.6,(720,-520,.79)),(36.4,(790,-490,.9))])
def shake(t):
    s=0
    for a,k,d in [(0.9,6,1.3),(21.75,9,.5),(29.55,16,.5),(30.9,26,.6),(32.1,20,.45)]:
        if a<=t<a+d: s+=k*(1-(t-a)/d)
    return s*math.sin(t*95),s*math.cos(t*83)
# ---------- props
def cloud(c,x,y,s,a=210):
    p=fill(skia.Color(255,255,255,a))
    for dx,dy,r in [(-60,8,38),(-15,-12,52),(42,4,42),(0,20,40)]: c.drawCircle(x+dx*s,y+dy*s,r*s,p)
def tree(c,x,g,sh=0,nuts=3):
    if g<=0: return
    h=840*g; tw=lerp(8,34,g); tx=x-30*g+sh
    c.save()
    shape(c,[(x-tw,0),(x-tw*.9-14*g,-h*.5,tx-tw*.45,-h),(tx+tw*.45,-h),(x+tw*.7-14*g,-h*.5,x+tw,0)],0xFFC08A52,INK,9)
    n=int(9*g)
    for i in range(1,n): 
        u=i/n; xx=x+(tx-x)*u*u-7*g; w=tw*(1-.5*u)*.7; line(c,[(xx-w,-h*u),(xx+w,-h*u-6)],0xFF8A5A30,5)
    L=250*g+20
    for i,a in enumerate([-172,-150,-118,-62,-30,-8,12,192]):
        r=math.radians(a+sh*.25*math.sin(i)); ex,ey=tx+L*math.cos(r),-h+L*.62*math.sin(r)+L*.32
        mx,my=tx+L*.55*math.cos(r),-h+L*.62*math.sin(r)-L*.12
        shape(c,[(tx,-h),(mx,my,ex,ey),(mx+6,my+46*g+4,tx,-h+6)],0xFF3FA35B if i%2 else 0xFF57BD6E,INK,7)
    if g>.93:
        for i in range(nuts):
            c.drawCircle(tx-34+i*34,-h+34+(i%2)*14,27,fill(0xFF7A4B28)); c.drawCircle(tx-34+i*34,-h+34+(i%2)*14,27,stroke(INK,7,0))
    c.restore()
def coatk(c,x,y,k):
    c.save(); c.translate(x,y); c.scale(k,k); coat(c,0,0); c.restore()
def coat(c,x,y,sw=0):
    P=[(x-34,y-26),(x,y-8,x+34,y-26),(x+84,y-6),(x+122+sw,y+74),(x+82+sw,y+92),(x+66,y+50),(x+70+sw*.6,y+128),(x-70+sw*.6,y+128),(x-66,y+50),(x-82+sw,y+92),(x-122+sw,y+74),(x-84,y-6)]
    shape(c,P,0xFFFFC93C,INK,8); line(c,[(x-64+sw*.3,y+84),(x+64+sw*.3,y+84)],0xFFFF8A3D,14)
    shape(c,[(x-20,y-20),(x,y-6),(x+20,y-20),(x+13+sw*.5,y+127),(x-13+sw*.5,y+127)],0xFFFFF3D0,INK,6)
    return
    shape(c,[(x-70,y),(x-20,y-34,x+30,y-26),(x+66,y-20,x+76,y+6),(x+92+sw,y+150),(x+40+sw,y+158),(x+38,y+60),(x-30,y+60),(x-40+sw,y+168),(x-96+sw,y+156)],0xFFFFC93C,INK,8)
    line(c,[(x+4,y-26),(x+6,y+58)],INK,5)
def cup(c,x,y,s=1.,tea=True):
    shape(c,[(x-26*s,y-34*s),(x+26*s,y-34*s),(x+20*s,y),(x-20*s,y)],0xFFFFFFFF,INK,7)
    if tea: line(c,[(x-20*s,y-27*s),(x+20*s,y-27*s)],0xFFB5722A,8)
def pot(c,x,y,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot)
    line(c,[(-40,-34),(-78,-62)],INK,20); line(c,[(-40,-34),(-76,-60)],0xFFB8573A,9)
    c.drawArc(skia.Rect(20,-70,80,-14),-80,180,False,stroke(INK,10))
    c.drawOval(skia.Rect(-52,-80,52,2),fill(0xFFB8573A)); c.drawOval(skia.Rect(-52,-80,52,2),stroke(INK,8,0)); c.drawCircle(0,-88,10,fill(INK)); c.restore()
def steam(c,x,y,t,n=3,a=170):
    for i in range(n):
        u=(t*.6+i/n)%1; xx=x-18+i*18
        c.drawPath(path([(xx,y-90*u),(xx+16*math.sin(t*3+i),y-90*u-18,xx,y-90*u-36)]),stroke(skia.Color(255,255,255,int(a*(1-u))),8,0))
def fist(c,x,y,hot=0,r=86):
    f=rgb(mix(0xA9C7FF,0xFF5A4F,hot)); rr=skia.RRect.MakeRectXY(skia.Rect(x-r,y-r*.92,x+r,y+r*.92),38,38)
    c.drawRRect(rr,fill(f)); c.drawRRect(rr,stroke(NAVY,12))
    for k in (-.42,.02,.46): line(c,[(x+r*.12,y+r*k),(x+r*.92,y+r*k)],NAVY,7)
    line(c,[(x-r*.1,y+r*.6),(x+r*.0,y-r*.1),(x+r*.45,y-r*.05)],NAVY,8)
def star(c,x,y,r,col=0xFFFFD23F):
    p=[(x+(r if i%2==0 else r*.45)*math.cos(math.pi*i/5-1.57),y+(r if i%2==0 else r*.45)*math.sin(math.pi*i/5-1.57)) for i in range(10)]
    shape(c,p,col,INK,5)
# ---------- characters
def teo(c,t,x,hip=None,neck=None,head=None,hL=None,hR=None,fL=None,fR=None,face='calm',look=(-1,0),rot=0,front=None):
    hip=hip or (x,-205); neck=neck or (hip[0],hip[1]-172); head=head or (neck[0]-3,neck[1]-62)
    hL=hL or (neck[0]-70,neck[1]+120); hR=hR or (neck[0]+60,neck[1]+130); fL=fL or (x-46,-6); fR=fR or (x+46,-6)
    c.drawOval(skia.Rect(x-90,-8,x+90,14),fill(skia.Color(0,0,0,38)))
    limb(c,hip,fL,112,1,INK,16); limb(c,hip,fR,112,1,INK,16)
    for f in (fL,fR): line(c,[f,(f[0]-24,f[1])],INK,16)
    line(c,[hip,neck],INK,17); sh=(neck[0],neck[1]+16)
    limb(c,sh,hR,92,-1,INK,14)
    c.save(); c.translate(*head); c.rotate(rot)
    fl=math.sin(t*4)*8
    for k in (0,1): c.drawPath(path([(52,-16),(80,-26+k*22+fl,108,-8+k*26+fl)]),stroke(rgb(0xE5383B),13,.6))
    c.drawCircle(0,0,60,fill(0xFFFFFFFF)); c.drawCircle(0,0,60,stroke(INK,11,0))
    c.save(); p=skia.Path(); p.addCircle(0,0,56); c.clipPath(p,doAntiAlias=True); c.drawRect(skia.Rect(-70,-36,70,-10),fill(RED)); c.restore()
    lx,ly=look; o=lx*14
    if face=='shock':
        for ex in (-24,20): c.drawCircle(ex+o*.4,4,15,fill(0xFFFFFFFF)); c.drawCircle(ex+o*.4,4,15,stroke(INK,5,0)); c.drawCircle(ex+o*.6-3,4,5,fill(INK))
        c.drawOval(skia.Rect(-14+o*.4,24,14+o*.4,50),fill(INK))
    else:
        bl=(t%3.1)<.12
        for ex in (-20,18):
            if bl or face in('sip','happy'): c.drawPath(path([(ex+o-9,6),(ex+o,-2,ex+o+9,6)]),stroke(INK,6,0))
            else: c.drawCircle(ex+o,4+ly*5,7.5,fill(INK))
        if face=='talk': c.drawOval(skia.Rect(-10+o,20,12+o,24+14*abs(math.sin(t*17))),fill(INK))
        elif face=='sip': c.drawCircle(o,28,5,fill(INK))
        elif face=='flat': line(c,[(-10+o,28),(12+o,28)],INK,6)
        else: c.drawPath(path([(-12+o,24),(o,38,14+o,24)]),stroke(INK,6,0))
    c.restore()
    if front: front(c,hL)
    limb(c,sh,hL,92,-1,INK,14); c.drawCircle(*hL,11,fill(INK)); c.drawCircle(*hR,11,fill(INK))
def vuong(c,t,x,fx,fy=-440,hot=0,face='yell',drop=0,slow=True,wob=0,coat_on=False,rot=0,r=86,bent=False):
    hip=(x+20,-255+drop); neck=(x+72,-425+drop); head=(x+66+wob,-532+drop)
    c.drawOval(skia.Rect(x-150,-8,x+170,16),fill(skia.Color(0,0,0,38)))
    limb(c,hip,(x-128,-6),150,1,NAVY,21); limb(c,hip,(x+135,-6),150,-1,NAVY,21)
    for f in (x-128,x+135): line(c,[(f,-6),(f+34,-6)],NAVY,21)
    line(c,[hip,neck],NAVY,23); s=(neck[0],neck[1]+18)
    limb(c,s,(x-70,-330+drop) if not bent else lerp((x-70,-330+drop),(x-50,-250+drop),.6),95,1,NAVY,19)
    c.save(); c.translate(*head); c.rotate(rot+(-4 if face=='yell' else 0))
    rr=skia.RRect.MakeRectXY(skia.Rect(-88,-86,88,86),26,26); c.drawRRect(rr,fill(rgb(0xCFE0FF))); c.drawRRect(rr,stroke(NAVY,14))
    if face=='yell':
        m=6*math.sin(t*(2.2 if slow else 40))
        line(c,[(-18,-46),(14,-30)],NAVY,12); line(c,[(70,-46),(42,-30)],NAVY,12)
        for ex in (4,54): c.drawCircle(ex,-12,9,fill(NAVY))
        shape(c,[(-14,16),(70,14),(66+m,64),(-6-m,66)],0xFF8E2B3A,NAVY,8); c.drawRect(skia.Rect(-6,18,64,30),fill(0xFFFFFFFF))
    elif face=='pain':
        for ex in (0,52): line(c,[(ex-12,-24),(ex+10,-12),(ex-12,0)],NAVY,8)
        c.drawOval(skia.Rect(8,18,50,60),fill(NAVY))
    else:
        for ex in (-6,48):
            c.drawPath(path([(ex+(3+k*1.1)*math.cos(k*.8+t*5),-14+(3+k*1.1)*math.sin(k*.8+t*5)) for k in range(16)]),stroke(NAVY,5,0))
        if face=='talk' : c.drawOval(skia.Rect(6,22,46,28+26*abs(math.sin(t*14))),fill(NAVY))
        else: c.drawPath(path([(-4,40),(12,24,26,40),(40,54,52,38)]),stroke(NAVY,8,0))
    c.restore()
    if bent: limb(c,s,(fx-40,fy),88,1,NAVY,21)
    else: line(c,[s,(fx-70,fy)],NAVY,23)
    fist(c,fx,fy,hot,r)
    if coat_on: coat(c,fx-4,fy-124,6*math.sin(t*1.5) if slow else -40)
# ---------- scene
def world(c,t):
    m=mins(t); a,b=sky(m)
    c.drawRect(skia.Rect(-900,-1900,2200,0),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,-1300),(0,0)],[rgb(a),rgb(b)])))
    u=(m-400)/(1100-400); sx,sy=60+960*u,-560-560*math.sin(math.pi*cl(u*.93+.04))
    c.drawCircle(sx,sy,120,fill(skia.Color(255,236,150,70))); c.drawCircle(sx,sy,78,fill(rgb(mix(0xFFE27A,0xFF7B4A,cl((m-960)/110)))))
    for i,(x,y,s) in enumerate([(120,-1080,1.1),(700,-930,.8),(1150,-1150,1.2),(420,-760,.6)]): cloud(c,(x+m*.55*(1+i*.2)+300)%1900-450,y,s)
    night=cl((m-960)/120); hill=rgb(mix(0x9BD39A,0x7C6E9A,night)); hill2=rgb(mix(0x7CC284,0x62588A,night))
    c.drawOval(skia.Rect(-500,-250,620,400),fill(hill)); c.drawOval(skia.Rect(420,-190,1700,400),fill(hill2))
    c.drawRect(skia.Rect(-900,0,2200,1500),fill(rgb(mix(0xF0D9A6,0xC79A86,night)))); c.drawPath(path([(-900,0),(2200,0)]),stroke(INK,9))
    for i in range(14): x=-420+i*150; line(c,[(x,46+(i*37)%90),(x+34,46+(i*37)%90)],rgb(mix(0xD0B57C,0xA47A70,night)),7)
def speed(c,t,x,y,n=16,a=150):
    import random
    r=random.Random(int(t*15))
    for i in range(n):
        yy=y-420+r.random()*840; xx=x-700+r.random()*900; line(c,[(xx,yy),(xx+160+r.random()*260,yy)],skia.Color(255,255,255,a),5+r.random()*7)
HIT,NUT=30.9,32.1; TX=1190; TB=500
def table(c,x,k=1):
    c.save(); c.translate(x,0); c.scale(k,k); line(c,[(-60,-150),(-74,0)],INK,11); line(c,[(60,-150),(74,0)],INK,11)
    shape(c,[(-108,-166),(108,-166),(108,-146),(-108,-146)],0xFFD9A066,INK,8); c.restore()
def stool(c,x,k=1):
    c.save(); c.translate(x,0); c.scale(k,k); shape(c,[(-48,-104),(48,-104),(40,-2),(-40,-2)],0xFFC97B4A,INK,8); c.restore()
def bounce(u): u=cl(u); return 0 if u<=0 else u+.35*math.sin(math.pi*u)*(1-u*.3)
def scene(c,t):
    fx=kf(t,FX,(lambda x:cl(x)**2) if t<2.2 else ss); fy=-440; X=680
    world(c,t)
    g=0 if t<12.7 else cl(.06+.94*ss((t-13.0)/1.7))
    hot=kf(t,[(21.65,0),(21.8,1),(22.6,1),(24.2,0)])
    coat_on=15.9<=t<HIT
    sh=26*math.exp(-(t-HIT)*3)*math.sin((t-HIT)*30) if t>HIT else 0
    tree(c,TX,g,sh=sh,nuts=3 if t<NUT-.45 else 2)
    if t<2.2: speed(c,t,500,-440)
    if 29.55<=t<HIT: speed(c,t,800,-440,24,190)
    jit=9*math.sin(t*70) if 21.75<t<22.6 else 0
    if 17.55<t: stool(c,720,bounce((t-17.55)/.3))
    if 11.9<t<14: m=ss((t-11.9)/.5)*(1-ss((t-13.2)/.6)); c.drawOval(skia.Rect(TX-42*m,-14*m,TX+42*m,16*m),fill(0xFF9A7443))
    # ---- Vuong Ca
    vx=kf(t,[(29.5,0),(29.72,90),(HIT,843)],lambda x:cl(x)); dr=kf(t,[(NUT,0),(NUT+.12,46),(NUT+.7,30)])
    if t<HIT: vuong(c,t,vx,fx+jit,fy+kf(t,[(29.45,0),(29.56,-78),(30.1,-70),(30.8,0)])+(12*math.sin(t*22) if t>29.8 else 0),hot,'pain' if 21.75<t<22.9 else 'yell',slow=2.2<t<29.5,coat_on=coat_on,r=kf(t,[(.3,72),(1.6,100)]),wob=6*math.sin(t*40) if t>29.6 else 0)
    else:
        f='pain' if t<33.0 else ('talk' if 33.3<t<34.35 else 'dizzy')
        if t<NUT: vuong(c,t,843,1078,-440,0,'pain',slow=False,r=92)
        else: vuong(c,t,843,kf(t,[(NUT,1078),(32.9,1062)]),kf(t,[(NUT,-440),(32.9,-400)]),0,f,drop=dr,rot=5*math.sin(t*4)*ss((t-NUT)/.4),r=kf(t,[(NUT+.4,92),(NUT+.85,66)]),bent=True)
    # ---- Teo
    if t>17.55 and t<21.0 or t>=21.0: table(c,TB,bounce((t-17.55)/.3))
    if t<2.2:
        q=6*math.sin(t*50) if t>.9 else 0
        teo(c,t,X,neck=(X+14,-377),hL=(X-30+q,-330),hR=(X+66,-350),face='shock')
    elif t<5.2:
        w=ss((t-3.3)/.4)*(1-ss((t-4.9)/.3)); f='shock' if t<2.7 else ('talk' if 4.15<t<5.15 else 'flat')
        teo(c,t,X,hL=lerp((X-60,-320),(X-52,-352),w),hR=(X+60,-290),face=f,look=(-1,cl(w*1.6)),rot=-6*w)
        if w>.3: hx,hy=lerp((X-60,-320),(X-52,-352),w); c.drawCircle(hx+8,hy+6,17,fill(0xFFFFFFFF)); c.drawCircle(hx+8,hy+6,17,stroke(INK,6,0)); line(c,[(hx+8,hy-3),(hx+8,hy+6),(hx+15,hy+6)],RED,4)
    elif t<6.6:
        u=ss((t-5.2)/1.3); x=X+u*130; s=math.sin(t*11)*(1 if .05<u<.95 else 0)
        teo(c,t,x,hip=(x,-207+6*abs(s)),fL=(x-46*s-10,-6-24*max(0,s)),fR=(x+46*s+10,-6-24*max(0,-s)),hL=(x-50*s,-270),hR=(x+50*s,-270),look=(1,0))
    elif t<9.2:
        u=t-6.6; x=810; n=int(cl(u/.75,0,2)); k=ss((u%.75)/.4) if u<1.5 else 1; w=[250,125,62][n]; k0=bounce(u/.2)*(1-ss((t-8.72)/.2)); hh=(150-30*n)*k0
        wn=(lerp(w*2,w,k) if n else 250)*min(1,k0); yy=-300+18*math.sin(u*8)*(u<1.6)
        hl,hr=(x-wn/2,yy),(x+wn/2,yy)
        def bl(c,_):
            if k0<.05: return
            shape(c,[(x-wn/2,yy),(x+wn/2,yy),(x+wn/2,yy+hh),(x-wn/2,yy+hh)],0xFFF48FB1,INK,8)
            for k2 in range(1,4-n): line(c,[(x-wn/2+wn*k2/(4-n),yy+8),(x-wn/2+wn*k2/(4-n),yy+max(8,hh-8))],0xFFFFFFFF,6)
        teo(c,t,x,hL=hl,hR=hr,front=bl,look=(0,.6) if t<8.8 else (-1,0))
    elif t<11.8:
        x=830; s=abs(math.sin((t-9.2)*math.pi*1.55)); y=-46*math.sin(s*math.pi)
        teo(c,t,x,hip=(x,-205+y),fL=(x-26-58*s,-6+y),fR=(x+26+58*s,-6+y),hL=(x-70-60*s+60*s*s,-250-270*s+y),hR=(x+70+60*s-60*s*s,-250-270*s+y),face='happy',look=(0,0))
    elif t<14.8:
        x=1040
        if t<12.9:
            d=math.sin((t-11.8)*12); hy=-190-30*d
            teo(c,t,x,hip=(x,-190),neck=(x+34,-352),hL=(x+92,hy),hR=(x+66,hy-40),look=(1,.8))
            kk=min(bounce((t-11.8)/.2),1-ss((t-12.68)/.2)); c.save(); c.translate(x+80,hy-20); c.scale(kk,kk); c.translate(-x-80,-hy+20)
            line(c,[(x+52,hy-70),(x+140,hy+110)],0xFF8A5A30,11); shape(c,[(x+126,hy+92),(x+160,hy+110),(x+170,hy+158),(x+134,hy+140)],0xFFB9C2CC,INK,6); c.restore()
        else:
            v=ss((t-13.3)/.6); teo(c,t,x-40*v,hL=(x-90,-250),hR=lerp((x+70,-200),(x+40,-330),1-v),look=(1,-cl(v*1.4)),face='happy' if t>14.2 else 'calm')
    elif t<17.0:
        u=ss((t-14.95)/.95); x=lerp(1000,X+20,u); w=math.sin(t*13)*(.03<u<.97); hang=t>=15.9; q=ss((t-14.8)/.18)
        cxy=lerp((x+40,-330),(x-82,-400),q); rl=ss((t-16.0)/.5); f='talk' if 16.3<t<17.05 else 'calm'
        hl=(cxy[0]+4,cxy[1]+30) if not hang else lerp((fx+90,-470),(x-60,-270),rl)
        kc=bounce((t-14.8)/.2)
        teo(c,t,x,fL=(x-46*w-10,-6-22*max(0,w)),fR=(x+46*w+10,-6-22*max(0,-w)),hL=hl,hR=lerp((x+60,-260),(x+66,-250),ss((t-16.5)/.4)),face=f)
        if not hang: coatk(c,*cxy,kc)
    elif t<25.6:
        x=kf(t,[(17.6,700),(18.2,720)]); sit=ss((t-17.85)/.45); hip=lerp((x,-205),(x,-128),sit); PX=TB+66
        P=kf(t,[(17.0,(x+70,-250)),(17.75,(PX,-172)),(19.0,(PX,-172)),(19.35,(TB+40,-250)),(20.0,(TB+40,-250)),(20.15,(TB+88,-250)),(20.7,(TB+88,-250)),(21.0,(PX,-172))])
        pour=ss((t-19.3)/.15)*(1-ss((t-19.95)/.1))+ss((t-20.15)/.1)*(1-ss((t-20.65)/.15)); f='calm'
        hx=584
        c1=kf(t,[(20.9,(TB-38,-168)),(21.65,(hx,-392)),(22.4,(hx,-392)),(23.2,(TB-38,-168))])
        c2=kf(t,[(23.2,(TB+10,-168)),(23.9,(x-62,-268)),(24.9,(x-62,-268)),(25.5,(TB+10,-168))])
        if 23.7<t<25.0: f='sip'
        if 17.0<t<17.05: f='talk'
        hold1=21.0<t<23.1; hold2=t>=23.2
        hl=(c1[0]+22,c1[1]-14) if hold1 else ((c2[0]+20,c2[1]-14) if hold2 else (P[0]+66,P[1]-44))
        def props(c,_):
            if t>17.7: cup(c,*c1,tea=t>19.7); cup(c,*c2,tea=20.4<t<24.6)
            if pour>.6: line(c,[(P[0]-79,P[1]-26),(P[0]-79,-196)],0xFFB5722A,8)
            kp=bounce((t-17.0)/.2); c.save(); c.translate(P[0]+60,P[1]-40); c.scale(kp,kp); c.translate(-P[0]-60,-P[1]+40); pot(c,P[0],P[1],-22*pour); c.restore()
            if 20.6<t<25.5: steam(c,c1[0],c1[1]-46,t); (steam(c,c2[0],c2[1]-46,t+.3) if t<24.6 else None)
        legs=dict(fL=(x-70,-6),fR=(x-20,-6)) if sit>.5 else {}
        teo(c,t,x,hip=hip,hL=hl,hR=(x+50,hip[1]-60),face=f,look=(-1,0),front=props,rot=(-8 if f=='sip' else 0),**legs)
    else:
        ck=kf(t,[(31.3,(TB-38,-168)),(31.9,(X+58,-250)),(34.8,(X+58,-250)),(35.1,(X+44,-318)),(36.0,(X+44,-318)),(36.4,(X+58,-250))]) if t>31.3 else (TB-38,-168)
        pot(c,TB+66,-172); cup(c,TB+10,-168,tea=False)
        if t<31.6: cup(c,*ck)
        x=kf(t,[(25.6,720),(26.6,X)]); up=ss((t-25.6)/.6); hip=lerp((x,-128),(x,-205),up); st=ss((t-26.8)/.5)*(1-ss((t-31.1)/.3)); lean=ss((t-28.9)/.35)*(1-ss((t-31.0)/.3))
        dk=ss((t-29.3)/.22)*(1-ss((t-30.75)/.3)); hip=(hip[0]+16*dk,hip[1]+62*dk)
        nk=(x+12*st+10*lean+10*dk,hip[1]-172+18*dk); lk=(1,0) if t>30.2 else (-1,0)
        hr=lerp((x+50,-270),(x+66,-350),st); hl=lerp((x-60,-270),(x-30,-330),st)
        if 31.3<t<31.6: hl=(ck[0]+22,ck[1]-14)
        if t>=31.6: hr=(ck[0]-12,ck[1]-14)
        teo(c,t,x,hip=hip,neck=nk,head=(nk[0]+lerp(-3,30,lean),nk[1]-lerp(62,52,lean)),hL=hl,hR=hr,face=('sip' if 35.0<t<36.1 else 'happy' if t>NUT+.1 else 'flat' if t>30.9 or t<28.9 else 'calm'),rot=28*lean,look=lk)
        if t>=31.6: cup(c,*ck)
    if t>=HIT:
        cy=kf(t,[(HIT,-560),(HIT+1.2,-128)],lambda x:cl(x)**1.6); coat(c,kf(t,[(HIT,1074),(HIT+1.2,1330)]),cy)
        hx0=909; hd=-532-86+dr
        if t>NUT-.45:
            if t<NUT: u=(t-NUT+.45)/.45; nx,ny=lerp(TX-40,hx0,u),lerp(-800,hd-24,u*u)
            else: u=cl((t-NUT)/.75); nx,ny=lerp(hx0,hx0+290,u),(hd-24)-130*math.sin(math.pi*u)*(1-u)+(-(hd-24)-38)*u*u
            c.drawCircle(nx,ny,37,fill(0xFF7A4B28)); c.drawCircle(nx,ny,37,stroke(INK,8,0)); c.drawCircle(nx-8,ny-6,4,fill(INK)); c.drawCircle(nx+8,ny-6,4,fill(INK))
        if t>NUT+.25:
            for i in range(5): a=t*3.2+i*1.257; star(c,hx0+130*math.cos(a),hd-34+30*math.sin(a),24)
CAPS=[(.25,1.6,'v','ĐỠ NÀY!'),(4.1,5.25,'t','Ủa, còn sớm mà.'),(7.0,8.7,'n','Người ta nói sống chậm lại.'),(9.6,11.0,'n','Tèo sống chậm thiệt.'),(16.3,17.5,'t','Khát nước quá.'),(19.3,21.2,'n','Đánh nhau thì cũng phải uống nước.'),(29.45,30.5,'v','ĐỠ NÀY!'),(33.25,34.9,'v','Cây ở đâu ra vậy?')]
def pop(t,a): u=cl((t-a)/.16); return .6+.4*u+.12*math.sin(math.pi*u)
def sfxword(c,s,x,y,size,t,a,b,col,rot=-8):
    if a<=t<b: c.save(); c.translate(x,y); c.rotate(rot); k=pop(t,a); c.scale(k,k); text(c,s,0,0,size,col,INK,24); c.restore()
def hud(c,t):
    if t<3.4:
        k=pop(t,-.2) ; c.save(); c.translate(510,270); text(c,'CÚ ĐẤM CHẬM NHẤT',0,0,88,0xFFFFFFFF,INK,22); text(c,'THẾ GIỚI',0,130,112,0xFFFFD23F,INK,26); c.restore()
    if t>=5.4:
        m=int(mins(t)); s=f'{m//60}:{m%60:02d}'; k=1+.12*math.exp(-6*min(abs(t-a) for a in (6.6,9.4,12.0,28.0)))
        c.save(); c.translate(540,300); c.scale(k,k); rr=skia.RRect.MakeRectXY(skia.Rect(-165,-92,165,52),40,40); c.drawRRect(rr,fill(0xF2FFFFFF)); c.drawRRect(rr,stroke(INK,9,0)); text(c,s,0,18,112,INK if m<1079 else RED); c.restore()
    sfxword(c,'XÈO!',560,560,170,t,21.75,22.8,0xFFFF6B4A); sfxword(c,'VÚT!',720,560,190,t,29.6,30.5,0xFFFFFFFF); sfxword(c,'BỐP!',620,600,190,t,30.9,31.6,0xFFFFD23F); sfxword(c,'CỐC!',400,600,190,t,32.1,32.95,0xFFFF8A3D,8)
    for a in (9.05,11.65): sfxword(c,'+1 gang tay',470,690,84,t,a,a+1.0,0xFFFFD23F,-5)
    for a,b,w,s in CAPS:
        if a<=t<b:
            col={'v':0xFF9EC2FF,'t':0xFFFFD23F,'n':0xFFFFFFFF}[w]; f=skia.Font(TF,74); ls=[s]
            if f.measureText(s)>860:
                ws=s.split(); best=min(range(1,len(ws)),key=lambda i:abs(f.measureText(' '.join(ws[:i]))-f.measureText(' '.join(ws[i:])))); ls=[' '.join(ws[:best]),' '.join(ws[best:])]
            c.save(); c.translate(500,1525-88*(len(ls)-1)); k=pop(t,a); c.scale(k,k)
            for i,l in enumerate(ls): text(c,l,0,i*88,74 if w!='v' else 90,col,INK,22)
            c.restore()
def frame(c,t):
    SEED[0]=int(t*7)*13+5
    c.save(); cx,cy,z=cam(t); sx,sy=shake(t); c.translate(540+sx,960+sy); c.scale(z,z); c.translate(-cx,-cy); scene(c,t); c.restore()
    if 2.2<=t<2.5: c.drawPaint(fill(skia.Color(255,255,255,int(230*(1-(t-2.2)/.3)))))
    if 30.9<=t<31.0 or 32.1<=t<32.18: c.drawPaint(fill(skia.Color(255,255,255,150)))
    hud(c,t)
def still(ts,out):
    n=len(ts); cw,ch=360,640; cols=6; s=skia.Surface(cw*cols,ch*math.ceil(n/cols)); 
    for i,t in enumerate(ts):
        c=s.getCanvas(); c.save(); c.translate(cw*(i%cols),ch*(i//cols)); c.clipRect(skia.Rect(0,0,cw,ch)); c.scale(1/3,1/3); frame(c,t); c.restore()
    s.makeImageSnapshot().save(out,skia.kPNG)
if __name__=='__main__':
    if sys.argv[1]=='still': still([float(x) for x in sys.argv[3:]],sys.argv[2])
    elif sys.argv[1]=='one':
        s=skia.Surface(W,H); frame(s.getCanvas(),float(sys.argv[3])); s.makeImageSnapshot().save(sys.argv[2],skia.kPNG)
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-threads','1','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        s=skia.Surface(W,H); c=s.getCanvas()
        for i in range(a,b): frame(c,i/FPS); p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait()
