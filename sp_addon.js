/* ===== screen-off + install add-on: paste this just above the LAST "home();" line of sp.html ===== */
(function(){
 let ka=null,msd=0;
 const wav=()=>{const n=8000,b=new ArrayBuffer(44+n),v=new DataView(b),w=(o,t)=>{for(let i=0;i<t.length;i++)v.setUint8(o+i,t.charCodeAt(i))};w(0,'RIFF');v.setUint32(4,36+n,true);w(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,8000,true);v.setUint32(28,8000,true);v.setUint16(32,1,true);v.setUint16(34,8,true);w(36,'data');v.setUint32(40,n,true);for(let i=0;i<n;i++)v.setUint8(44+i,128);return URL.createObjectURL(new Blob([b],{type:'audio/wav'}))};
 const click=id=>{const b=document.querySelector(id);if(b)b.click()};
 const setMS=()=>{const m=navigator.mediaSession;if(!m||msd)return;msd=1;const h=(a,f)=>{try{m.setActionHandler(a,f)}catch(e){}};
  h('play',()=>{if(AT&&!AT.run)click('#pz')});h('pause',()=>{if(AT&&AT.run)click('#pz')});h('nexttrack',()=>{click('#sk');click('#dn')});h('previoustrack',()=>click('#bk'))};
 const keep=on=>{try{if(on){if(!ka){ka=new Audio(wav());ka.loop=true}ka.play().catch(()=>{});setMS()}else if(ka)ka.pause()}catch(e){}};
 const meta=()=>{try{const m=navigator.mediaSession;if(m&&AT&&S&&S.deck[S.i]){m.metadata=new MediaMetadata({title:S.deck[S.i].q,artist:'Speaking Practice',album:S.mode==='mock'?'Mock interview':'Auto-teacher'});m.playbackState=AT.run?'playing':'paused'}}catch(e){}};
 const wrap=(name,fn)=>{const o=window[name];if(typeof o!=='function')return;window[name]=function(){const r=o.apply(this,arguments);fn();return r}};
 wrap('beginAT',()=>{keep(true);meta()});wrap('beginMock',()=>{keep(true);meta()});wrap('stopAT',()=>keep(false));wrap('render',meta);
 window.__ka=()=>ka;
 document.addEventListener('visibilitychange',()=>{if(!document.hidden&&AT&&AT.run){try{speechSynthesis.resume()}catch(e){}}});
 try{if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js').catch(()=>{})}catch(e){}
})();
