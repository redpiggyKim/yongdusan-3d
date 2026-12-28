// 페이지 안에서 실행: SH[이름]={n,setup(),at(i)}
(()=>{const A=__api,T=A.THREE,S=A.S,F=window.__film,E=u=>u<0?0:u>1?1:u*u*(3-2*u),mix=(a,b,u)=>a+(b-a)*u,mv=(a,b,u)=>a.map((v,i)=>mix(v,b[i],u)),FPS=24,dt=1/24;
const ease=u=>mix(u,E(u),.6);const tiles=S.children.map((g,i)=>[g,i]).filter(([g,i])=>g.isGroup&&(i===43||(i>=45&&i<=126))).map(q=>q[0]);window.tiles=tiles;
const step=(t,d=dt)=>A.frame(t,d,true),lod=()=>A.updateLOD();
// 미니어처로 바뀌기 전의 상자 건물(같은 외곽선, 같은 높이)
let boxes=null;const mkBoxes=()=>{if(boxes)return boxes;const P=[],N=[],B=[],bs=[];const V2=T.Vector2;for(const b of A.B){if(!b.mini)continue;const y0=(b.g0||0)-3,y1=b.top||y0+(b.h||8);if(y1-y0<3)continue;let p=b.p.map(q=>new V2(q[0],q[1]));if(T.ShapeUtils.area(p)<0)p.reverse();const cx=p.reduce((s,q)=>s+q.x,0)/p.length,cz=p.reduce((s,q)=>s+q.y,0)/p.length;const id=bs.length;bs.push([cx,cz]);const v0=P.length/3;const add=(x,y,z,nx,ny,nz)=>{P.push(x,y,z);N.push(nx,ny,nz);B.push(id)};
  for(const f of T.ShapeUtils.triangulateShape(p,[]))for(const k of [f[0],f[2],f[1]])add(p[k].x,y1,p[k].y,0,1,0);
  for(let i=0;i<p.length;i++){const a=p[i],c=p[(i+1)%p.length],l=Math.hypot(c.x-a.x,c.y-a.y)||1,nx=(c.y-a.y)/l,nz=-(c.x-a.x)/l;for(const [q,y] of [[a,y0],[a,y1],[c,y1],[a,y0],[c,y1],[c,y0]])add(q.x,y,q.y,nx,0,nz)}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));
 const m=new T.Mesh(g,new T.MeshStandardMaterial({color:0xd9d6cf,roughness:.95,side:T.DoubleSide}));m.castShadow=m.receiveShadow=true;m.frustumCulled=false;S.add(m);
 // 모형 자리의 빈 땅
 const n=121,gg=new T.PlaneGeometry(1830,1830,n-1,n-1);gg.rotateX(-Math.PI/2);const gp=gg.attributes.position;for(let i=0;i<gp.count;i++){const x=gp.getX(i),z=gp.getZ(i);gp.setY(i,A.isLand(x,z)?A.H(x,z)-.35:-6)}gg.computeVertexNormals();const gm=new T.Mesh(gg,new T.MeshStandardMaterial({color:0x8f9390,roughness:1}));gm.receiveShadow=true;S.add(gm);
 return boxes={m,gm,P0:Float32Array.from(P),B,bs,g}};
const setDrop=(own,k)=>{}; 
const hideExtras=(on)=>{for(const i of [137])S.children[i].visible=!on;if(window.__leaves)window.__leaves.visible=!on;if(A.WALK)A.WALK.im.visible=!on};
const night=h=>A.setClock(h);
window.SH={
 s1a:{n:96,setup(){night(16.95);F.sh=30;F.mi=0},at(i){const u=ease(i/95);step(i*dt);look(mv([575,97,-290],[500,85,-238],u),mv([-500,72,455],[-500,70,470],u),mix(50,46,u));lod()}},
 s1b:{n:111,setup(){night(17.05);F.sh=30;F.mi=0},at(i){const u=ease(i/110);step(4+i*dt);look(mv([262,52,340],[196,96,262],u),mv([-25,66,-53],[-25,84,-53],u),mix(39,36,u));lod()}},
 box:{n:1,setup(){A.setTime('day');F.sh=1;F.mi=1;const b=mkBoxes();for(const g of tiles)g.visible=false;hideExtras(true)},at(){step(1);look([-75,95,665],[-190,14,425],38);lod();A.redraw()},end(){for(const g of tiles)g.visible=true;boxes.m.visible=boxes.gm.visible=false;hideExtras(false)}},
 mini:{n:1,setup(){A.setTime('day');F.sh=1;F.mi=1},at(){step(1);look([-75,95,665],[-190,14,425],38);lod();A.redraw()}},
 turn:{n:98,setup(){A.setClock(14.2);F.sh=1;F.mi=0;this.vis=S.children.map(c=>c.visible);this.fog=S.fog;S.fog=null;this.bg=S.background;S.background=new T.Color(0x0a1f28);
   const pick=[[-190,445.3],[-4.1,15]].map(([x,z])=>tiles.filter(g=>Math.hypot(g.position.x-x,g.position.z-z)<1).sort((a,b)=>b.children.length-a.children.length)[0]);this.pick=pick;S.children.forEach(c=>{if(!c.isLight&&!(c.type==='Object3D'))c.visible=false});
   const f=this.floor=new T.Mesh(new T.CircleGeometry(900,64),new T.MeshStandardMaterial({color:0x102a35,roughness:1}));f.rotation.x=-Math.PI/2;f.position.y=-9;f.receiveShadow=true;S.add(f);
   const gr=this.grid=new T.GridHelper(1800,72,0x2c5566,0x1b3b48);gr.position.y=-8.8;S.add(gr)},
  at(i){const k=i<50?0:1,j=k?i-50:i,g=this.pick[k],u=j/48;this.pick.forEach((q,m)=>q.visible=m===k);const c=k?[8,14,28]:[-198,8,360],r=k?400:300,a=(k?.55:.5)+u*.5,h=k?240:150;
   A.sunV;look([c[0]+Math.sin(a)*r,h,c[2]+Math.cos(a)*r],c,k?36:38);for(const m of A.lodMesh)if(m.userData.lod)m.geometry.setDrawRange(0,m.userData.lod[0]*3);A.redraw()},
  end(){S.background=this.bg;S.fog=this.fog;S.remove(this.floor,this.grid);S.children.forEach((c,i)=>c.visible=this.vis[i])}},
 drop:{n:170,setup(){A.setTime('day');F.sh=3;F.mi=3;const b=mkBoxes();b.m.visible=b.gm.visible=true;hideExtras(true);const b3=new T.Box3();
   this.o=tiles.map((g,i)=>{b3.makeEmpty();g.traverse(m=>{if(m.isMesh&&m.geometry.boundingSphere)b3.expandByObject(m)});return{g,b3:b3.clone(),c:[g.position.x,g.position.z],s:g.position.y}});
   const N=this.o.length;this.o.forEach((o,i)=>{o.t=.35+4.6*Math.pow(i/(N-1),.8);o.g.visible=false});
   // 상자마다 가장 먼저 덮는 모형의 도착 시각
   this.bt=b.bs.map(([x,z])=>{let t=99;for(const o of this.o){const q=o.b3,m=6;if(x>q.min.x+m&&x<q.max.x-m&&z>q.min.z+m&&z<q.max.z-m)t=Math.min(t,o.t)}return t===99?.35+4.6*Math.min(1,Math.hypot(x,z)/900):t})},
  at(i){const t=i*dt,u=ease(i/169),b=boxes;let c=0;for(const o of this.o){const k=(t-o.t)/.5+1;o.g.visible=k>0;if(k>0){const e=1-Math.pow(1-Math.min(1,k),3);o.g.position.y=o.s+(1-e)*150;if(k>=1)c++}}
   const P=b.g.attributes.position,a=P.array;for(let v=0;v<b.B.length;v++){const k=Math.min(1,Math.max(0,(t-this.bt[b.B[v]]+.12)/.3));a[v*3+1]=b.P0[v*3+1]*(1-k)-12*k}P.needsUpdate=true;b.gm.visible=t<5.6;b.m.visible=t<5.6;
   if(t>5.2)hideExtras(false);step(i*dt);look(mv([655,560,850],[560,410,690],u),mv([-70,-20,20],[-40,0,20],u),42);lod();return c},
  end(){for(const o of this.o){o.g.visible=true;o.g.position.y=o.s}boxes.m.visible=boxes.gm.visible=false;hideExtras(false)}},
 lapse:{n:257,setup(){F.sh=2;F.mi=3},at(i){const u=i/256,h=u<.62?mix(14.2,17.05,Math.pow(u/.62,.85)):mix(17.05,19.6,(u-.62)/.38);A.setClock(h);step(i*dt*1.6,dt*1.6);const e=ease(u);look(mv([505,112,-318],[498,122,-300],e),mv([-500,70,430],[-500,60,450],e),mix(47,45,e));lod();const s=A.sunAt(A.clock.day,A.clock.h);return[h,s.el,s.az??0]}},
 drone:{n:120,setup(){A.setClock(15.2);F.sh=2;F.mi=2;A.setMode('drone');const d=A.drone;d.view='chase';d.pos.set(95,72,150);d.home.set(95,20,150);d.yaw=.55;d.landed=false;d.motors=true;d.gimbal=-.2;d.vel.set(0,0,0);for(let k=0;k<48;k++){A.keysSet.add('ArrowUp');step(k*dt)}},
  at(i){const K=A.keysSet;K.add('ArrowUp');i>40&&i<95?K.add('KeyA'):K.delete('KeyA');step(2+i*dt);const d=A.drone,a=d.yaw+.6-i*.005,R=3.1;A.droneModel.visible=true;look([d.pos.x+Math.sin(a)*R,d.pos.y+2.15,d.pos.z+Math.cos(a)*R],[d.pos.x-Math.sin(d.yaw)*1.1,d.pos.y+.15,d.pos.z-Math.cos(d.yaw)*1.1],48);lod()},end(){A.keysSet.clear();A.setMode('orbit')}},
 drive:{n:63,setup(){A.setClock(14.6);F.sh=1;F.mi=0;A.setMode('drive');A.placeCar(362,-120,0);for(let k=0;k<110;k++){A.keysSet.add('ArrowUp');step(k*dt)}},at(i){A.keysSet.add('ArrowUp');step(5+i*dt);const c=A.car,d=c.dir,sx=d.z,sz=-d.x;const u=i/62;look([c.pos.x-d.x*7.5+sx*mix(2.6,-1.6,u),c.pos.y+2.3,c.pos.z-d.z*7.5+sz*mix(2.6,-1.6,u)],[c.pos.x+d.x*8,c.pos.y+1.7,c.pos.z+d.z*8],52);lod()},end(){A.keysSet.clear();A.setMode('orbit')}},
 ship:{n:58,setup(){A.setClock(16.2);F.sh=2;F.mi=1;A.setMode('ship');A.moveShip(430,585,1.9);A.tele(1);A.tele(1);A.tele(1);for(let k=0;k<160;k++)step(k*dt)},at(i){step(8+i*dt);const b=A.ship.b,s=Math.sin(b.th),c=Math.cos(b.th),u=i/57,y=b.o.position.y;look([b.x-s*mix(46,40,u)+c*17,y+12,b.y-c*mix(46,40,u)-s*17],[b.x+s*22,y+7,b.y+c*22],45);lod()},end(){A.setMode('orbit')}},
 leaf:{n:72,setup(){A.setClock(15.4);F.sh=2;F.mi=1;A.startDemo();for(let k=0;k<4000;k++){step(k*dt,.1);if(A.leafAng>.12)break}this.k0=A.leafAng},at(i){step(20+i*dt,dt*3.2);const c=A.BR,u=ease(i/71);look(mv(c.cam0||[262,20,650],c.cam1||[285,26,640],u),[318,20,560],44);lod();return A.leafAng}},
 walk:{n:102,setup(){A.setTime('day');F.sh=1;F.mi=0;for(let k=0;k<200;k++)step(k*dt,.05)},at(i){step(10+i*dt);look([244,4.5,285],[252.9,3.1,253.2],24);lod()}},
 finale:{n:210,setup(){F.sh=6;F.mi=3},at(i){const u=ease(i/209);A.setClock(mix(17.45,17.9,i/209));step(i*dt);look(mv([150,88,225],[520,330,840],u),mv([-25,72,-53],[-20,20,40],u),mix(42,44,u));lod()}},
};})();
