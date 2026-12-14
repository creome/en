"""
patch_sp.py: makes sp.html installable (no address bar) and better at running with the screen off.
Run it in the folder that holds sp.html:      python patch_sp.py
It keeps a backup (sp.html.bak) and is safe to run twice.
You still need these files next to sp.html: sp.webmanifest, icon-sp-192.png, icon-sp-512.png, sw.js
"""
import sys
from pathlib import Path

ADDON = r'''/* ===== screen-off + install add-on: paste this just above the LAST "home();" line of sp.html ===== */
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
'''

path = Path(sys.argv[1] if len(sys.argv) > 1 else "sp.html")
if not path.exists():
    sys.exit(f"Cannot find {path}. Run this from the folder that holds sp.html.")
text = path.read_text(encoding="utf-8")
done = []

if "sp.webmanifest" not in text:
    link = '<link rel="manifest" href="sp.webmanifest">\n'
    if "</title>" in text:
        text = text.replace("</title>", "</title>\n" + link.strip(), 1)
    elif "</head>" in text:
        text = text.replace("</head>", link + "</head>", 1)
    else:
        sys.exit("Could not find <title> or </head> in the file.")
    done.append("manifest link added")

if "screen-off + install add-on" not in text:
    i = text.rfind("home();")
    if i < 0 or "</script>" not in text[i:]:
        sys.exit("Could not find the final home(); line before </script>.")
    text = text[:i] + ADDON.strip() + "\n" + text[i:]
    done.append("screen-off add-on added")

if not done:
    sys.exit("Already patched. Nothing to do.")

Path(str(path) + ".bak").write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
path.write_text(text, encoding="utf-8")
print("Done:", ", ".join(done))
print("Backup saved as", str(path) + ".bak")
print("Now commit sp.html to GitHub (you can delete sp_addon.js, it is no longer needed).")