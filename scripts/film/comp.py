import cv2,numpy as np,subprocess,sys,os,glob,functools
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS,DUR=1920,1080,24,90;N=FPS*DUR;OR=(255,159,90);WH=(255,255,255);SO=(206,222,228)
F=functools.lru_cache(None)(lambda w,s:ImageFont.truetype(f'fonts/Pretendard-{w}.otf',s))
E=lambda u:0 if u<0 else 1 if u>1 else u*u*(3-2*u)
out=lambda u:1-(1-min(1,max(0,u)))**3
@functools.lru_cache(600)
def spr(txt,w,s,c=WH,sh=1.,bg=None):
    f=F(w,s);l=txt.split('\n');d=ImageDraw.Draw(Image.new('L',(1,1)));ww=max(d.textlength(x,font=f) for x in l);lh=int(s*1.28);p=36 if bg is None else 0
    if bg is not None:
        px,py=int(s*.62),int(s*.36);im=Image.new('RGBA',(int(ww)+2*px,lh*len(l)+2*py-int(s*.1)),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle([0,0,im.width-1,im.height-1],im.height/2 if len(l)==1 else 18,fill=bg);q.text((px,py-int(s*.02)),txt,font=f,fill=c,spacing=lh-s)
    else:
        sz=(int(ww)+2*p,lh*len(l)+2*p);t=Image.new('L',sz,0);y=p;q=ImageDraw.Draw(t)
        for x in l:q.text((p,y),x,font=f,fill=255);y+=lh
        im=Image.new('RGBA',sz,(4,14,20,0));a=np.asarray(t.filter(ImageFilter.GaussianBlur(max(3,s*.16))),float)*1.5*sh;a2=np.asarray(t.filter(ImageFilter.GaussianBlur(2)),float)*.55*sh;im.putalpha(Image.fromarray(np.clip(np.maximum(a,a2),0,235).astype(np.uint8)));im.alpha_composite(Image.merge('RGBA',[Image.new('L',sz,k) for k in c]+[t]))
    A=np.asarray(im);return A[:,:,2::-1].astype(np.float32),A[:,:,3:4].astype(np.float32)/255,p
def draw(fr,txt,w,s,x,y,a=1,c=WH,al='l',bg=None,sh=1.):
    if a<=.004:return
    col,m,p=spr(txt,w,s,c,sh,bg);h,ww=m.shape[:2];x=int(round(x-(ww/2 if al=='c' else ww-p if al=='r' else p)));y=int(round(y-p));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+ww),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    r=fr[y0:y1,x0:x1];q=m[y0-y:y1-y,x0-x:x1-x]*a;r[:]=(r*(1-q)+col[y0-y:y1-y,x0-x:x1-x]*q+.5).astype(np.uint8)
def rect(fr,x,y,w,h,c,a=1):
    x,y,w,h=map(int,(x,y,w,h));r=fr[max(0,y):y+h,max(0,x):x+w];r[:]=(r*(1-a)+np.array(c[::-1],np.float32)*a).astype(np.uint8)
yy=np.linspace(0,1,H)[:,None,None];xx=np.linspace(0,1,W)[None,:,None]
botG=(1-.62*np.clip((yy-.72)/.28,0,1)**1.3).astype(np.float32);_s=lambda v:v*v*(3-2*v);topG=(1-.48*_s(np.clip(1.25-xx/.6,0,1))*_s(np.clip(1.3-yy/.30,0,1))).astype(np.float32);vig=(1-.20*np.clip(np.hypot(xx-.5,(yy-.5)*.8)/.62-.55,0,1)).astype(np.float32)
GR=(botG*topG*vig);G0=botG*vig;RT=(1-.42*_s(np.clip(1.25-(1-xx)/.42,0,1))*_s(np.clip(1.3-yy/.30,0,1))).astype(np.float32)
cache={}
def img(p):
    if p not in cache:
        if len(cache)>14:cache.pop(next(iter(cache)))
        cache[p]=cv2.imread(p)
        if cache[p] is None:raise SystemExit('missing '+p)
    return cache[p]
fr_=lambda n,i:img(f'fr/{n}/{i:04d}.jpg')
def zoom(im,z,cx=.5,cy=.5):
    if z<=1.0005:return im.copy()
    M=np.float32([[z,0,(1-z)*cx*W],[0,z,(1-z)*cy*H]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def wipe(a,b,u):
    x=int(W*E(u));o=a.copy();o[:,:x]=b[:,:x]
    if 0<x<W:rect(o,x-2,0,4,H,WH)
    return o,x
def tags(f,x,l,r,a=1,y=880):
    if x>0:draw(f,l,'SemiBold',34,max(60,x-24)-0 if x>330 else 60,y,a*min(1,x/260),(8,26,34),'r' if x>330 else 'l',(255,159,90,255)) if 0 else None
def pill(f,t,x,y,a,hot=False):draw(f,t,'SemiBold',32,x,y,a,(10,28,36) if hot else WH,'l',(255,159,90,245) if hot else (9,30,39,215))
def chap(f,t,t0,t1,title):
    a=E((t-t0-.15)/.5)*(1-E((t-t1+.35)/.35));x=96-30*(1-out((t-t0-.15)/.7))
    draw(f,title,'Bold',58,x,72,a);rect(f,x,62,64*out((t-t0-.1)/.6),6,OR,a) if a>.01 else None
def chip(f,t,t0,t1,head,sub,row=0):
    a=E((t-t0)/.35)*(1-E((t-t1+.3)/.3));y=172+row*62;x=96-22*(1-out((t-t0)/.5))
    if a>.004:
        draw(f,head,'Bold',36,x,y,a,OR);w=ImageDraw.Draw(Image.new('L',(1,1))).textlength(head,font=F('Bold',36));draw(f,sub,'Medium',36,x+w+18,y,a)
SUB=[(1.05,3.8,'이 도시는, 카메라로 찍은 것이 아닙니다.'),(4.3,8.1,'지도 데이터로 지어 올린, 부산 용두산공원입니다.'),(9.15,11.1,'시작은 선이었습니다.'),(11.45,14.35,'오픈스트리트맵의 길과 해안선 위에,'),(14.35,19.1,'브이월드 건물 자료로 6,700여 동을 제자리에 세웠습니다.'),(20.15,21.55,'상자였던 건물은,'),(21.55,25.8,'사진과 지도를 대조해 만든 미니어처로 하나씩 바꿨습니다.'),(26.15,29.45,'Claude 3D Builds로 빚은 모형 여든여 개를,'),(29.45,33.4,'파이썬과 C++로 깎고, 이어 붙였습니다.'),(34.45,38.3,'벽과 유리, 물결은 GLSL로 그렸습니다.'),(38.8,42.9,'하늘빛은, 햇빛이 공기에 흩어지는 과정을 계산했습니다.'),(43.35,46.4,'그래서 낮과 노을, 그리고 밤이,'),(46.4,48.85,'실제 해의 위치를 따라 흐릅니다.'),(49.45,51.7,'다음은 움직임이었습니다.'),(52.05,53.8,'드론을 띄우고,'),(54.5,56.4,'차를 몰고,'),(57.0,58.8,'배를 타고,'),(59.4,61.7,'영도대교를 들어 올립니다.'),(62.55,65.2,'그리고 고치고, 또 고쳤습니다.'),(65.65,69.4,'말뚝처럼 서 있던 사람 2,200여 개를 지우고,'),(69.85,73.0,'지나치게 번지던 햇빛을 바로잡고,'),(73.45,74.95,'그리는 횟수를 줄여,'),(74.95,78.1,'아이폰에서 60% 빨라졌습니다.'),(79.15,82.75,'지도 한 장에서 시작한, 용두산공원 3D.'),(83.4,86.5,'이 도시는, 지금도 자라고 있습니다.')]
def tab(n):return {int(l.split(' ',1)[0]):l.split(' ',1)[1] for l in open(f'fr/{n}.txt')}
NOTE=['영도대교 도개 시연','드론 모드2 · GPS 비행','차량 조향 · 브레이크 · 후진','도로 위 유령차 정리','실제 일방통행 · 양방향 반영','선박 자율 운항','벽 얼룩 · 벽돌 줄눈 · 유리 반사','모형 압축 · 거리별 단순화','걷는 사람 최대 1,500명','태양 빛번짐 교정','중앙버스차로 추가','그림자 · 바다 반사 중복 제거']
def scene(t,i):
    ov=[]
    if t<4.0:f=fr_('s1a',min(95,i)).copy()
    elif t<8.6:f=fr_('s1b',min(110,i-96)).copy()
    elif t<19.6:f=fr_('data',min(263,i-206)).copy()
    elif t<23.0:
        u=(t-19.6)/3.4;z=1.02+.03*u;f,x=wipe(zoom(fr_('box',0),z),zoom(fr_('mini',0),z),(t-20.75)/1.25);ov.append(lambda f:(pill(f,'지도 자료로 세운 상자',W-470,900-0,1-E((t-21.4)/.3)),pill(f,'미니어처',96,900,E((t-21.3)/.3),True)))
    elif t<27.0:f=fr_('turn',min(97,i-552)).copy()
    elif t<34.0:f=fr_('drop',min(169,i-648)).copy()
    elif t<36.1:
        u=t-34;z=1.03+.012*u;f,x=wipe(zoom(img('fr/st/brick_o.png'),z,.3,.5),zoom(img('fr/st/brick_n.png'),z,.3,.5),(u-.55)/.85);ov.append(lambda f:(pill(f,'이전',W-220,900,1-E((u-1.1)/.25)),pill(f,'현재',96,900,E((u-.9)/.25),True)))
    elif t<38.3:
        u=t-36.1;z=1.03+.012*u;f,x=wipe(zoom(img('fr/st/quay_o.png'),z),zoom(img('fr/st/quay_n.png'),z),(u-.5)/.85);ov.append(lambda f:(pill(f,'이전',W-220,900,1-E((u-1.05)/.25)),pill(f,'현재',96,900,E((u-.85)/.25),True)))
    elif t<49.0:f=fr_('lapse',min(256,i-919)).copy()
    elif t<54.0:f=fr_('drone',min(119,i-1176)).copy()
    elif t<56.6:f=fr_('drive',min(62,i-1296)).copy()
    elif t<59.0:f=fr_('ship',min(57,i-1359)).copy()
    elif t<62.0:f=fr_('leaf',min(71,i-1416)).copy()
    elif t<65.2:
        if 'nb' not in cache:cache['nb']=(cv2.GaussianBlur(fr_('drop',169),(0,0),9)*.30).astype(np.uint8)
        f=cache['nb'].copy();u=t-62
        for k,n in enumerate(NOTE):
            a=E((u-.35-k*.13)/.3);c,r=k%3,k//3;x=96+c*590;y=330+r*118+24*(1-out((u-.35-k*.13)/.5))
            if a>0:rect(f,x,y+8,5,46,OR,a);draw(f,n,'SemiBold',38,x+24,y+6,a,sh=.4)
        draw(f,'업데이트 80회 이상','Black',84,W-96,64,E((u-.2)/.4),WH,'r')
    elif t<69.4:
        u=t-65.2;a=img('fr/st/ppl_o.png');b=fr_('walk',min(101,i-1565));f,x=wipe(a,b,(u-1.5)/.9);ov.append(lambda f:(pill(f,'이전: 가만히 선 모형',W-440,900,1-E((u-2.0)/.25)),pill(f,'현재: 길을 따라 걷는 사람',96,900,E((u-2.0)/.25),True)))
    elif t<73.0:
        u=t-69.4;z=1.02+.012*u;f,x=wipe(zoom(img('fr/st/sun_o.png'),z,.6,.45),zoom(img('fr/st/sun_n.png'),z,.6,.45),(u-1.0)/1.0);ov.append(lambda f:(pill(f,'이전',W-220,900,1-E((u-1.6)/.25)),pill(f,'현재',96,900,E((u-1.5)/.25),True)))
    elif t<78.2:
        if 'pb' not in cache:cache['pb']=(cv2.GaussianBlur(fr_('lapse',215),(0,0),12)*.42).astype(np.uint8)
        f=cache['pb'].copy();u=t-73;g=out((u-.35)/1.1);g2=out((u-1.0)/1.3)
        draw(f,'아이폰에서 1초에 그리는 화면 수','SemiBold',40,96,232,E((u-.1)/.4),SO,sh=.4)
        for r,(n,v,k,c) in enumerate([('이전',9.9,g,(120,146,156)),('현재',15.8,g2,OR)]):
            y=318+r*150;a=E((u-.2-r*.6)/.3);draw(f,n,'SemiBold',44,96,y+26,a,WH,sh=.4);rect(f,232,y,1180*v/15.8*k,104,c,a) if k>0 else 0;draw(f,f'{v*k:.1f}장','Black',68,232+1180*v/15.8*k+26,y+10,a,WH if r==0 else OR,sh=.4)
        a=E((u-2.1)/.4);draw(f,'+60%','Black',150,W-96,300+0,a*0,OR,'r');draw(f,f'한 장에 보내는 그리기 명령  4,164번 → {int(4164-1442*out((u-1.9)/1.0)):,}번','SemiBold',44,96,662,E((u-1.7)/.4),WH,sh=.4)
        draw(f,'2026년 12월 26일, 시험 페이지의 전경 화면에서 측정','Regular',30,96,734,E((u-1.9)/.4),SO,sh=.4)
    else:f=fr_('finale',min(209,i-1877)).copy()
    return f,ov
XF=[8.6,19.6,34.0,38.3,49.0,62.0,73.0,78.2]
def frame(i):
    t=i/FPS;f,ov=scene(t,i)
    for x in XF:
        k=int(round(x*FPS))
        if k<=i<k+7:
            p,_=scene((k-1)/FPS,k-1);f=cv2.addWeighted(p,1-(i-k+1)/8,f,(i-k+1)/8,0)
    dark=62<=t<65.2 or 73<=t<78.2
    if t>=78.2:f=cv2.convertScaleAbs(f,alpha=1.12,beta=4)
    if not dark:
        k=E((t-8.7)/.5) if t<77 else 0
        f=(f*(GR if k>=1 else G0 if k<=0 else G0+(GR-G0)*k)).astype(np.uint8)
    k=max(E((t-a)/.4)*(1-E((t-b+.3)/.3)) for a,b in((13.8,19.6),(27,34),(38.5,49)))
    if k>0:f=(f*(RT if k>=1 else 1+(RT-1)*k)).astype(np.uint8)
    for o in ov:o(f)
    # 제목과 장 이름
    a=E((t-4.7)/.6)*(1-E((t-8.25)/.35));draw(f,'용두산공원 3D','Black',138,96-40*(1-out((t-4.7)/.9)),690,a);draw(f,'지도에서 도시가 되기까지','SemiBold',50,100-40*(1-out((t-4.95)/.9)),640,E((t-4.95)/.6)*(1-E((t-8.25)/.35)),OR)
    if 8.6<=t<19.6:
        chap(f,t,8.8,19.6,'선에서 시작하다');chip(f,t,10.0,19.4,'OpenStreetMap','길과 해안선');chip(f,t,12.0,19.4,'SRTM','땅의 높낮이',1);chip(f,t,14.3,19.4,'브이월드','건물 윤곽과 층수',2)
        n=int(DT.get(min(263,i-206),'0'));a=E((t-13.8)/.3)*(1-E((t-19.3)/.3));draw(f,f'{n:,}','Black',120,W-150,66,a,WH,'r');draw(f,'동','Bold',54,W-140,126,a,WH);draw(f,'지도에 세운 건물','SemiBold',36,W-96,204,a,WH,'r')
    if 19.6<=t<34:
        chap(f,t,19.7,34,'상자를 미니어처로')
        chip(f,t,23.1,26.9,'Claude 3D Builds','자갈치시장, 1:500 모형' if t<25.08 else '용두산공원, 1:500 모형')
        chip(f,t,27.2,33.8,'Python · C++','겹친 곳을 깎고 땅 높이를 맞춤')
        if t>=27:n=int(DP.get(min(169,i-648),'83'));a=E((t-27.1)/.3)*(1-E((t-33.7)/.3));draw(f,f'{n}','Black',120,W-150,66,a,WH,'r');draw(f,'개','Bold',54,W-140,126,a,WH);draw(f,'합친 미니어처 모형','SemiBold',36,W-96,204,a,WH,'r')
    if 34<=t<49:
        chap(f,t,34.1,49,'빛과 재질');chip(f,t,34.3,36.1,'GLSL','벽돌 줄눈과 빗물 자국');chip(f,t,36.2,38.3,'GLSL','유리창, 물결, 보도블록');chip(f,t,38.6,48.8,'C++','공기에 흩어지는 햇빛 계산')
        if t>=38.3:
            h,el,_=eval(LP.get(min(256,i-919),'[14.2,26,0]').replace('null','0'));a=E((t-38.6)/.4)*(1-E((t-48.7)/.3));draw(f,f'{int(h):02d}:{int(h%1*60):02d}','Black',104,W-96,66,a,WH,'r');draw(f,f'해 높이 {el:.0f}°'.replace('-','−'),'SemiBold',40,W-96,192,a,WH,'r')
    if 49<=t<62:
        chap(f,t,49.1,62,'움직이는 도시')
        for a0,a1,h,s in[(49.4,53.95,'드론 비행','바람과 기울기까지 계산'),(54.05,56.55,'차량 주행','신호와 통행 방향을 따르는 도로'),(56.65,58.95,'선박 운항','물길과 다리 높이를 살피는 배'),(59.05,61.95,'영도대교 도개','상판이 75도까지 열림')]:chip(f,t,a0,a1,h,s)
    if 62<=t<78.2:chap(f,t,62.1,78.2,'고치고, 또 고치고')
    if 65.2<=t<69.4:chip(f,t,65.5,69.3,'길 정리','서 있던 모형 약 2,250개 삭제')
    if 69.4<=t<73:chip(f,t,69.6,72.9,'빛번짐','실제 태양 크기와 자연광 색에 맞춤')
    # 끝 화면
    if t>=86.4:
        k=E((t-86.4)/.8);f=(f*(1-.42*k)).astype(np.uint8)
        draw(f,'용두산공원 3D','Black',150,W/2,330,k,WH,'c');draw(f,'지금도 업데이트 중','SemiBold',54,W/2,528,E((t-86.8)/.6),OR,'c')
        a=E((t-87.1)/.6);draw(f,'Three.js · GLSL · Python · C++ · Claude 3D Builds','Medium',34,W/2,660,a,WH,'c')
        draw(f,'길과 해안선 © OpenStreetMap 기여자   ·   건물 국토교통부 브이월드 GIS건물통합정보   ·   지형 SRTM','Regular',26,W/2,900,a,SO,'c');draw(f,'건물 높이와 외관, 조명의 일부는 추정과 연출입니다. 내레이션은 제작자 본인의 목소리를 AI로 합성했습니다.','Regular',26,W/2,944,a,SO,'c')
    for a,b,s in SUB:
        if a<=t<b:draw(f,s,'SemiBold',46,W/2,968,E((t-a)/.18)*(1-E((t-b+.18)/.18)),WH,'c',sh=1.25)
    k=min(1,t/.6)*min(1,(DUR-t)/1.0)
    return f if k>=1 else (f*k).astype(np.uint8)
def lod(n):
    try:return tab(n)
    except FileNotFoundError:return {}
DT,DP,LP=lod('data'),lod('drop'),lod('lapse')
if __name__=='__main__':
    if len(sys.argv)>1:
        L=[float(x) for x in sys.argv[1:]];I=[cv2.resize(frame(int(x*FPS)),(960,540),interpolation=cv2.INTER_AREA) for x in L]
        while len(I)%3:I.append(I[0]*0)
        cv2.imwrite('sc.jpg',np.vstack([np.hstack(I[j:j+3]) for j in range(0,len(I),3)]));sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','silent.mp4'],stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
        if i%240==0:print(i,file=sys.stderr)
    p.stdin.close();assert p.wait()==0
