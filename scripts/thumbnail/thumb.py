import cv2,numpy as np
import sys;sys.path.insert(0,"../film")
import comp as C
from comp import draw,WH
r=lambda n:cv2.resize(cv2.imread(f'th/{n}.jpg'),(1280,720),interpolation=cv2.INTER_AREA)
Y=(255,214,0)
def setwh(w,h):C.W,C.H=w,h
def big(f,t,x,y,s,c=WH,al='l'):
    for dx in range(-7,8,7):
        for dy in range(-7,8,7):draw(f,t,'Black',s,x+dx,y+dy,1,(6,14,20),al,sh=0)
    draw(f,t,'Black',s,x,y,1,c,al,sh=1)
setwh(1280,720)
lift=lambda i,a=1.15,b=8:cv2.convertScaleAbs(i,alpha=a,beta=b)
# A 상자 / 도시
b,c=r('box'),lift(r('city'),1.3,12);f=c.copy();x=596;f[:,:x]=b[:,:x];f[:,x-4:x+4]=255
big(f,'지도 상자',40,560,112);big(f,'도시로!',1240,560,132,Y,'r');cv2.imwrite('th/A.jpg',f,[1,93])
# B 타워
f=lift(r('tower'),1.2,8);big(f,'촬영이',44,150,160);big(f,'아닙니다',44,340,160,Y);cv2.imwrite('th/B.jpg',f,[1,93])
# C 야경
f=cv2.convertScaleAbs(r('night'),alpha=1.7,beta=10);big(f,'이 부산,',46,60,170);big(f,'가짜입니다',46,520,180,Y);cv2.imwrite('th/C.jpg',f,[1,93])
# 세로 표지
setwh(1080,1920)
f=lift(cv2.imread('v/s1b/0066.jpg'),1.15,8);big(f,'이 부산,',540,170,190,WH,'c');big(f,'촬영이 아닙니다',540,396,142,Y,'c');cv2.imwrite('th/V.jpg',f,[1,93])
I=[cv2.resize(cv2.imread(f'th/{n}.jpg'),(853,480)) for n in 'ABC'];v=cv2.resize(cv2.imread('th/V.jpg'),(540,960));g=np.zeros((960,853*2+540,3),np.uint8);g[:480,:853]=I[0];g[:480,853:1706]=I[1];g[480:,:853]=I[2];g[:,1706:]=v
s=cv2.resize(cv2.imread('th/A.jpg'),(320,180));g[540:720,900:1220]=s;s=cv2.resize(cv2.imread('th/B.jpg'),(320,180));g[540:720,1260:1580]=s;s=cv2.resize(cv2.imread('th/C.jpg'),(320,180));g[750:930,900:1220]=s
cv2.imwrite('sc.jpg',g)
