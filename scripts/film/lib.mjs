export const inject=()=>{const A=__api,R=A.R,cv=R.domElement;A.gtao.enabled=false;
 window.shoot=(q=.95)=>{A.comp.render();return cv.toDataURL('image/jpeg',q).split(',')[1]};
 window.fast=(on=true)=>{A.fsr.on=on;A.fsr.scale=.67;A.fsr.stops=.3;A.fit();A.redraw()};
 window.look=(p,t,fov=45)=>{A.cam.position.set(...p);A.cam.up.set(0,1,0);A.cam.lookAt(...t);A.ctl.target.set(...t);if(A.cam.fov!==fov||A.cam.zoom!==1){A.cam.fov=fov;A.cam.zoom=1}A.cam.updateProjectionMatrix();A.cam.updateMatrixWorld()};};
