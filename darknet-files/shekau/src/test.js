import * as G from './gl.js';
window.N=G.names;document.body.style.margin=0;document.body.append(G.cv);
window.go=(n,l,k,w,h,o)=>{G.size(w,h);const t=performance.now();G.draw(n,l,k,o||{});const gl=G.R.getContext();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));return performance.now()-t};
